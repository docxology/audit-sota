#!/usr/bin/env python3
"""Independent semantic validation for the versioned star benchmark artifact.

JSON Schema closes the document shape.  This validator closes relationships that
JSON Schema cannot express conveniently: nested ``n`` identities, exact sweep
coverage, interleaving, batch metadata, and statistics derived from raw samples.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import random
import re
import subprocess
import statistics
import struct
import sys
from collections import defaultdict
from fractions import Fraction
from typing import Mapping, Sequence


ALGORITHMS = ("dense", "occupation", "rank", "closed")
FULL_N = tuple(range(4, 12))
SMOKE_N = tuple(range(0, 7))
FULL_FRACTION_RANGE = (0, 5)
SMOKE_FRACTION_RANGE = (0, 3)
MIN_CYCLES = 30
MIN_BOOTSTRAP_RESAMPLES = 100_000
DEFAULT_SCHEMA_PATH = (
    pathlib.Path(__file__).resolve().parents[1]
    / "schema"
    / "star-response-benchmark-v1.schema.json"
)


class ArtifactValidationError(ValueError):
    """The artifact is well-shaped JSON but violates its semantic contract."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArtifactValidationError(message)


def expect_object(value: object, message: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ArtifactValidationError(message)
    return value


def expect_array(value: object, message: str) -> list[object]:
    if not isinstance(value, list):
        raise ArtifactValidationError(message)
    return value


def expect_int(value: object, message: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        raise ArtifactValidationError(message)
    return value


def expect_string(value: object, message: str) -> str:
    if not isinstance(value, str):
        raise ArtifactValidationError(message)
    return value


def canonical_json_bytes(value: object) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def validate_json_schema(
    instance: object,
    schema: Mapping[str, object],
    *,
    path: str = "$",
    root_schema: Mapping[str, object] | None = None,
) -> None:
    """Apply the closed JSON-Schema subset used by the versioned artifact."""
    if root_schema is None:
        root_schema = schema
    all_of = expect_array(schema.get("allOf", []), f"{path}: invalid allOf")
    for raw_branch in all_of:
        branch = expect_object(raw_branch, f"{path}: invalid allOf branch")
        validate_json_schema(instance, branch, path=path, root_schema=root_schema)
    if "oneOf" in schema:
        matches = 0
        one_of = expect_array(schema["oneOf"], f"{path}: invalid oneOf")
        for raw_branch in one_of:
            branch = expect_object(raw_branch, f"{path}: invalid oneOf branch")
            try:
                validate_json_schema(
                    instance, branch, path=path, root_schema=root_schema
                )
                matches += 1
            except ArtifactValidationError:
                pass
        require(matches == 1, f"{path}: expected exactly one schema branch")
    if "$ref" in schema:
        reference = str(schema["$ref"])
        require(
            reference.startswith("#/"),
            f"{path}: only local schema references are supported",
        )
        target: object = root_schema
        for component in reference[2:].split("/"):
            target_object = expect_object(
                target, f"{path}: unresolved schema reference"
            )
            require(component in target_object, f"{path}: unresolved schema reference")
            target = target_object[component]
        validate_json_schema(
            instance,
            expect_object(target, f"{path}: schema reference is not an object"),
            path=path,
            root_schema=root_schema,
        )
        return
    if "const" in schema:
        require(instance == schema["const"], f"{path}: constant mismatch")
    if "enum" in schema:
        enum_values = expect_array(schema["enum"], f"{path}: invalid enum")
        require(instance in enum_values, f"{path}: value is outside enum")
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
        require(
            isinstance(instance, expected_class)
            and not (expected_type == "integer" and isinstance(instance, bool)),
            f"{path}: expected {expected_type}",
        )
    if (
        isinstance(instance, int)
        and not isinstance(instance, bool)
        and "minimum" in schema
    ):
        minimum = expect_int(schema["minimum"], f"{path}: invalid integer minimum")
        require(instance >= minimum, f"{path}: integer below minimum")
    if isinstance(instance, str) and "pattern" in schema:
        require(
            re.fullmatch(str(schema["pattern"]), instance) is not None,
            f"{path}: string pattern mismatch",
        )
    if isinstance(instance, dict):
        properties = expect_object(
            schema.get("properties", {}), f"{path}: invalid schema properties"
        )
        required = expect_array(schema.get("required", []), f"{path}: invalid required")
        for raw_key in required:
            key = expect_string(raw_key, f"{path}: required key is not a string")
            require(key in instance, f"{path}: missing {key!r}")
        for key, value in instance.items():
            if key not in properties:
                require(
                    schema.get("additionalProperties", True) is not False,
                    f"{path}: unexpected {key!r}",
                )
            else:
                child = expect_object(
                    properties[key], f"{path}.{key}: invalid child schema"
                )
                validate_json_schema(
                    value, child, path=f"{path}.{key}", root_schema=root_schema
                )
    if isinstance(instance, list):
        min_items = expect_int(schema.get("minItems", 0), f"{path}: invalid minItems")
        require(len(instance) >= min_items, f"{path}: too few items")
        if "maxItems" in schema:
            max_items = expect_int(schema["maxItems"], f"{path}: invalid maxItems")
            require(len(instance) <= max_items, f"{path}: too many items")
        prefix = expect_array(
            schema.get("prefixItems", []), f"{path}: invalid prefixItems"
        )
        for index, raw_item_schema in enumerate(prefix):
            if index < len(instance):
                item_schema = expect_object(
                    raw_item_schema, f"{path}[{index}]: invalid item schema"
                )
                validate_json_schema(
                    instance[index],
                    item_schema,
                    path=f"{path}[{index}]",
                    root_schema=root_schema,
                )
        item_schema = schema.get("items", {})
        for index in range(len(prefix), len(instance)):
            require(
                item_schema is not False, f"{path}: unexpected item at index {index}"
            )
            if isinstance(item_schema, dict):
                validate_json_schema(
                    instance[index],
                    item_schema,
                    path=f"{path}[{index}]",
                    root_schema=root_schema,
                )


def bits_float(bits: object) -> float:
    encoded = expect_string(bits, "invalid binary64 encoding")
    require(len(encoded) == 16, "invalid binary64 encoding")
    try:
        value = struct.unpack(">d", bytes.fromhex(encoded))[0]
    except (ValueError, struct.error) as error:
        raise ArtifactValidationError("invalid binary64 encoding") from error
    require(math.isfinite(value), "non-finite binary64 value")
    return value


def float_bits(value: float) -> str:
    require(math.isfinite(value), "non-finite derived statistic")
    return struct.pack(">d", value).hex()


def occupation_order(n: int) -> list[list[int]]:
    return [
        [n - active, x_only, active - mixed - x_only, mixed]
        for active in range(n + 1)
        for mixed in range(active + 1)
        for x_only in range(active - mixed + 1)
    ]


def vector_digest(encoded_values: Sequence[object]) -> str:
    try:
        raw = b"".join(bytes.fromhex(str(value)) for value in encoded_values)
    except ValueError as error:
        raise ArtifactValidationError("invalid coefficient encoding") from error
    return hashlib.sha256(raw).hexdigest()


def radial_closed(n: int, active: int, mixed: int) -> Fraction:
    q = Fraction(-1, 2 * (n + 2))
    return Fraction(2, n + 2) * sum(
        (
            Fraction(math.comb(mixed, ell))
            * q ** (active + ell)
            * math.factorial(active + ell)
            for ell in range(mixed + 1)
        ),
        Fraction(0),
    )


def recurrence_scaled_residual(
    n: int, order: Sequence[Sequence[int]], values: Sequence[float]
) -> float:
    lookup = {
        tuple(coordinate): value
        for coordinate, value in zip(order, values, strict=True)
    }
    d0 = 0.5 * (n + 2)
    worst = 0.0
    for coordinate, value in lookup.items():
        a0, a1, a2, a3 = coordinate
        terms = (
            (a1, (a0 + 1, a1 - 1, a2, a3)),
            (a2, (a0 + 1, a1, a2 - 1, a3)),
            (a3, (a0, a1, a2 + 1, a3 - 1)),
            (a3, (a0, a1 + 1, a2, a3 - 1)),
            (a3, (a0 + 1, a1, a2, a3 - 1)),
        )
        predecessor_sum = 0.0
        predecessor_abs = 0.0
        for multiplicity, predecessor in terms:
            if multiplicity:
                weighted = multiplicity * lookup[predecessor]
                predecessor_sum += weighted
                predecessor_abs += abs(weighted)
        rhs = 1.0 if coordinate == (n, 0, 0, 0) else 0.0
        d_term = d0 * value
        z_term = 0.25 * predecessor_sum
        denominator = max(1.0, abs(d_term), 0.25 * predecessor_abs, abs(rhs))
        worst = max(worst, abs(d_term + z_term - rhs) / denominator)
    return worst


def expected_counters(algorithm: str, n: int) -> dict[str, int]:
    words = 4**n
    output = math.comb(n + 3, 3)
    radial = math.comb(n + 2, 2)
    tetrahedral = math.comb(n + 2, 3)
    if algorithm == "dense":
        predecessors = 0 if n == 0 else 5 * n * 4 ** (n - 1)
        values = {
            "predecessor_terms": predecessors,
            "coordinate_reads": predecessors + output,
            "coordinate_writes": words + output,
            "output_materializations": output,
            "real_div": 2,
            "real_add": predecessors,
            "real_mul": words - 1,
        }
    elif algorithm == "occupation":
        predecessors = 5 * tetrahedral
        values = {
            "predecessor_terms": predecessors,
            "coordinate_reads": predecessors,
            "coordinate_writes": output,
            "output_materializations": output,
            "real_div": 2,
            "real_add": predecessors,
            "real_mul": predecessors + output - 1,
        }
    elif algorithm == "rank":
        predecessors = 3 * n * (n + 1) // 2
        values = {
            "predecessor_terms": predecessors,
            "coordinate_reads": predecessors + output,
            "coordinate_writes": radial + output,
            "output_materializations": output,
            "real_div": 2,
            "real_add": predecessors,
            "real_mul": predecessors + radial - 1,
        }
    else:
        values = {
            "closed_form_terms": output,
            "coordinate_reads": output,
            "coordinate_writes": radial + output,
            "output_materializations": output,
            "real_div": 2 + tetrahedral,
            "real_add": tetrahedral,
            "real_mul": 2 * radial + 2 * n + 3 * tetrahedral,
        }
    return {name: count for name, count in values.items() if count}


def validate_memory(
    memory: object, *, internal: int, output: int, aliases: bool
) -> None:
    record = expect_object(memory, "algorithm memory report is not an object")
    working = expect_int(
        record.get("working_state_bytes"), "memory report contains a non-integer"
    )
    returned = expect_int(
        record.get("returned_output_bytes"), "memory report contains a non-integer"
    )
    logical = expect_int(
        record.get("logical_peak_coefficient_bytes"),
        "memory report contains a non-integer",
    )
    rss = expect_int(
        record.get("process_peak_rss_bytes"), "memory report contains a non-integer"
    )
    require(
        working >= 8 * internal and working % 8 == 0,
        "working-state memory is impossible",
    )
    require(
        returned >= 8 * output and returned % 8 == 0,
        "returned-output memory is impossible",
    )
    require(
        record.get("working_state_aliases_output") is aliases,
        "memory alias identity mismatch",
    )
    expected_logical = working if aliases else working + returned
    require(logical == expected_logical, "logical peak memory sum mismatch")
    require(rss >= logical, "process RSS is smaller than owned coefficient storage")


def validate_correctness(
    payload: Mapping[str, object], expected_n: Sequence[int]
) -> tuple[float, float, float, float, float]:
    runs = expect_array(
        payload.get("correctness_runs"), "correctness_runs is not an array"
    )
    require(
        [run.get("n") for run in runs if isinstance(run, dict)] == list(expected_n),
        "correctness run sweep does not match declared scope",
    )
    max_residual = 0.0
    max_pairwise_absolute = 0.0
    max_pairwise_relative = 0.0
    max_exact_relative = 0.0
    minimum_named = math.inf
    for n, raw_run in zip(expected_n, runs, strict=True):
        run = expect_object(raw_run, "correctness run is not an object")
        expected_order = occupation_order(n)
        expected_count = math.comb(n + 3, 3)
        expected_radial = math.comb(n + 2, 2)
        require(
            run.get("dense_coordinate_count") == 4**n, "dense coordinate count mismatch"
        )
        require(
            run.get("occupation_coordinate_count") == expected_count,
            "occupation coordinate count mismatch",
        )
        require(
            run.get("radial_class_count") == expected_radial,
            "radial class count mismatch",
        )
        require(
            run.get("occupation_order") == expected_order,
            "canonical occupation order mismatch",
        )
        require(
            run.get("occupation_order_sha256")
            == hashlib.sha256(canonical_json_bytes(expected_order)).hexdigest(),
            "occupation order digest mismatch",
        )
        reports = expect_object(
            run.get("algorithms"), "algorithm report keys or order mismatch"
        )
        require(
            set(reports) == set(ALGORITHMS), "algorithm report keys or order mismatch"
        )
        values: dict[str, list[float]] = {}
        exact = [
            float(radial_closed(n, n - coordinate[0], coordinate[3]))
            for coordinate in expected_order
        ]
        for algorithm in ALGORITHMS:
            report = expect_object(
                reports[algorithm], "algorithm report is not an object"
            )
            require(
                report.get("n") == n, "nested algorithm n differs from enclosing run"
            )
            require(
                report.get("algorithm") == algorithm,
                "nested algorithm identity mismatch",
            )
            require(
                report.get("coordinate_count") == expected_count,
                "algorithm output coordinate count mismatch",
            )
            require(
                report.get("radial_class_count") == expected_radial,
                "algorithm radial count mismatch",
            )
            expected_internal = 4**n if algorithm == "dense" else expected_count
            if algorithm in ("rank", "closed"):
                expected_internal = expected_radial
            require(
                report.get("internal_coordinate_count") == expected_internal,
                "algorithm internal coordinate count mismatch",
            )
            output = expect_array(
                report.get("output_binary64_bits"), "algorithm output length mismatch"
            )
            require(len(output) == expected_count, "algorithm output length mismatch")
            decoded = [bits_float(encoded) for encoded in output]
            require(
                report.get("output_sha256") == vector_digest(output),
                "algorithm output digest mismatch",
            )
            residual = recurrence_scaled_residual(n, expected_order, decoded)
            require(
                report.get("independent_recurrence_scaled_residual_binary64_bits")
                == float_bits(residual),
                "stored recurrence residual mismatch",
            )
            exact_absolute = max(
                (
                    abs(observed - reference)
                    for observed, reference in zip(decoded, exact, strict=True)
                ),
                default=0.0,
            )
            exact_relative = max(
                (
                    abs(observed - reference) / abs(reference)
                    for observed, reference in zip(decoded, exact, strict=True)
                    if reference
                ),
                default=0.0,
            )
            require(
                report.get("exact_fraction_absolute_inf_binary64_bits")
                == float_bits(exact_absolute),
                "stored exact absolute error mismatch",
            )
            require(
                report.get("exact_fraction_relative_inf_binary64_bits")
                == float_bits(exact_relative),
                "stored exact relative error mismatch",
            )
            require(
                report.get("operation_counters") == expected_counters(algorithm, n),
                "operation counter identity mismatch",
            )
            validate_memory(
                report.get("memory"),
                internal=expected_internal,
                output=expected_count,
                aliases=algorithm == "occupation",
            )
            require(
                report.get("permutation_orientation_canary") is True,
                "permutation orientation canary failed",
            )
            if algorithm == "dense":
                require(
                    report.get("dense_vector_fnv1a64") != "0000000000000000",
                    "dense full-vector digest is vacuous",
                )
                for field in (
                    "internal_scaled_residual_binary64_bits",
                    "reverse_permutation_difference_binary64_bits",
                    "cycle_permutation_difference_binary64_bits",
                    "dense_orbit_spread_binary64_bits",
                ):
                    require(
                        bits_float(report.get(field)) <= 1.0e-12,
                        f"dense diagnostic {field} failed",
                    )
            values[algorithm] = decoded
            max_residual = max(max_residual, residual)
            max_exact_relative = max(max_exact_relative, exact_relative)

        expected_pairwise: dict[str, dict[str, str]] = {}
        for left_index, left in enumerate(ALGORITHMS):
            for right in ALGORITHMS[left_index + 1 :]:
                absolute = max(
                    (
                        abs(a - b)
                        for a, b in zip(values[left], values[right], strict=True)
                    ),
                    default=0.0,
                )
                relative = max(
                    (
                        abs(a - b) / abs(reference)
                        for a, b, reference in zip(
                            values[left], values[right], exact, strict=True
                        )
                        if reference
                    ),
                    default=0.0,
                )
                expected_pairwise[f"{left}_vs_{right}"] = {
                    "absolute_inf_binary64_bits": float_bits(absolute),
                    "relative_to_exact_inf_binary64_bits": float_bits(relative),
                }
                max_pairwise_absolute = max(max_pairwise_absolute, absolute)
                max_pairwise_relative = max(max_pairwise_relative, relative)
        require(
            run.get("pairwise_agreement") == expected_pairwise,
            "stored pairwise agreement mismatch",
        )

        sentinels: dict[str, tuple[int, int, int, int]] = {}
        if n >= 1:
            sentinels = {
                "x_first": (n - 1, 1, 0, 0),
                "y_first": (n - 1, 0, 1, 0),
                "same_leaf_mixed": (n - 1, 0, 0, 1),
            }
        if n >= 2:
            sentinels["different_leaf_xy"] = (n - 2, 1, 1, 0)
        order_index = {
            tuple(coordinate): index for index, coordinate in enumerate(expected_order)
        }
        named = {
            name: abs(values["dense"][order_index[coordinate]])
            for name, coordinate in sentinels.items()
        }
        stored_named = {
            name: float_bits(value) for name, value in sorted(named.items())
        }
        require(
            run.get("named_channel_absolute_values_binary64_bits") == stored_named,
            "stored named-channel values mismatch",
        )
        run_minimum = min(named.values()) if named else 1.0
        require(
            run.get("minimum_named_channel_absolute_value_binary64_bits")
            == float_bits(run_minimum),
            "stored named-channel minimum mismatch",
        )
        require(
            run.get("all_correctness_checks_passed") is True,
            "correctness run verdict is not true",
        )
        if n >= 1:
            minimum_named = min(minimum_named, run_minimum)
    if minimum_named == math.inf:
        minimum_named = 1.0
    return (
        max_residual,
        max_pairwise_absolute,
        max_pairwise_relative,
        max_exact_relative,
        minimum_named,
    )


def validate_fraction_oracle(
    payload: Mapping[str, object], expected_range: tuple[int, int]
) -> None:
    oracle = expect_object(
        payload.get("fraction_oracle"), "fraction_oracle is not an object"
    )
    require(
        oracle.get("range") == list(expected_range), "fraction oracle range mismatch"
    )
    per_n = expect_array(oracle.get("per_n"), "fraction_oracle.per_n is not an array")
    expected_n = list(range(expected_range[0], expected_range[1] + 1))
    require(
        [row.get("n") for row in per_n if isinstance(row, dict)] == expected_n,
        "fraction oracle rows do not cover the declared range",
    )
    for n, raw_row in zip(expected_n, per_n, strict=True):
        row = expect_object(raw_row, "fraction oracle row is not an object")
        require(
            row.get("dense_coordinate_count") == 4**n,
            "fraction oracle dense count mismatch",
        )
        require(
            row.get("occupation_coordinate_count") == math.comb(n + 3, 3),
            "fraction oracle occupation count mismatch",
        )
        require(
            row.get("radial_class_count") == math.comb(n + 2, 2),
            "fraction oracle radial count mismatch",
        )
        require(
            row.get("physical_equation_residual")
            == {"numerator": "0", "denominator": "1"},
            "fraction oracle physical residual is nonzero",
        )
        exact_values: list[Fraction] = []
        for code in range(4**n):
            digits = [(code >> (2 * factor)) & 3 for factor in range(n)]
            exact_values.append(
                radial_closed(n, sum(digit != 0 for digit in digits), digits.count(3))
            )
        canonical = ";".join(
            f"{value.numerator}/{value.denominator}" for value in exact_values
        )
        require(
            row.get("exact_vector_sha256")
            == hashlib.sha256(canonical.encode("ascii")).hexdigest(),
            "fraction oracle exact-vector digest mismatch",
        )
    require(
        oracle.get("paths")
        == [
            "finite tensor-algebra geometric inverse",
            "full physical coefficient equations with exact Gaussian inverse",
        ],
        "fraction oracle path identities mismatch",
    )
    expected_lean_table = [
        (0, 0, Fraction(2, 5)),
        (1, 0, Fraction(-1, 25)),
        (1, 1, Fraction(-4, 125)),
        (2, 0, Fraction(1, 125)),
        (2, 1, Fraction(7, 1250)),
        (2, 2, Fraction(13, 3125)),
        (3, 0, Fraction(-3, 1250)),
        (3, 1, Fraction(-9, 6250)),
        (3, 2, Fraction(-3, 3125)),
        (3, 3, Fraction(-21, 31250)),
    ]
    expected_lean_records = [
        {
            "active": active,
            "mixed": mixed,
            "value": {
                "numerator": str(value.numerator),
                "denominator": str(value.denominator),
            },
        }
        for active, mixed, value in expected_lean_table
    ]
    require(
        oracle.get("lean_n3_table") == expected_lean_records,
        "Lean n=3 oracle table mismatch",
    )
    require(
        oracle.get("all_exact_checks_passed") is True,
        "fraction oracle verdict is not true",
    )


def validate_negative_controls(payload: Mapping[str, object]) -> None:
    def fraction(numerator: int, denominator: int) -> dict[str, str]:
        return {"numerator": str(numerator), "denominator": str(denominator)}

    expected = {
        "zero_leaf_base": {
            "observed": fraction(1, 1),
            "expected": fraction(1, 1),
            "passed": True,
        },
        "missing_two_r": {
            "mutant_value": fraction(3, 256),
            "correct_value": fraction(5, 512),
            "correct_equation_residual_magnitude": fraction(1, 256),
            "passed": True,
        },
        "common_coefficient_not_orbit_total": {
            "common_coefficient": fraction(-1, 16),
            "wrong_orbit_total": fraction(-1, 8),
            "passed": True,
        },
        "quadratic_inverse_term_required": {
            "linear_truncation_residual_magnitude": fraction(1, 18),
            "passed": True,
        },
        "global_cube_is_nonzero": {"z2_cube_word_31": fraction(6, 1), "passed": True},
        "permutation_orientation": {
            "cycle_image_local_x0_word": 4,
            "inverse_cycle_image_local_x0_word": 16,
            "passed": True,
        },
        "asymmetric_input_rejected": {
            "weighted_x0_first_response": fraction(-1, 8),
            "weighted_x1_first_response": fraction(-1, 16),
            "physical_equation_residual": fraction(0, 1),
            "guard_rejected": True,
            "classification": "non_exchangeable_input",
            "passed": True,
        },
        "orbit_multiplicity": {
            "orbit_x_squared_coefficient": fraction(2, 1),
            "missing_multiplicity_mutant": fraction(1, 1),
            "passed": True,
        },
    }
    require(
        payload.get("negative_controls") == expected,
        "negative-control values or verdicts differ from the versioned falsifiers",
    )


SOURCE_PATHS = {
    "cpp_evaluators": "benchmarks/star/star_benchmark.cpp",
    "python_runner": "benchmarks/star/run_star_benchmark.py",
    "fraction_oracle": "benchmarks/star/star_fraction_oracle.py",
    "semantic_validator": "benchmarks/star/validate_star_artifact.py",
    "json_schema": "benchmarks/schema/star-response-benchmark-v1.schema.json",
    "lean_star_matrix": "RNT/V2/Physics/StarMatrix.lean",
    "lean_star_recurrence": "RNT/V2/Physics/StarOccupationRecurrence.lean",
    "lean_star_radial_bridge": "RNT/V2/Physics/StarRadialBridge.lean",
    "lake_manifest": "lake-manifest.json",
    "lean_toolchain": "lean-toolchain",
}

PROVENANCE_REPLAY_POLICY = {
    "validated": "git commit/tree and every versioned source SHA-256",
    "recorded_only": (
        "temporary binary hash, compiler and Python runtime, CPU/OS, timer, "
        "IEEE-754 environment, and execution timestamp; observations, not remote attestation"
    ),
}


def git_bytes(root: pathlib.Path, *args: str) -> bytes:
    completed = subprocess.run(
        ["git", *args],
        cwd=root,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    require(
        completed.returncode == 0, f"git provenance replay failed: {' '.join(args)}"
    )
    return completed.stdout


def git_is_ancestor(root: pathlib.Path, ancestor: str) -> bool:
    completed = subprocess.run(
        ["git", "merge-base", "--is-ancestor", ancestor, "HEAD"],
        cwd=root,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    require(
        completed.returncode in (0, 1),
        "git provenance ancestry check failed",
    )
    return completed.returncode == 0


def validate_provenance(
    payload: Mapping[str, object], *, repository_root: pathlib.Path
) -> None:
    provenance = expect_object(payload.get("provenance"), "provenance is not an object")
    require(
        provenance.get("replay_policy") == PROVENANCE_REPLAY_POLICY,
        "provenance replay policy mismatch",
    )
    commit = expect_string(
        provenance.get("git_commit_at_execution"), "recorded git commit is missing"
    )
    recorded_tree = expect_string(
        provenance.get("git_tree_at_execution"), "recorded git tree is missing"
    )
    dirty = provenance.get("git_dirty_at_execution")
    require(isinstance(dirty, bool), "recorded dirty flag is missing")
    git_bytes(repository_root, "cat-file", "-e", f"{commit}^{{commit}}")
    actual_tree = (
        git_bytes(repository_root, "rev-parse", f"{commit}^{{tree}}").decode().strip()
    )
    require(
        recorded_tree == actual_tree,
        "recorded git tree does not belong to recorded commit",
    )
    require(
        git_is_ancestor(repository_root, commit),
        "recorded benchmark commit is not an ancestor of current HEAD",
    )

    python_executable = expect_string(
        provenance.get("python_executable"), "recorded Python runtime label is missing"
    )
    require(
        python_executable not in (".", "..")
        and "/" not in python_executable
        and "\\" not in python_executable,
        "recorded Python executable must be a normalized runtime label, not a path",
    )

    recorded_hashes = expect_object(
        provenance.get("source_sha256"), "provenance source-hash identities mismatch"
    )
    require(
        set(recorded_hashes) == set(SOURCE_PATHS),
        "provenance source-hash identities mismatch",
    )
    if dirty:
        current_commit = (
            git_bytes(repository_root, "rev-parse", "HEAD").decode().strip()
        )
        require(
            current_commit == commit,
            "dirty artifact can only be replayed against its original HEAD",
        )
    for identity, relative in SOURCE_PATHS.items():
        if dirty:
            try:
                source = (repository_root / relative).read_bytes()
            except OSError as error:
                raise ArtifactValidationError(
                    f"cannot replay dirty source {relative}: {error}"
                ) from error
        else:
            source = git_bytes(repository_root, "show", f"{commit}:{relative}")
        require(
            recorded_hashes.get(identity) == hashlib.sha256(source).hexdigest(),
            f"provenance source hash mismatch: {identity}",
        )
        if not dirty:
            head_source = git_bytes(repository_root, "show", f"HEAD:{relative}")
            require(
                recorded_hashes.get(identity)
                == hashlib.sha256(head_source).hexdigest(),
                f"current HEAD source differs from benchmark source: {identity}",
            )


def bootstrap_lower_median_ratio(
    ratios: Sequence[float], *, seed: int, resamples: int
) -> float:
    require(len(ratios) >= MIN_CYCLES, "bootstrap series is shorter than the protocol")
    rng = random.Random(seed)
    estimates: list[float] = []
    length = len(ratios)
    for _ in range(resamples):
        estimates.append(
            statistics.median(ratios[rng.randrange(length)] for _ in range(length))
        )
    estimates.sort()
    return estimates[math.floor(0.05 * (resamples - 1))]


def validate_ratio_record(
    record: object,
    numerator: Sequence[float],
    denominator: Sequence[float],
    *,
    seed: int,
    resamples: int,
    verify_bootstrap: bool,
) -> None:
    record = expect_object(record, "ratio record is not an object")
    ratios = [left / right for left, right in zip(numerator, denominator, strict=True)]
    require(
        record.get("estimator") == "median of paired per-cycle ratios",
        "ratio estimator identity mismatch",
    )
    require(record.get("bootstrap_seed") == seed, "bootstrap seed mismatch")
    require(
        record.get("bootstrap_resamples") == resamples,
        "bootstrap resample count mismatch",
    )
    require(
        record.get("point_estimate_binary64_bits")
        == float_bits(statistics.median(ratios)),
        "paired ratio point estimate mismatch",
    )
    if verify_bootstrap:
        expected = bootstrap_lower_median_ratio(ratios, seed=seed, resamples=resamples)
        require(
            record.get("one_sided_lower_95_binary64_bits") == float_bits(expected),
            "bootstrap lower bound mismatch",
        )


def validate_full_timing(
    payload: Mapping[str, object], *, verify_bootstrap: bool
) -> None:
    protocol = expect_object(
        payload.get("timing_protocol"), "timing_protocol is not an object"
    )
    raw = expect_array(
        payload.get("raw_timing_samples"), "raw_timing_samples is not an array"
    )
    summaries = expect_array(
        payload.get("timing_summaries"), "timing_summaries is not an array"
    )
    cycles = expect_int(protocol.get("cycles"), "timing cycle count is too small")
    target = expect_int(
        protocol.get("adaptive_batch_target_ns"), "timing target is too small"
    )
    resamples = expect_int(
        protocol.get("bootstrap_resamples"), "bootstrap resample count is too small"
    )
    require(cycles >= MIN_CYCLES, "timing cycle count is too small")
    require(target >= 200_000_000, "timing target is too small")
    require(
        resamples >= MIN_BOOTSTRAP_RESAMPLES, "bootstrap resample count is too small"
    )
    metadata = expect_array(
        protocol.get("metadata_by_n"), "timing metadata is not an array"
    )
    require(
        [row.get("n") for row in metadata if isinstance(row, dict)] == list(FULL_N),
        "timing metadata n coverage mismatch",
    )
    metadata_by_n: dict[int, dict[str, object]] = {}
    for n, raw_row in zip(FULL_N, metadata, strict=True):
        row = expect_object(raw_row, "timing metadata row is not an object")
        require(row.get("cycles") == cycles, "metadata cycle count mismatch")
        require(row.get("target_nanoseconds") == target, "metadata target mismatch")
        require(
            row.get("warmup_batches_per_algorithm")
            == protocol.get("warmup_batches_per_algorithm"),
            "metadata warmup count mismatch",
        )
        batches = expect_object(
            row.get("adaptive_batch_counts"), "metadata batch-count identities mismatch"
        )
        require(
            set(batches) == set(ALGORITHMS), "metadata batch-count identities mismatch"
        )
        metadata_by_n[n] = row

    require(
        len(raw) == len(FULL_N) * cycles * len(ALGORITHMS),
        "raw timing sample count does not equal n * cycles * algorithms",
    )
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    keyed: dict[tuple[int, int, str], tuple[float, int]] = {}
    for raw_sample in raw:
        sample = expect_object(raw_sample, "timing sample is not an object")
        n = expect_int(sample.get("n"), "timing sample n is outside the declared sweep")
        cycle = expect_int(sample.get("cycle"), "timing sample cycle is out of range")
        position = expect_int(
            sample.get("position"), "timing sample position is out of range"
        )
        algorithm = expect_string(
            sample.get("algorithm"), "timing sample algorithm is unknown"
        )
        require(n in FULL_N, "timing sample n is outside the declared sweep")
        require(0 <= cycle < cycles, "timing sample cycle is out of range")
        require(
            0 <= position < len(ALGORITHMS), "timing sample position is out of range"
        )
        require(algorithm in ALGORITHMS, "timing sample algorithm is unknown")
        batch = expect_int(sample.get("batch_count"), "timing batch is invalid")
        elapsed = expect_int(
            sample.get("elapsed_ns"), "timing elapsed duration is invalid"
        )
        require(batch > 0, "timing batch is invalid")
        require(elapsed > 0, "timing elapsed duration is invalid")
        expected_batches = expect_object(
            metadata_by_n[n].get("adaptive_batch_counts"),
            "metadata batch-count identities mismatch",
        )
        expected_batch = expected_batches[str(algorithm)]
        require(batch == expected_batch, "timing sample batch differs from metadata")
        observed_ns = bits_float(sample.get("nanoseconds_per_evaluation_binary64_bits"))
        require(
            float_bits(elapsed / batch)
            == sample.get("nanoseconds_per_evaluation_binary64_bits"),
            "timing sample duration quotient mismatch",
        )
        require(
            bits_float(sample.get("checksum_binary64_bits")) != 0.0,
            "timing checksum is vacuous",
        )
        grouped[(n, cycle)].append(sample)
        key = (n, cycle, algorithm)
        require(key not in keyed, "duplicate timing sample identity")
        keyed[key] = (observed_ns, elapsed)

    for n in FULL_N:
        for cycle in range(cycles):
            rows = sorted(
                grouped[(n, cycle)],
                key=lambda row: expect_int(
                    row.get("position"), "timing position is invalid"
                ),
            )
            require(
                len(rows) == len(ALGORITHMS), "timing cycle is incomplete or duplicated"
            )
            require(
                [row["position"] for row in rows] == list(range(len(ALGORITHMS))),
                "timing positions are incomplete",
            )
            expected_rotation = [
                ALGORITHMS[(cycle + position) % len(ALGORITHMS)]
                for position in range(len(ALGORITHMS))
            ]
            require(
                [row["algorithm"] for row in rows] == expected_rotation,
                "timing algorithm rotation mismatch",
            )
        for algorithm in ALGORITHMS:
            elapsed_series = [
                keyed[(n, cycle, algorithm)][1] for cycle in range(cycles)
            ]
            require(
                statistics.median(elapsed_series) >= 0.8 * target,
                "timing batches are shorter than the declared target",
            )

    require(
        [row.get("n") for row in summaries if isinstance(row, dict)] == list(FULL_N),
        "timing summary n coverage mismatch",
    )
    for n, raw_summary in zip(FULL_N, summaries, strict=True):
        summary = expect_object(raw_summary, "timing summary is not an object")
        series = {
            algorithm: [keyed[(n, cycle, algorithm)][0] for cycle in range(cycles)]
            for algorithm in ALGORITHMS
        }
        medians = {
            algorithm: statistics.median(values) for algorithm, values in series.items()
        }
        encoded_medians = expect_object(
            summary.get("median_nanoseconds_per_evaluation_binary64_bits"),
            "timing medians are not an object",
        )
        require(
            encoded_medians
            == {algorithm: float_bits(medians[algorithm]) for algorithm in ALGORITHMS},
            "timing median mismatch",
        )
        fastest = min(("occupation", "rank", "closed"), key=lambda name: medians[name])
        fastest_other = min(("rank", "closed"), key=lambda name: medians[name])
        require(
            summary.get("fastest_symmetry_aware_same_output_algorithm") == fastest,
            "fastest compressed algorithm label mismatch",
        )
        ratios = expect_object(
            summary.get("directional_time_ratios"),
            "directional ratios are not an object",
        )
        seed_base = 20_260_901 + 10_000 * n
        definitions = {
            "dense_over_occupation": ("dense", "occupation", seed_base + 1),
            "dense_over_rank": ("dense", "rank", seed_base + 2),
            "dense_over_closed": ("dense", "closed", seed_base + 3),
            "dense_over_fastest_compressed": ("dense", fastest, seed_base + 4),
            "fastest_other_symmetry_aware_over_occupation": (
                fastest_other,
                "occupation",
                seed_base + 5,
            ),
        }
        for name, (numerator, denominator, seed) in definitions.items():
            validate_ratio_record(
                ratios.get(name),
                series[numerator],
                series[denominator],
                seed=seed,
                resamples=resamples,
                verify_bootstrap=verify_bootstrap,
            )
        gate = expect_object(
            summary.get("runtime_10000_claim_gate"),
            "runtime claim gate is not an object",
        )
        require(
            gate.get("comparison") == "fastest_other_symmetry_aware_over_occupation",
            "runtime gate comparison identity mismatch",
        )
        require(
            gate.get("required_one_sided_lower_95") == 10_000,
            "runtime gate threshold mismatch",
        )
        selected_ratio = expect_object(
            ratios["fastest_other_symmetry_aware_over_occupation"],
            "selected directional ratio is not an object",
        )
        lower_bits = selected_ratio["one_sided_lower_95_binary64_bits"]
        lower = bits_float(lower_bits)
        require(
            gate.get("selected_comparator_algorithm") == fastest_other,
            "runtime gate comparator mismatch",
        )
        require(
            gate.get("observed_one_sided_lower_95_binary64_bits") == lower_bits,
            "runtime gate bound mismatch",
        )
        require(
            gate.get("authorized") is (lower >= 10_000), "runtime gate verdict mismatch"
        )


def validate_payload_semantics(
    payload: Mapping[str, object],
    *,
    verify_digest: bool = True,
    verify_bootstrap: bool = True,
    schema_path: pathlib.Path = DEFAULT_SCHEMA_PATH,
) -> None:
    try:
        schema_bytes = schema_path.read_bytes()
        schema = expect_object(
            json.loads(schema_bytes), "artifact schema root is not an object"
        )
    except (OSError, json.JSONDecodeError) as error:
        raise ArtifactValidationError(
            f"cannot load artifact schema: {error}"
        ) from error
    validate_json_schema(payload, schema)
    schema_artifact = expect_object(
        payload.get("schema_artifact"), "schema_artifact is missing"
    )
    require(
        schema_artifact.get("path")
        == "benchmarks/schema/star-response-benchmark-v1.schema.json",
        "schema artifact path mismatch",
    )
    require(
        schema_artifact.get("sha256") == hashlib.sha256(schema_bytes).hexdigest(),
        "schema artifact digest does not match the applied schema",
    )
    repository_root = schema_path.resolve().parents[2]

    mode = payload.get("mode")
    require(mode in ("smoke", "full"), "unknown benchmark mode")
    expected_n = FULL_N if mode == "full" else SMOKE_N
    fraction_range = FULL_FRACTION_RANGE if mode == "full" else SMOKE_FRACTION_RANGE
    scope = expect_object(payload.get("scope"), "scope is not an object")
    require(
        scope.get("correctness_n") == list(expected_n), "correctness scope mismatch"
    )
    require(
        scope.get("fraction_oracle_n") == list(fraction_range),
        "fraction scope mismatch",
    )
    require(
        scope.get("timing_n") == (list(FULL_N) if mode == "full" else []),
        "timing scope mismatch",
    )
    require(scope.get("algorithms") == list(ALGORITHMS), "algorithm scope mismatch")
    (
        max_residual,
        max_pairwise_absolute,
        max_pairwise_relative,
        max_exact_relative,
        minimum_named,
    ) = validate_correctness(payload, expected_n)
    validate_fraction_oracle(payload, fraction_range)
    validate_negative_controls(payload)

    protocol = expect_object(
        payload.get("timing_protocol"), "timing_protocol is not an object"
    )
    if mode == "full":
        require(protocol.get("enabled") is True, "full artifact has timing disabled")
        provenance = expect_object(
            payload.get("provenance"), "provenance is not an object"
        )
        require(
            provenance.get("git_dirty_at_execution") is False,
            "full artifact must be generated from a clean Git worktree",
        )
        validate_full_timing(payload, verify_bootstrap=verify_bootstrap)
    else:
        require(protocol.get("enabled") is False, "smoke artifact has timing enabled")
        require(protocol.get("cycles") == 0, "smoke artifact has timing cycles")
        require(
            protocol.get("metadata_by_n") == [], "smoke artifact has timing metadata"
        )
        require(
            payload.get("raw_timing_samples") == [], "smoke artifact has timing samples"
        )
        require(
            payload.get("timing_summaries") == [], "smoke artifact has timing summaries"
        )

    expected_gates = {
        "scaled_residual_at_most_1e_minus_12": max_residual <= 1.0e-12,
        "pairwise_absolute_agreement_at_most_1e_minus_12": max_pairwise_absolute
        <= 1.0e-12,
        "pairwise_relative_agreement_at_most_1e_minus_9": max_pairwise_relative
        <= 1.0e-9,
        "cpp_fraction_relative_agreement_at_most_1e_minus_9": max_exact_relative
        <= 1.0e-9,
        "named_channels_at_least_1e_minus_4": minimum_named >= 1.0e-4,
        "fraction_oracles_exact": True,
        "negative_controls_discriminate": True,
        "timing_protocol_integrity": True,
        "wall_time_ratio_is_not_an_acceptance_gate": True,
    }
    require(
        payload.get("acceptance_gates") == expected_gates,
        "acceptance gates do not equal independently derived verdicts",
    )
    require(
        payload.get("all_passed") is all(expected_gates.values()),
        "top-level verdict does not equal acceptance gates",
    )
    validate_provenance(payload, repository_root=repository_root)

    if verify_digest:
        digest = payload.get("canonical_payload_sha256_before_digest_field")
        require(isinstance(digest, str), "canonical payload digest is missing")
        unsigned = dict(payload)
        unsigned.pop("canonical_payload_sha256_before_digest_field", None)
        require(
            digest == hashlib.sha256(canonical_json_bytes(unsigned)).hexdigest(),
            "canonical payload digest mismatch",
        )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=pathlib.Path)
    parser.add_argument(
        "--skip-bootstrap-recomputation",
        action="store_true",
        help="validate all cross-field structure but do not replay stored bootstrap bounds",
    )
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        payload = json.loads(args.artifact.read_text(encoding="utf-8"))
        require(isinstance(payload, dict), "artifact root is not an object")
        validate_payload_semantics(
            payload,
            verify_bootstrap=not args.skip_bootstrap_recomputation,
        )
    except (ArtifactValidationError, OSError, json.JSONDecodeError) as error:
        print(f"star artifact validation failed: {error}", file=sys.stderr)
        return 1
    print(f"Star artifact semantic validation: PASS ({args.artifact})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
