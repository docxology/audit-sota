"""Independent acceptance tests for the exchangeable-star executable layer."""

from __future__ import annotations

import copy
import hashlib
import json
import math
import pathlib
import re
import statistics
import subprocess
import sys
import unittest

from benchmarks.star.star_fraction_oracle import (
    LEAN_N3_TABLE,
    exact_algebra_compliance,
    exact_physical_coefficients,
    negative_controls,
    radial_closed,
    verify_exact_range,
    word_occupation,
)
from benchmarks.star.run_star_benchmark import (
    TimingRecord,
    TimingSample,
    bootstrap_lower_median_ratio,
    float_bits,
    timing_summary,
)
from benchmarks.star.validate_star_artifact import (
    ArtifactValidationError,
    bootstrap_lower_median_ratio as semantic_bootstrap_lower_median_ratio,
    validate_full_timing,
    validate_payload_semantics,
)


ROOT = pathlib.Path(__file__).resolve().parents[2]
STAR = ROOT / "benchmarks" / "star"
RUNNER = STAR / "run_star_benchmark.py"
CPP = STAR / "star_benchmark.cpp"
ORACLE = STAR / "star_fraction_oracle.py"
VALIDATOR = STAR / "validate_star_artifact.py"
SCHEMA = ROOT / "benchmarks" / "schema" / "star-response-benchmark-v1.schema.json"


def bits_float(bits: str) -> float:
    import struct

    return struct.unpack(">d", bytes.fromhex(bits))[0]


def expect_object(value: object, path: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise AssertionError(f"{path}: expected object")
    return value


def expect_array(value: object, path: str) -> list[object]:
    if not isinstance(value, list):
        raise AssertionError(f"{path}: expected array")
    return value


def expect_int(value: object, path: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        raise AssertionError(f"{path}: expected integer")
    return value


def expect_string(value: object, path: str) -> str:
    if not isinstance(value, str):
        raise AssertionError(f"{path}: expected string")
    return value


def validate_schema(
    instance: object,
    schema: dict[str, object],
    path: str = "$",
    root_schema: dict[str, object] | None = None,
) -> None:
    """Validate exactly the JSON-Schema vocabulary used by the star report."""
    if root_schema is None:
        root_schema = schema
    for raw_branch in expect_array(schema.get("allOf", []), f"{path}.allOf"):
        branch = expect_object(raw_branch, f"{path}.allOf[]")
        validate_schema(instance, branch, path, root_schema)
    if "oneOf" in schema:
        matches = 0
        failures: list[str] = []
        for raw_branch in expect_array(schema["oneOf"], f"{path}.oneOf"):
            branch = expect_object(raw_branch, f"{path}.oneOf[]")
            try:
                validate_schema(instance, branch, path, root_schema)
                matches += 1
            except AssertionError as error:
                failures.append(str(error))
        if matches != 1:
            raise AssertionError(
                f"{path}: expected exactly one schema branch; {failures}"
            )
    if "$ref" in schema:
        reference = str(schema["$ref"])
        if not reference.startswith("#/"):
            raise AssertionError(f"{path}: only local references are supported")
        target: object = root_schema
        for component in reference[2:].split("/"):
            target_object = expect_object(target, f"{path}: unresolved reference")
            if component not in target_object:
                raise AssertionError(
                    f"{path}: unresolved reference component {component!r}"
                )
            target = target_object[component]
        validate_schema(
            instance,
            expect_object(target, f"{path}: referenced schema is not an object"),
            path,
            root_schema,
        )
        return
    if "const" in schema and instance != schema["const"]:
        raise AssertionError(f"{path}: constant mismatch")
    if "enum" in schema and instance not in expect_array(
        schema["enum"], f"{path}.enum"
    ):
        raise AssertionError(f"{path}: value is outside the enum")
    expected_type = schema.get("type")
    type_map = {
        "object": dict,
        "string": str,
        "boolean": bool,
        "integer": int,
        "array": list,
    }
    if expected_type is not None:
        expected_class = type_map[str(expected_type)]
        if not isinstance(instance, expected_class) or (
            expected_type == "integer" and isinstance(instance, bool)
        ):
            raise AssertionError(f"{path}: expected {expected_type}")
    if (
        isinstance(instance, int)
        and not isinstance(instance, bool)
        and "minimum" in schema
    ):
        if instance < expect_int(schema["minimum"], f"{path}.minimum"):
            raise AssertionError(f"{path}: integer below minimum")
    if isinstance(instance, str) and "pattern" in schema:
        if re.fullmatch(str(schema["pattern"]), instance) is None:
            raise AssertionError(f"{path}: string pattern mismatch")
    if isinstance(instance, dict):
        properties = expect_object(schema.get("properties", {}), f"{path}.properties")
        for raw_key in expect_array(schema.get("required", []), f"{path}.required"):
            key = expect_string(raw_key, f"{path}.required[]")
            if key not in instance:
                raise AssertionError(f"{path}: missing {key!r}")
        for key, value in instance.items():
            if key not in properties:
                if schema.get("additionalProperties", True) is False:
                    raise AssertionError(f"{path}: unexpected {key!r}")
                continue
            validate_schema(
                value,
                expect_object(properties[key], f"{path}.{key}: invalid schema"),
                f"{path}.{key}",
                root_schema,
            )
    if isinstance(instance, list):
        if len(instance) < expect_int(schema.get("minItems", 0), f"{path}.minItems"):
            raise AssertionError(f"{path}: too few items")
        if "maxItems" in schema and len(instance) > expect_int(
            schema["maxItems"], f"{path}.maxItems"
        ):
            raise AssertionError(f"{path}: too many items")
        prefix = expect_array(schema.get("prefixItems", []), f"{path}.prefixItems")
        for index, raw_item_schema in enumerate(prefix):
            if index < len(instance):
                item_schema = expect_object(
                    raw_item_schema, f"{path}[{index}]: invalid schema"
                )
                validate_schema(
                    instance[index], item_schema, f"{path}[{index}]", root_schema
                )
        item_schema = schema.get("items", {})
        for index in range(len(prefix), len(instance)):
            if item_schema is False:
                raise AssertionError(f"{path}: unexpected item at index {index}")
            if isinstance(item_schema, dict):
                validate_schema(
                    instance[index], item_schema, f"{path}[{index}]", root_schema
                )


class StarResponseExecutableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        completed = subprocess.run(
            [sys.executable, "-m", "benchmarks.star.run_star_benchmark", "--smoke"],
            cwd=ROOT,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=180,
        )
        if completed.returncode != 0:
            raise AssertionError(completed.stderr.decode() + completed.stdout.decode())
        if completed.stderr:
            raise AssertionError(completed.stderr.decode())
        cls.raw_payload = completed.stdout
        cls.payload = json.loads(completed.stdout)
        cls.schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    def test_smoke_report_is_strict_and_green(self) -> None:
        validate_schema(self.payload, self.schema)
        self.assertEqual(self.payload["mode"], "smoke")
        self.assertTrue(self.payload["all_passed"])
        self.assertEqual(self.payload["scope"]["correctness_n"], list(range(7)))
        self.assertEqual(self.payload["scope"]["timing_n"], [])
        self.assertEqual(self.payload["raw_timing_samples"], [])
        self.assertEqual(self.payload["timing_summaries"], [])
        self.assertFalse(self.payload["timing_protocol"]["enabled"])
        self.assertFalse(self.payload["timing_protocol"]["wall_time_threshold_in_ci"])

        digest = self.payload.pop("canonical_payload_sha256_before_digest_field")
        canonical = json.dumps(
            self.payload,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
        self.assertEqual(digest, hashlib.sha256(canonical).hexdigest())
        self.payload["canonical_payload_sha256_before_digest_field"] = digest

    def test_schema_rejects_semantically_impossible_reports(self) -> None:
        false_full = copy.deepcopy(self.payload)
        false_full["mode"] = "full"
        with self.assertRaises(AssertionError):
            validate_schema(false_full, self.schema)

        wrong_scope = copy.deepcopy(self.payload)
        wrong_scope["scope"]["correctness_n"][0] = 999
        with self.assertRaises(AssertionError):
            validate_schema(wrong_scope, self.schema)

        wrong_algorithm = copy.deepcopy(self.payload)
        wrong_algorithm["correctness_runs"][0]["algorithms"]["dense"]["algorithm"] = (
            "closed"
        )
        with self.assertRaises(AssertionError):
            validate_schema(wrong_algorithm, self.schema)

        nan_output = copy.deepcopy(self.payload)
        nan_output["correctness_runs"][0]["algorithms"]["dense"][
            "output_binary64_bits"
        ][0] = "7ff8000000000000"
        with self.assertRaises(AssertionError):
            validate_schema(nan_output, self.schema)

    def test_semantic_validator_rejects_cross_field_forgery(self) -> None:
        validate_payload_semantics(self.payload)

        for missing in ("schema_artifact", "acceptance_gates", "provenance"):
            malformed = copy.deepcopy(self.payload)
            malformed.pop(missing)
            with self.assertRaises(ArtifactValidationError):
                validate_payload_semantics(malformed, verify_digest=False)

        wrong_schema = copy.deepcopy(self.payload)
        wrong_schema["schema"] = "banana"
        with self.assertRaises(ArtifactValidationError):
            validate_payload_semantics(wrong_schema, verify_digest=False)

        nested_n = copy.deepcopy(self.payload)
        nested_n["correctness_runs"][4]["algorithms"]["dense"]["n"] = 3
        with self.assertRaisesRegex(ArtifactValidationError, "nested algorithm n"):
            validate_payload_semantics(nested_n, verify_digest=False)

        missing_fraction_row = copy.deepcopy(self.payload)
        missing_fraction_row["fraction_oracle"]["per_n"].pop()
        with self.assertRaisesRegex(ArtifactValidationError, "declared range"):
            validate_payload_semantics(missing_fraction_row, verify_digest=False)

        forged_metric = copy.deepcopy(self.payload)
        forged_metric["correctness_runs"][2]["algorithms"]["dense"][
            "independent_recurrence_scaled_residual_binary64_bits"
        ] = float_bits(1.0)
        with self.assertRaisesRegex(
            ArtifactValidationError, "stored recurrence residual"
        ):
            validate_payload_semantics(forged_metric, verify_digest=False)

        forged_output = copy.deepcopy(self.payload)
        dense = forged_output["correctness_runs"][2]["algorithms"]["dense"]
        dense["output_binary64_bits"][0] = float_bits(0.75)
        dense["output_sha256"] = hashlib.sha256(
            b"".join(bytes.fromhex(value) for value in dense["output_binary64_bits"])
        ).hexdigest()
        with self.assertRaises(ArtifactValidationError):
            validate_payload_semantics(forged_output, verify_digest=False)

        forged_counter = copy.deepcopy(self.payload)
        forged_counter["correctness_runs"][3]["algorithms"]["dense"][
            "operation_counters"
        ]["predecessor_terms"] = 1
        with self.assertRaisesRegex(ArtifactValidationError, "operation counter"):
            validate_payload_semantics(forged_counter, verify_digest=False)

        forged_memory = copy.deepcopy(self.payload)
        forged_memory["correctness_runs"][3]["algorithms"]["dense"]["memory"][
            "working_state_bytes"
        ] = 1
        with self.assertRaisesRegex(ArtifactValidationError, "working-state memory"):
            validate_payload_semantics(forged_memory, verify_digest=False)

        false_fraction_verdict = copy.deepcopy(self.payload)
        false_fraction_verdict["fraction_oracle"]["all_exact_checks_passed"] = False
        with self.assertRaises(ArtifactValidationError):
            validate_payload_semantics(false_fraction_verdict, verify_digest=False)

        forged_canary = copy.deepcopy(self.payload)
        forged_canary["negative_controls"]["asymmetric_input_rejected"]["passed"] = (
            False
        )
        with self.assertRaises(ArtifactValidationError):
            validate_payload_semantics(forged_canary, verify_digest=False)

        forged_fraction_digest = copy.deepcopy(self.payload)
        forged_fraction_digest["fraction_oracle"]["per_n"][2]["exact_vector_sha256"] = (
            "0" * 64
        )
        with self.assertRaisesRegex(ArtifactValidationError, "exact-vector digest"):
            validate_payload_semantics(forged_fraction_digest, verify_digest=False)

        forged_lean_table = copy.deepcopy(self.payload)
        forged_lean_table["fraction_oracle"]["lean_n3_table"][0]["value"] = {
            "numerator": "3",
            "denominator": "5",
        }
        with self.assertRaisesRegex(ArtifactValidationError, "Lean n=3"):
            validate_payload_semantics(forged_lean_table, verify_digest=False)

        forged_source_hash = copy.deepcopy(self.payload)
        forged_source_hash["provenance"]["source_sha256"]["python_runner"] = "0" * 64
        with self.assertRaisesRegex(ArtifactValidationError, "python_runner"):
            validate_payload_semantics(forged_source_hash, verify_digest=False)

        recorded_only_host = copy.deepcopy(self.payload)
        recorded_only_host["provenance"]["cpu_model"] = (
            "unattested historical observation"
        )
        validate_payload_semantics(recorded_only_host, verify_digest=False)

        corrupt_digest = copy.deepcopy(self.payload)
        corrupt_digest["canonical_payload_sha256_before_digest_field"] = "0" * 64
        with self.assertRaisesRegex(ArtifactValidationError, "digest mismatch"):
            validate_payload_semantics(corrupt_digest)

    def test_full_timing_semantics_are_cross_field_closed(self) -> None:
        cycles = 30
        target = 200_000_000
        resamples = 100_000
        base_durations = {
            "dense": 200_000_000,
            "occupation": 200_000_000,
            "rank": 300_000_000,
            "closed": 350_000_000,
        }

        def duration(algorithm: str, cycle: int) -> int:
            if algorithm in ("dense", "occupation"):
                return base_durations[algorithm] + cycle * 1_000_000
            return base_durations[algorithm]

        def ratio_record(value: float, seed: int) -> dict[str, object]:
            return {
                "estimator": "median of paired per-cycle ratios",
                "point_estimate_binary64_bits": float_bits(value),
                "one_sided_lower_95_binary64_bits": float_bits(value),
                "bootstrap_resamples": resamples,
                "bootstrap_seed": seed,
            }

        raw: list[dict[str, object]] = []
        metadata: list[dict[str, object]] = []
        summaries: list[dict[str, object]] = []
        algorithms = ("dense", "occupation", "rank", "closed")
        for n in range(4, 12):
            metadata.append(
                {
                    "n": n,
                    "cycles": cycles,
                    "target_nanoseconds": target,
                    "warmup_batches_per_algorithm": 5,
                    "cpp_compiler_macro": "test",
                    "cplusplus": 201703,
                    "adaptive_batch_counts": {name: 1 for name in algorithms},
                    "sink_binary64_bits": float_bits(1.0),
                }
            )
            for cycle in range(cycles):
                for position in range(4):
                    algorithm = algorithms[(cycle + position) % 4]
                    elapsed = duration(algorithm, cycle)
                    raw.append(
                        {
                            "n": n,
                            "cycle": cycle,
                            "position": position,
                            "algorithm": algorithm,
                            "batch_count": 1,
                            "elapsed_ns": elapsed,
                            "nanoseconds_per_evaluation_binary64_bits": float_bits(
                                float(elapsed)
                            ),
                            "checksum_binary64_bits": float_bits(1.0),
                        }
                    )
            seed = 20_260_901 + 10_000 * n
            series = {
                name: [float(duration(name, cycle)) for cycle in range(cycles)]
                for name in algorithms
            }

            def paired_ratio(
                values: dict[str, list[float]], numerator: str, denominator: str
            ) -> float:
                return statistics.median(
                    left / right
                    for left, right in zip(
                        values[numerator], values[denominator], strict=True
                    )
                )

            ratios = {
                "dense_over_occupation": ratio_record(
                    paired_ratio(series, "dense", "occupation"), seed + 1
                ),
                "dense_over_rank": ratio_record(
                    paired_ratio(series, "dense", "rank"), seed + 2
                ),
                "dense_over_closed": ratio_record(
                    paired_ratio(series, "dense", "closed"), seed + 3
                ),
                "dense_over_fastest_compressed": ratio_record(
                    paired_ratio(series, "dense", "occupation"), seed + 4
                ),
                "fastest_other_symmetry_aware_over_occupation": ratio_record(
                    paired_ratio(series, "rank", "occupation"), seed + 5
                ),
            }
            gate_bound = ratios["fastest_other_symmetry_aware_over_occupation"][
                "one_sided_lower_95_binary64_bits"
            ]
            summaries.append(
                {
                    "n": n,
                    "median_nanoseconds_per_evaluation_binary64_bits": {
                        name: float_bits(statistics.median(series[name]))
                        for name in algorithms
                    },
                    "fastest_symmetry_aware_same_output_algorithm": "occupation",
                    "directional_time_ratios": ratios,
                    "runtime_10000_claim_gate": {
                        "comparison": "fastest_other_symmetry_aware_over_occupation",
                        "selected_comparator_algorithm": "rank",
                        "required_one_sided_lower_95": 10_000,
                        "observed_one_sided_lower_95_binary64_bits": gate_bound,
                        "authorized": False,
                    },
                }
            )
        payload = {
            "timing_protocol": {
                "cycles": cycles,
                "adaptive_batch_target_ns": target,
                "bootstrap_resamples": resamples,
                "warmup_batches_per_algorithm": 5,
                "metadata_by_n": metadata,
            },
            "raw_timing_samples": raw,
            "timing_summaries": summaries,
        }
        validate_full_timing(payload, verify_bootstrap=False)

        reordered = copy.deepcopy(payload)
        reordered["raw_timing_samples"].sort(
            key=lambda sample: (
                sample["n"],
                algorithms.index(sample["algorithm"]),
                -sample["cycle"]
                if sample["algorithm"] == "occupation"
                else sample["cycle"],
            )
        )
        validate_full_timing(reordered, verify_bootstrap=False)

        forged_pairing = copy.deepcopy(reordered)
        forged_pairing["timing_summaries"][0]["directional_time_ratios"][
            "dense_over_occupation"
        ]["point_estimate_binary64_bits"] = float_bits(5.05)
        with self.assertRaisesRegex(ArtifactValidationError, "paired ratio point"):
            validate_full_timing(forged_pairing, verify_bootstrap=False)

        forged_estimator = copy.deepcopy(payload)
        forged_estimator["timing_summaries"][0]["directional_time_ratios"][
            "dense_over_occupation"
        ]["estimator"] = "unpaired arithmetic mean"
        with self.assertRaisesRegex(ArtifactValidationError, "estimator identity"):
            validate_full_timing(forged_estimator, verify_bootstrap=False)

        forged_threshold = copy.deepcopy(payload)
        forged_threshold["timing_summaries"][0]["runtime_10000_claim_gate"][
            "required_one_sided_lower_95"
        ] = 999_999
        with self.assertRaisesRegex(ArtifactValidationError, "threshold mismatch"):
            validate_full_timing(forged_threshold, verify_bootstrap=False)

        wrong_count = copy.deepcopy(payload)
        wrong_count["timing_protocol"]["cycles"] = 31
        for row in wrong_count["timing_protocol"]["metadata_by_n"]:
            row["cycles"] = 31
        with self.assertRaisesRegex(ArtifactValidationError, "sample count"):
            validate_full_timing(wrong_count, verify_bootstrap=False)

        wrong_n_distribution = copy.deepcopy(payload)
        for sample in wrong_n_distribution["raw_timing_samples"]:
            sample["n"] = 4
        with self.assertRaisesRegex(ArtifactValidationError, "duplicate timing sample"):
            validate_full_timing(wrong_n_distribution, verify_bootstrap=False)

        wrong_metadata = copy.deepcopy(payload)
        wrong_metadata["timing_protocol"]["metadata_by_n"][3]["cycles"] = 29
        with self.assertRaisesRegex(ArtifactValidationError, "metadata cycle"):
            validate_full_timing(wrong_metadata, verify_bootstrap=False)

    def test_all_paths_have_the_same_full_output_contract(self) -> None:
        for run in self.payload["correctness_runs"]:
            n = run["n"]
            expected_k = math.comb(n + 3, 3)
            expected_r = math.comb(n + 2, 2)
            self.assertEqual(len(run["occupation_order"]), expected_k)
            self.assertEqual(run["occupation_coordinate_count"], expected_k)
            self.assertEqual(run["radial_class_count"], expected_r)
            outputs: dict[str, list[str]] = {}
            for name, report in run["algorithms"].items():
                self.assertEqual(report["coordinate_count"], expected_k)
                self.assertEqual(len(report["output_binary64_bits"]), expected_k)
                self.assertTrue(report["permutation_orientation_canary"])
                self.assertLessEqual(
                    bits_float(
                        report["independent_recurrence_scaled_residual_binary64_bits"]
                    ),
                    1e-12,
                )
                self.assertLessEqual(
                    bits_float(report["exact_fraction_relative_inf_binary64_bits"]),
                    1e-9,
                )
                outputs[name] = report["output_binary64_bits"]
            for left in outputs:
                for right in outputs:
                    self.assertEqual(len(outputs[left]), len(outputs[right]))
                    self.assertLessEqual(
                        max(
                            abs(bits_float(a) - bits_float(b))
                            for a, b in zip(outputs[left], outputs[right], strict=True)
                        ),
                        1e-12,
                    )

    def test_operation_and_memory_scopes_are_not_dimension_rhetoric(self) -> None:
        run = self.payload["correctness_runs"][-1]
        n = run["n"]
        reports = run["algorithms"]
        self.assertEqual(
            reports["dense"]["operation_counters"]["predecessor_terms"],
            5 * n * 4 ** (n - 1),
        )
        self.assertEqual(
            reports["occupation"]["operation_counters"]["predecessor_terms"],
            5 * math.comb(n + 2, 3),
        )
        self.assertEqual(
            reports["rank"]["operation_counters"]["predecessor_terms"],
            3 * n * (n + 1) // 2,
        )
        self.assertEqual(
            reports["closed"]["operation_counters"]["closed_form_terms"],
            math.comb(n + 3, 3),
        )
        self.assertGreater(
            reports["dense"]["memory"]["logical_peak_coefficient_bytes"],
            reports["occupation"]["memory"]["logical_peak_coefficient_bytes"],
        )
        for report in reports.values():
            self.assertIn("coefficient buffers", report["memory"]["scope"])
            self.assertGreater(report["memory"]["process_peak_rss_bytes"], 0)

    def test_fraction_matrix_and_algebra_oracles_are_exact(self) -> None:
        report = verify_exact_range(5)
        self.assertTrue(report["all_exact_checks_passed"])
        self.assertEqual(report["range"], [0, 5])
        for n in range(6):
            algebra = exact_algebra_compliance(n)
            physical, residual = exact_physical_coefficients(n)
            self.assertEqual(residual, 0)
            self.assertEqual(algebra, physical)
            for code, value in enumerate(algebra):
                a0, _a1, _a2, a3 = word_occupation(code, n)
                self.assertEqual(value, radial_closed(n, n - a0, a3))
        for coordinate, value in LEAN_N3_TABLE.items():
            self.assertEqual(radial_closed(3, *coordinate), value)

    def test_negative_controls_have_exact_nonzero_falsifiers(self) -> None:
        controls = negative_controls()
        self.assertTrue(all(record["passed"] for record in controls.values()))
        self.assertEqual(
            controls["missing_two_r"]["correct_equation_residual_magnitude"],
            {"numerator": "1", "denominator": "256"},
        )
        self.assertEqual(
            controls["quadratic_inverse_term_required"][
                "linear_truncation_residual_magnitude"
            ],
            {"numerator": "1", "denominator": "18"},
        )
        self.assertEqual(
            controls["global_cube_is_nonzero"]["z2_cube_word_31"],
            {"numerator": "6", "denominator": "1"},
        )
        self.assertEqual(
            controls["asymmetric_input_rejected"]["classification"],
            "non_exchangeable_input",
        )
        self.assertTrue(controls["asymmetric_input_rejected"]["guard_rejected"])
        self.assertEqual(
            controls["asymmetric_input_rejected"]["physical_equation_residual"],
            {"numerator": "0", "denominator": "1"},
        )

    def test_schema_closes_every_object_and_sources_have_no_proof_escapes(self) -> None:
        def walk(value: object) -> None:
            if isinstance(value, dict):
                if value.get("type") == "object":
                    self.assertIs(value.get("additionalProperties"), False)
                for child in value.values():
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)

        walk(self.schema)
        corpus = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (CPP, ORACLE, RUNNER, VALIDATOR)
        )
        for stopword in ("sorry", "admit", "run_tac", "elab_rules"):
            self.assertIsNone(re.search(rf"\b{stopword}\b", corpus))
        self.assertNotIn("-ffast-math", corpus)
        self.assertNotIn("-flto", corpus)
        self.assertIn("-fno-lto", corpus)
        self.assertNotIn("import RNT", CPP.read_text(encoding="utf-8"))
        self.assertIn("struct Counter<false>", corpus)
        self.assertIn("return &evaluate_dense<false, false>", corpus)
        self.assertIn("Evaluation<false> value = evaluator(n, order)", corpus)
        self.assertNotIn("evaluate<false, false>(algorithm", corpus)

    def test_schema_and_source_hashes_are_live(self) -> None:
        self.assertEqual(self.schema["$id"], "urn:rnt-light:star-response-benchmark:v1")
        self.assertEqual(
            self.payload["schema_artifact"]["sha256"],
            hashlib.sha256(SCHEMA.read_bytes()).hexdigest(),
        )
        source_hashes = self.payload["provenance"]["source_sha256"]
        self.assertEqual(
            source_hashes["cpp_evaluators"],
            hashlib.sha256(CPP.read_bytes()).hexdigest(),
        )
        self.assertEqual(
            source_hashes["fraction_oracle"],
            hashlib.sha256(ORACLE.read_bytes()).hexdigest(),
        )
        self.assertEqual(
            source_hashes["python_runner"],
            hashlib.sha256(RUNNER.read_bytes()).hexdigest(),
        )
        self.assertEqual(
            source_hashes["semantic_validator"],
            hashlib.sha256(VALIDATOR.read_bytes()).hexdigest(),
        )

    def test_bootstrap_is_deterministic_and_directional(self) -> None:
        ratios = [2.0 + index / 100.0 for index in range(30)]
        first = bootstrap_lower_median_ratio(ratios, seed=20260901, resamples=2_000)
        second = bootstrap_lower_median_ratio(ratios, seed=20260901, resamples=2_000)
        independent = semantic_bootstrap_lower_median_ratio(
            ratios, seed=20260901, resamples=2_000
        )
        self.assertEqual(first, second)
        self.assertEqual(first, independent)
        self.assertGreater(first, 1.0)
        self.assertLessEqual(first, statistics.median(ratios))

    def test_claim_gate_selects_one_baseline_before_pairing(self) -> None:
        samples: list[TimingSample] = []
        for cycle in range(30):
            durations = {
                "dense": 100.0,
                "occupation": 1.0,
                "rank": 2.0 if cycle % 2 == 0 else 10.0,
                "closed": 10.0 if cycle % 2 == 0 else 2.0,
            }
            for position, (algorithm, duration) in enumerate(durations.items()):
                samples.append(
                    {
                        "cycle": cycle,
                        "position": position,
                        "algorithm": algorithm,
                        "batch_count": 1,
                        "elapsed_ns": int(duration),
                        "nanoseconds_per_evaluation_binary64_bits": float_bits(
                            duration
                        ),
                        "checksum_binary64_bits": float_bits(1.0),
                    }
                )
        timing: TimingRecord = {
            "n": 11,
            "cycles": 30,
            "target_nanoseconds": 1,
            "warmup_batches_per_algorithm": 5,
            "cpp_compiler_macro": "test",
            "cplusplus": 201703,
            "adaptive_batch_counts": {algorithm: 1 for algorithm in durations},
            "samples": samples,
            "sink_binary64_bits": float_bits(1.0),
        }
        summary = timing_summary(timing, resamples=2_000)
        gate = expect_object(
            summary["runtime_10000_claim_gate"], "$.runtime_10000_claim_gate"
        )
        self.assertEqual(gate["selected_comparator_algorithm"], "rank")
        ratios = expect_object(
            summary["directional_time_ratios"], "$.directional_time_ratios"
        )
        ratio = expect_object(
            ratios["fastest_other_symmetry_aware_over_occupation"],
            "$.directional_time_ratios.fastest_other_symmetry_aware_over_occupation",
        )
        self.assertEqual(
            bits_float(
                expect_string(
                    ratio["point_estimate_binary64_bits"],
                    "$.directional_time_ratios.fastest_other_symmetry_aware_over_occupation.point_estimate_binary64_bits",
                )
            ),
            6.0,
        )


if __name__ == "__main__":
    unittest.main()
