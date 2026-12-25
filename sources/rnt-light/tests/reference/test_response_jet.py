"""Independent acceptance tests for the deterministic RNT-LIGHT response runner."""

from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import re
import struct
import subprocess
import sys
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
RUNNER = ROOT / "benchmarks" / "response_jet_reference.py"
SCHEMA = ROOT / "benchmarks" / "schema" / "response-jet-benchmark-v1.schema.json"
COORDS = ("one", "eps1", "eps2", "theta", "eps1eps2", "eps1theta", "eps2theta")


def as_float(value: str) -> float:
    """Decode the runner's canonical hexadecimal binary64 representation."""
    return float.fromhex(value)


def longest_second_order_run(ratios: list[str]) -> int:
    longest = 0
    current = 0
    for encoded in ratios:
        ratio = as_float(encoded)
        if 3.0 <= ratio <= 5.0:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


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


def expect_string_list(value: object, path: str) -> list[str]:
    array = expect_array(value, path)
    if not all(isinstance(item, str) for item in array):
        raise AssertionError(f"{path}: expected string array")
    return [expect_string(item, f"{path}[]") for item in array]


def object_field(
    value: dict[str, object], key: str, path: str = "$"
) -> dict[str, object]:
    return expect_object(value.get(key), f"{path}.{key}")


def array_field(value: dict[str, object], key: str, path: str = "$") -> list[object]:
    return expect_array(value.get(key), f"{path}.{key}")


def string_field(value: dict[str, object], key: str, path: str = "$") -> str:
    return expect_string(value.get(key), f"{path}.{key}")


def validate_schema(
    instance: object,
    schema: dict[str, object],
    path: str = "$",
    root_schema: dict[str, object] | None = None,
) -> None:
    """Validate the JSON-Schema keywords used by the versioned report schema."""
    if root_schema is None:
        root_schema = schema
    if "$ref" in schema:
        reference = str(schema["$ref"])
        if not reference.startswith("#/"):
            raise AssertionError(
                f"{path}: unsupported nonlocal reference {reference!r}"
            )
        target: object = root_schema
        for part in reference[2:].split("/"):
            target_object = expect_object(target, f"{path}: unresolved reference")
            if part not in target_object:
                raise AssertionError(f"{path}: unresolved reference component {part!r}")
            target = target_object[part]
        validate_schema(
            instance,
            expect_object(target, f"{path}: referenced schema is not an object"),
            path,
            root_schema,
        )
        return
    if "const" in schema and instance != schema["const"]:
        raise AssertionError(f"{path}: expected constant {schema['const']!r}")
    expected_type = schema.get("type")
    type_map = {
        "object": dict,
        "string": str,
        "boolean": bool,
        "integer": int,
        "array": list,
        "null": type(None),
    }
    expected_types = (
        expected_type if isinstance(expected_type, list) else [expected_type]
    )
    if expected_type is not None:
        matches = any(
            isinstance(kind, str)
            and kind in type_map
            and isinstance(instance, type_map[kind])
            and not (kind == "integer" and isinstance(instance, bool))
            for kind in expected_types
        )
        if not matches:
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
            raise AssertionError(f"{path}: string does not match {schema['pattern']!r}")
    if isinstance(instance, dict):
        required = expect_array(schema.get("required", []), f"{path}.required")
        for raw_key in required:
            key = expect_string(raw_key, f"{path}.required[]")
            if key not in instance:
                raise AssertionError(f"{path}: missing required property {key!r}")
        if len(instance) < expect_int(
            schema.get("minProperties", 0), f"{path}.minProperties"
        ):
            raise AssertionError(f"{path}: too few properties")
        properties = expect_object(schema.get("properties", {}), f"{path}.properties")
        for key, raw_child_schema in properties.items():
            if key in instance:
                child_schema = expect_object(
                    raw_child_schema, f"{path}.{key}: invalid schema"
                )
                validate_schema(
                    instance[key], child_schema, f"{path}.{key}", root_schema
                )
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            if key in properties:
                continue
            if additional is False:
                raise AssertionError(f"{path}: unexpected property {key!r}")
            if isinstance(additional, dict):
                validate_schema(value, additional, f"{path}.{key}", root_schema)
    if isinstance(instance, list):
        if len(instance) < expect_int(schema.get("minItems", 0), f"{path}.minItems"):
            raise AssertionError(f"{path}: too few items")
        if "maxItems" in schema and len(instance) > expect_int(
            schema["maxItems"], f"{path}.maxItems"
        ):
            raise AssertionError(f"{path}: too many items")
        prefix = expect_array(schema.get("prefixItems", []), f"{path}.prefixItems")
        for index, raw_child_schema in enumerate(prefix):
            if index < len(instance):
                child_schema = expect_object(
                    raw_child_schema, f"{path}[{index}]: invalid schema"
                )
                validate_schema(
                    instance[index], child_schema, f"{path}[{index}]", root_schema
                )
        items = schema.get("items", {})
        for index in range(len(prefix), len(instance)):
            if items is False:
                raise AssertionError(f"{path}: unexpected item at index {index}")
            if isinstance(items, dict):
                validate_schema(instance[index], items, f"{path}[{index}]", root_schema)


class ResponseJetReferenceTest(unittest.TestCase):
    def run_reference(self) -> bytes:
        completed = subprocess.run(
            [sys.executable, str(RUNNER)],
            cwd=ROOT,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=120,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr.decode())
        self.assertEqual(completed.stderr, b"")
        return completed.stdout

    def payload(self) -> dict[str, object]:
        return expect_object(json.loads(self.run_reference()), "$")

    def test_versioned_schema_and_provenance(self) -> None:
        payload = self.payload()
        schema = expect_object(
            json.loads(SCHEMA.read_text(encoding="utf-8")), "$schema"
        )
        validate_schema(payload, schema)

        wrong_n = copy.deepcopy(payload)
        object_field(wrong_n, "input")["n"] = 63
        with self.assertRaises(AssertionError):
            validate_schema(wrong_n, schema)
        missing_metric = copy.deepcopy(payload)
        missing_direct = object_field(missing_metric, "direct_algebra_thomas")
        missing_residuals = object_field(missing_direct, "residuals")
        missing_one = object_field(missing_residuals, "one")
        del missing_one["equation_scaled_inf"]
        with self.assertRaises(AssertionError):
            validate_schema(missing_metric, schema)
        invented_gate = copy.deepcopy(payload)
        object_field(invented_gate, "acceptance_gates")["invented_gate"] = True
        with self.assertRaises(AssertionError):
            validate_schema(invented_gate, schema)

        self.assertEqual(
            schema["$schema"], "https://json-schema.org/draft/2020-12/schema"
        )
        self.assertEqual(schema["$id"], "urn:rnt-light:response-jet-benchmark:v1")
        for raw_required in array_field(schema, "required", "$schema"):
            required = expect_string(raw_required, "$schema.required[]")
            self.assertIn(required, payload)
        self.assertEqual(payload["schema"], "rnt-light.response-jet-benchmark.v1")
        schema_artifact = object_field(payload, "schema_artifact")
        self.assertEqual(
            schema_artifact["path"],
            "benchmarks/schema/response-jet-benchmark-v1.schema.json",
        )
        self.assertEqual(
            schema_artifact["sha256"],
            hashlib.sha256(SCHEMA.read_bytes()).hexdigest(),
        )

        provenance = object_field(payload, "provenance")
        binary64 = object_field(provenance, "ieee754_binary64", "$.provenance")
        self.assertTrue(provenance["ieee754_binary64_verified"])
        self.assertTrue(string_field(binary64, "declared_format").startswith("IEEE"))
        self.assertEqual(binary64["struct_size_bytes"], struct.calcsize("d"))
        self.assertEqual(binary64["radix"], 2)
        self.assertEqual(binary64["mantissa_bits"], 53)
        self.assertEqual(binary64["maximum_binary_exponent"], 1024)
        self.assertEqual(binary64["rounding_mode"], 1)
        self.assertEqual(
            provenance["source_sha256"], hashlib.sha256(RUNNER.read_bytes()).hexdigest()
        )
        self.assertEqual(
            provenance["lake_manifest_sha256"],
            hashlib.sha256((ROOT / "lake-manifest.json").read_bytes()).hexdigest(),
        )
        self.assertEqual(
            provenance["lean_toolchain"],
            (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip(),
        )

        expected_digest = payload.pop("canonical_payload_sha256_before_digest_field")
        canonical = json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
        self.assertEqual(expected_digest, hashlib.sha256(canonical).hexdigest())

    def test_raw_acceptance_metrics(self) -> None:
        payload = self.payload()
        input_record = object_field(payload, "input")
        self.assertEqual(input_record["n"], 64)
        self.assertEqual(
            input_record["base_operator"],
            "tridiagonal(lower=-1,diagonal=3,upper=-1)",
        )
        self.assertEqual(input_record["rhs"], "b[i]=1+(i+1)/(n+1), i=0..n-1")
        expected_rhs = [1.0 + (i + 1.0) / 65.0 for i in range(64)]
        expected_rhs_bytes = json.dumps(
            [value.hex() for value in expected_rhs],
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
        self.assertEqual(
            input_record["rhs_vector_sha256"],
            hashlib.sha256(expected_rhs_bytes).hexdigest(),
        )
        self.assertEqual(as_float(string_field(input_record, "omega", "$.input")), 0.25)
        self.assertEqual(
            [
                as_float(expect_string(value, "$.input.finite_difference_h[]"))
                for value in array_field(input_record, "finite_difference_h", "$.input")
            ],
            [2.0 ** (-k) for k in range(4, 11)],
        )
        edge_perturbations = array_field(input_record, "edge_perturbations", "$.input")
        self.assertEqual(
            [
                expect_object(item, "$.input.edge_perturbations[]")["zero_based_edge"]
                for item in edge_perturbations
            ],
            [31, 32, 33],
        )

        direct = object_field(payload, "direct_algebra_thomas")
        residuals = object_field(direct, "residuals", "$.direct_algebra_thomas")
        max_residual = max(
            as_float(
                string_field(
                    expect_object(record, "$.direct_algebra_thomas.residuals[]"),
                    "equation_scaled_inf",
                    "$.direct_algebra_thomas.residuals[]",
                )
            )
            for record in residuals.values()
        )
        direct_agreement = object_field(
            direct, "agreement_to_tangent", "$.direct_algebra_thomas"
        )
        max_agreement = max(
            as_float(
                expect_string(value, "$.direct_algebra_thomas.agreement_to_tangent[]")
            )
            for value in direct_agreement.values()
        )
        self.assertLessEqual(max_residual, 1e-12)
        self.assertLessEqual(max_agreement, 1e-9)
        self.assertEqual(
            direct["operation_counters"],
            {
                "ae_inv": 64,
                "ae_mul": 316,
                "ae_sub": 189,
                "factorizations": 1,
                "real_add": 6267,
                "real_div": 64,
                "real_mul": 8116,
                "real_neg": 384,
                "rhs_solves": 1,
            },
        )

        tangent = object_field(payload, "tangent_baseline")
        tangent_norms = object_field(
            tangent, "component_inf_norms", "$.tangent_baseline"
        )
        self.assertEqual(
            tangent["operation_counters"],
            {
                "edge_matvecs": 9,
                "factorizations": 1,
                "real_add": 1146,
                "real_div": 511,
                "real_mul": 1329,
                "real_neg": 9,
                "rhs_solves": 7,
            },
        )
        self.assertEqual(
            payload["finite_difference_operation_counters"],
            {
                "factorizations": 126,
                "fd_vector_combinations": 42,
                "parameter_evaluations": 126,
                "real_add": 23814,
                "real_div": 16002,
                "real_mul": 23814,
                "rhs_solves": 126,
            },
        )
        self.assertEqual(
            payload["richardson_operation_counters"],
            {
                "ae_add": 16340,
                "ae_mul": 16340,
                "ae_scale": 5504,
                "ae_sub": 5504,
                "real_add": 348988,
                "real_mul": 348988,
                "residual_checks": 86,
                "richardson_iterations": 86,
                "tridiagonal_matvecs": 86,
            },
        )
        self.assertGreaterEqual(
            min(
                as_float(
                    expect_string(tangent_norms[name], f"$.tangent_baseline.{name}")
                )
                for name in COORDS[1:]
            ),
            1e-4,
        )
        finite_differences = object_field(payload, "finite_differences")
        for section_name in ("first", "mixed"):
            section = object_field(
                finite_differences, section_name, "$.finite_differences"
            )
            for raw_record in section.values():
                record = expect_object(
                    raw_record, f"$.finite_differences.{section_name}[]"
                )
                self.assertGreaterEqual(
                    longest_second_order_run(
                        expect_string_list(
                            record.get("halving_ratios"),
                            f"$.finite_differences.{section_name}[].halving_ratios",
                        )
                    ),
                    3,
                )
                self.assertLessEqual(
                    min(
                        as_float(value)
                        for value in expect_string_list(
                            record.get("relative_errors"),
                            f"$.finite_differences.{section_name}[].relative_errors",
                        )
                    ),
                    1e-5,
                )

        rich = object_field(payload, "richardson")
        self.assertTrue(rich["converged"])
        self.assertLessEqual(
            expect_int(rich.get("iterations"), "$.richardson.iterations"), 512
        )
        self.assertLessEqual(
            as_float(string_field(rich, "final_component_residual")), 1e-10
        )
        rich_agreement = object_field(rich, "agreement_to_direct", "$.richardson")
        self.assertLessEqual(
            max(
                as_float(expect_string(value, "$.richardson.agreement_to_direct[]"))
                for value in rich_agreement.values()
            ),
            1e-8,
        )
        physical_energy = object_field(rich, "base_physical_energy", "$.richardson")
        self.assertLessEqual(
            as_float(
                string_field(
                    physical_energy,
                    "max_positive_step_in_machine_eps",
                    "$.richardson.base_physical_energy",
                )
            ),
            100.0,
        )

    def test_negative_controls_from_raw_values(self) -> None:
        payload = self.payload()
        controls = object_field(payload, "negative_controls")
        full = object_field(controls, "full_canary", "$.negative_controls")
        self.assertEqual(
            [
                as_float(value)
                for value in expect_string_list(
                    full.get("s_squared"), "$.negative_controls.full_canary.s_squared"
                )
            ],
            [0.0, 0.0, 0.0, 0.0, 2.0, 2.0, 2.0],
        )
        self.assertTrue(
            all(
                as_float(value) == 0.0
                for value in expect_string_list(
                    full.get("s_cubed"), "$.negative_controls.full_canary.s_cubed"
                )
            )
        )
        wrong_inverse = as_float(
            string_field(
                full,
                "linear_inverse_residual_inf",
                "$.negative_controls.full_canary",
            )
        )
        correct_inverse = as_float(
            string_field(
                full,
                "quadratic_inverse_residual_inf",
                "$.negative_controls.full_canary",
            )
        )
        self.assertGreater(wrong_inverse, 1e-3)
        self.assertLessEqual(correct_inverse, 1e-15)
        self.assertGreaterEqual(wrong_inverse, 1e6 * correct_inverse)
        self.assertTrue(controls["theta_zero_divisor_detected"])
        negative_ratios = object_field(payload, "negative_control_ratios")
        self.assertIs(
            negative_ratios["linear_to_quadratic_inverse_residual"],
            None,
        )

        power_sums = object_field(
            controls, "power_sums_eps1_eps2", "$.negative_controls"
        )
        for degree in range(3, 6):
            self.assertTrue(
                all(
                    as_float(value) == 0.0
                    for value in expect_string_list(
                        power_sums.get(str(degree)),
                        f"$.negative_controls.power_sums_eps1_eps2.{degree}",
                    )
                )
            )
        omitted = object_field(
            controls,
            "omitted_mixed_order_equation_residuals",
            "$.negative_controls",
        )
        direct = object_field(payload, "direct_algebra_thomas")
        residuals = object_field(direct, "residuals", "$.direct_algebra_thomas")
        for name, raw_wrong_encoded in omitted.items():
            wrong = as_float(
                expect_string(
                    raw_wrong_encoded,
                    f"$.negative_controls.omitted_mixed_order_equation_residuals.{name}",
                )
            )
            residual = object_field(
                residuals, name, "$.direct_algebra_thomas.residuals"
            )
            correct = as_float(
                string_field(
                    residual,
                    "equation_scaled_inf",
                    f"$.direct_algebra_thomas.residuals.{name}",
                )
            )
            self.assertGreater(wrong, 1e-3)
            self.assertGreaterEqual(wrong, 1e6 * correct)

        nilflow = object_field(controls, "nilpotent_only_flow", "$.negative_controls")
        self.assertEqual(as_float(string_field(nilflow, "scalar_part_t0")), 1.0)
        self.assertEqual(as_float(string_field(nilflow, "scalar_part_t16")), 1.0)
        self.assertEqual(
            as_float(string_field(nilflow, "unit_step_increment_norm_t0_t1")),
            as_float(string_field(nilflow, "unit_step_increment_norm_t1_t2")),
        )

    def test_acceptance_verdict_matches_independent_checks(self) -> None:
        payload = self.payload()
        self.assertIs(payload["all_passed"], True)
        acceptance_gates = object_field(payload, "acceptance_gates")
        self.assertTrue(acceptance_gates)
        self.assertTrue(all(acceptance_gates.values()))

    def test_same_host_same_python_output_is_byte_deterministic(self) -> None:
        self.assertEqual(self.run_reference(), self.run_reference())


if __name__ == "__main__":
    unittest.main()
