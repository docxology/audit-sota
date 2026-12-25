#!/usr/bin/env python3
"""Build, validate, and optionally time the independent C++ star evaluators.

The default ``--smoke`` mode is suitable for CI and contains no timing claim.
The ``--full`` mode executes the predeclared n=4..11 observational protocol,
requires a clean Git worktree, and can write the versioned release artifact.
"""

from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import platform
import random
import shutil
import statistics
import struct
import subprocess
import sys
import tempfile
import time
from typing import (
    Dict,
    Iterable,
    List,
    NoReturn,
    NotRequired,
    Sequence,
    Tuple,
    TypedDict,
)

from .star_fraction_oracle import (
    negative_controls,
    occupations,
    radial_closed,
    verify_exact_range,
)
from .validate_star_artifact import PROVENANCE_REPLAY_POLICY, validate_payload_semantics


ROOT = pathlib.Path(__file__).resolve().parents[2]
CPP_SOURCE = ROOT / "benchmarks" / "star" / "star_benchmark.cpp"
ORACLE_SOURCE = ROOT / "benchmarks" / "star" / "star_fraction_oracle.py"
VALIDATOR_SOURCE = ROOT / "benchmarks" / "star" / "validate_star_artifact.py"
RUNNER_SOURCE = pathlib.Path(__file__).resolve()
SCHEMA_PATH = ROOT / "benchmarks" / "schema" / "star-response-benchmark-v1.schema.json"
ALGORITHMS = ("dense", "occupation", "rank", "closed")
COMPILE_FLAGS = (
    "-std=c++17",
    "-O3",
    "-DNDEBUG",
    "-fno-fast-math",
    "-ffp-contract=off",
    "-fno-lto",
    "-Wall",
    "-Wextra",
    "-pedantic",
    "-Werror",
)
CORRECTNESS_RESIDUAL_LIMIT = 1.0e-12
AGREEMENT_ABSOLUTE_LIMIT = 1.0e-12
AGREEMENT_RELATIVE_LIMIT = 1.0e-9
NAMED_CHANNEL_MINIMUM = 1.0e-4
TIMING_MIN_TARGET_NS = 200_000_000
TIMING_CYCLES = 30
BOOTSTRAP_RESAMPLES = 100_000


class EvaluationBase(TypedDict):
    n: int
    algorithm: str
    coordinate_count: int
    internal_coordinate_count: int
    radial_class_count: int
    memory: Dict[str, object]
    internal_scaled_residual_binary64_bits: str
    reverse_permutation_difference_binary64_bits: str
    cycle_permutation_difference_binary64_bits: str
    dense_orbit_spread_binary64_bits: str
    dense_vector_fnv1a64: str
    permutation_orientation_canary: bool
    operation_counters: Dict[str, int]
    output_binary64_bits: List[str]
    output_sha256: str


class ParsedEvaluation(EvaluationBase):
    occupations: List[List[int]]


class EvaluationRecord(EvaluationBase):
    independent_recurrence_scaled_residual_binary64_bits: str
    exact_fraction_absolute_inf_binary64_bits: str
    exact_fraction_relative_inf_binary64_bits: str


class PairwiseAgreement(TypedDict):
    absolute_inf_binary64_bits: str
    relative_to_exact_inf_binary64_bits: str


class CorrectnessRun(TypedDict):
    n: int
    dense_coordinate_count: int
    occupation_coordinate_count: int
    radial_class_count: int
    occupation_order: List[List[int]]
    occupation_order_sha256: str
    algorithms: Dict[str, EvaluationRecord]
    pairwise_agreement: Dict[str, PairwiseAgreement]
    named_channel_absolute_values_binary64_bits: Dict[str, str]
    minimum_named_channel_absolute_value_binary64_bits: str
    all_correctness_checks_passed: bool


class TimingSample(TypedDict):
    cycle: int
    position: int
    algorithm: str
    batch_count: int
    elapsed_ns: int
    nanoseconds_per_evaluation_binary64_bits: str
    checksum_binary64_bits: str
    n: NotRequired[int]


class TimingRecord(TypedDict):
    n: int
    cycles: int
    target_nanoseconds: int
    warmup_batches_per_algorithm: int
    cpp_compiler_macro: str
    cplusplus: int
    adaptive_batch_counts: Dict[str, int]
    samples: List[TimingSample]
    sink_binary64_bits: str


class RatioRecord(TypedDict):
    estimator: str
    point_estimate_binary64_bits: str
    one_sided_lower_95_binary64_bits: str
    bootstrap_resamples: int
    bootstrap_seed: int


def fail(message: str) -> NoReturn:
    raise RuntimeError(message)


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_json_bytes(value: object) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def float_bits(value: float) -> str:
    if not math.isfinite(value):
        fail("NaN or infinity cannot enter the benchmark artifact")
    return struct.pack(">d", value).hex()


def bits_float(bits: str) -> float:
    if len(bits) != 16:
        fail("binary64 bit string must contain exactly 16 hexadecimal digits")
    return struct.unpack(">d", bytes.fromhex(bits))[0]


def vector_sha256(values: Iterable[float]) -> str:
    return hashlib.sha256(
        b"".join(struct.pack(">d", value) for value in values)
    ).hexdigest()


def run_text(argv: Sequence[str], *, timeout: int = 600) -> str:
    completed = subprocess.run(
        argv,
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )
    if completed.returncode != 0:
        fail(
            f"command failed ({completed.returncode}): {' '.join(argv)}\n"
            f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
        )
    if completed.stderr:
        fail(f"command emitted unexpected stderr: {' '.join(argv)}\n{completed.stderr}")
    return completed.stdout


def compiler_path(requested: str | None) -> str:
    candidate = requested or os.environ.get("CXX") or "c++"
    resolved = shutil.which(candidate)
    if resolved is None:
        fail(f"C++ compiler {candidate!r} was not found")
    return str(pathlib.Path(resolved).resolve())


def compile_cpp(compiler: str, output: pathlib.Path) -> List[str]:
    argv = [compiler, *COMPILE_FLAGS, str(CPP_SOURCE), "-o", str(output)]
    completed = subprocess.run(
        argv,
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=180,
    )
    if completed.returncode != 0:
        fail(
            f"C++ compilation failed\nstdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
        )
    if completed.stdout or completed.stderr:
        fail(
            "warning-clean C++ compilation produced output:\n"
            f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
        )
    return [
        compiler,
        *COMPILE_FLAGS,
        "benchmarks/star/star_benchmark.cpp",
        "-o",
        "<temporary-binary>",
    ]


def parse_evaluation(text: str) -> ParsedEvaluation:
    scalar: Dict[str, str] = {}
    counters: Dict[str, int] = {}
    coordinate_rows: List[Tuple[int, Tuple[int, int, int, int], float]] = []
    for raw_line in text.splitlines():
        fields = raw_line.split("\t")
        if fields[0] == "counter" and len(fields) == 3:
            counters[fields[1]] = int(fields[2])
        elif fields[0] == "coordinate" and len(fields) == 7:
            coordinate_rows.append(
                (
                    int(fields[1]),
                    (int(fields[2]), int(fields[3]), int(fields[4]), int(fields[5])),
                    float.fromhex(fields[6]),
                )
            )
        elif len(fields) == 2:
            scalar[fields[0]] = fields[1]
        else:
            fail(f"malformed C++ evaluation line: {raw_line!r}")
    if scalar.get("protocol") != "rnt-star-cpp-evaluation-v1":
        fail("C++ evaluation protocol mismatch")
    for expected, row in enumerate(coordinate_rows):
        if row[0] != expected:
            fail("C++ evaluation coordinate indices are not contiguous")
    values = [row[2] for row in coordinate_rows]
    if any(not math.isfinite(value) for value in values):
        fail("C++ evaluation returned a non-finite coefficient")
    return {
        "n": int(scalar["n"]),
        "algorithm": scalar["algorithm"],
        "coordinate_count": int(scalar["coordinate_count"]),
        "internal_coordinate_count": int(scalar["internal_coordinate_count"]),
        "radial_class_count": int(scalar["radial_class_count"]),
        "memory": {
            "working_state_bytes": int(scalar["working_state_bytes"]),
            "returned_output_bytes": int(scalar["returned_output_bytes"]),
            "working_state_aliases_output": scalar["working_state_aliases_output"]
            == "true",
            "logical_peak_coefficient_bytes": int(scalar["coefficient_storage_bytes"]),
            "process_peak_rss_bytes": int(scalar["process_peak_rss_bytes"]),
            "rss_measurement_method": scalar["rss_measurement_method"],
            "scope": (
                "logical values count owned binary64 coefficient buffers only; "
                "RSS is observational for the isolated evaluation process"
            ),
        },
        "internal_scaled_residual_binary64_bits": float_bits(
            float.fromhex(scalar["internal_scaled_residual"])
        ),
        "reverse_permutation_difference_binary64_bits": float_bits(
            float.fromhex(scalar["reverse_permutation_difference"])
        ),
        "cycle_permutation_difference_binary64_bits": float_bits(
            float.fromhex(scalar["cycle_permutation_difference"])
        ),
        "dense_orbit_spread_binary64_bits": float_bits(
            float.fromhex(scalar["dense_orbit_spread"])
        ),
        "dense_vector_fnv1a64": scalar["dense_vector_fnv1a64"],
        "permutation_orientation_canary": scalar["permutation_orientation_canary"]
        == "true",
        "operation_counters": dict(sorted(counters.items())),
        "occupations": [list(row[1]) for row in coordinate_rows],
        "output_binary64_bits": [float_bits(value) for value in values],
        "output_sha256": vector_sha256(values),
    }


def recurrence_scaled_residual(
    n: int, coordinate_order: Sequence[Sequence[int]], values: Sequence[float]
) -> float:
    lookup = {
        tuple(a): value for a, value in zip(coordinate_order, values, strict=True)
    }
    d0 = 0.5 * (n + 2)
    worst = 0.0
    for occupation, value in lookup.items():
        a0, a1, a2, a3 = occupation
        predecessor_sum = 0.0
        predecessor_abs = 0.0
        terms = (
            (a1, (a0 + 1, a1 - 1, a2, a3)),
            (a2, (a0 + 1, a1, a2 - 1, a3)),
            (a3, (a0, a1, a2 + 1, a3 - 1)),
            (a3, (a0, a1 + 1, a2, a3 - 1)),
            (a3, (a0 + 1, a1, a2, a3 - 1)),
        )
        for multiplicity, predecessor in terms:
            if multiplicity:
                source = lookup[predecessor]
                weighted = multiplicity * source
                predecessor_sum += weighted
                predecessor_abs += abs(weighted)
        rhs = 1.0 if occupation == (n, 0, 0, 0) else 0.0
        d_term = d0 * value
        z_term = 0.25 * predecessor_sum
        residual = abs(d_term + z_term - rhs)
        denominator = max(1.0, abs(d_term), 0.25 * predecessor_abs, abs(rhs))
        worst = max(worst, residual / denominator)
    return worst


def expected_predecessor_terms(algorithm: str, n: int) -> int | None:
    if algorithm == "dense":
        return 0 if n == 0 else 5 * n * 4 ** (n - 1)
    if algorithm == "occupation":
        return 5 * math.comb(n + 2, 3)
    if algorithm == "rank":
        return 3 * n * (n + 1) // 2
    return None


def correctness_run(binary: pathlib.Path, n: int) -> CorrectnessRun:
    expected_order = [list(value) for value in occupations(n)]
    expected_k = math.comb(n + 3, 3)
    expected_r = math.comb(n + 2, 2)
    exact_reference = [
        float(radial_closed(n, n - occupation[0], occupation[3]))
        for occupation in expected_order
    ]
    parsed: Dict[str, EvaluationRecord] = {}
    values: Dict[str, List[float]] = {}
    for algorithm in ALGORITHMS:
        report = parse_evaluation(
            run_text([str(binary), "evaluate", str(n), algorithm], timeout=240)
        )
        if report["n"] != n or report["algorithm"] != algorithm:
            fail("C++ evaluation identity mismatch")
        if report["occupations"] != expected_order:
            fail(f"{algorithm} emitted the wrong canonical occupation order at n={n}")
        if report["coordinate_count"] != expected_k:
            fail(f"{algorithm} omitted same-output occupation coordinates at n={n}")
        if report["radial_class_count"] != expected_r:
            fail(f"{algorithm} radial-class count mismatch at n={n}")
        expected_internal = 4**n if algorithm == "dense" else expected_k
        if algorithm in ("rank", "closed"):
            expected_internal = expected_r
        if report["internal_coordinate_count"] != expected_internal:
            fail(f"{algorithm} internal-coordinate count mismatch at n={n}")
        expected_terms = expected_predecessor_terms(algorithm, n)
        counters = report["operation_counters"]
        assert isinstance(counters, dict)
        if (
            expected_terms is not None
            and counters.get("predecessor_terms", 0) != expected_terms
        ):
            fail(f"{algorithm} predecessor count mismatch at n={n}")
        if algorithm == "closed" and counters.get("closed_form_terms") != expected_k:
            fail(f"closed-form term count mismatch at n={n}")
        algorithm_values = [bits_float(bits) for bits in report["output_binary64_bits"]]
        recurrence_residual = recurrence_scaled_residual(
            n, expected_order, algorithm_values
        )
        recurrence_residual_bits = float_bits(recurrence_residual)
        if recurrence_residual > CORRECTNESS_RESIDUAL_LIMIT:
            fail(
                f"{algorithm} recurrence residual failed at n={n}: {recurrence_residual}"
            )
        exact_absolute = max(
            (
                abs(observed - exact)
                for observed, exact in zip(
                    algorithm_values, exact_reference, strict=True
                )
            ),
            default=0.0,
        )
        exact_relative = max(
            (
                abs(observed - exact) / abs(exact)
                for observed, exact in zip(
                    algorithm_values, exact_reference, strict=True
                )
                if exact
            ),
            default=0.0,
        )
        exact_absolute_bits = float_bits(exact_absolute)
        exact_relative_bits = float_bits(exact_relative)
        if (
            exact_absolute > AGREEMENT_ABSOLUTE_LIMIT
            or exact_relative > AGREEMENT_RELATIVE_LIMIT
        ):
            fail(f"{algorithm} disagrees with the exact Fraction reference at n={n}")
        if algorithm == "dense":
            if (
                bits_float(str(report["internal_scaled_residual_binary64_bits"]))
                > CORRECTNESS_RESIDUAL_LIMIT
            ):
                fail(f"dense internal residual failed at n={n}")
            for key in (
                "reverse_permutation_difference_binary64_bits",
                "cycle_permutation_difference_binary64_bits",
                "dense_orbit_spread_binary64_bits",
            ):
                if bits_float(str(report[key])) > CORRECTNESS_RESIDUAL_LIMIT:
                    fail(f"dense permutation metamorphism failed at n={n}")
            if report["dense_vector_fnv1a64"] == "0000000000000000":
                fail("dense full-vector diagnostic digest is vacuous")
        if not report["permutation_orientation_canary"]:
            fail(f"permutation orientation canary failed at n={n}")
        values[algorithm] = algorithm_values
        parsed[algorithm] = {
            "n": report["n"],
            "algorithm": report["algorithm"],
            "coordinate_count": report["coordinate_count"],
            "internal_coordinate_count": report["internal_coordinate_count"],
            "radial_class_count": report["radial_class_count"],
            "memory": report["memory"],
            "internal_scaled_residual_binary64_bits": report[
                "internal_scaled_residual_binary64_bits"
            ],
            "reverse_permutation_difference_binary64_bits": report[
                "reverse_permutation_difference_binary64_bits"
            ],
            "cycle_permutation_difference_binary64_bits": report[
                "cycle_permutation_difference_binary64_bits"
            ],
            "dense_orbit_spread_binary64_bits": report[
                "dense_orbit_spread_binary64_bits"
            ],
            "dense_vector_fnv1a64": report["dense_vector_fnv1a64"],
            "permutation_orientation_canary": report["permutation_orientation_canary"],
            "operation_counters": report["operation_counters"],
            "output_binary64_bits": report["output_binary64_bits"],
            "output_sha256": report["output_sha256"],
            "independent_recurrence_scaled_residual_binary64_bits": recurrence_residual_bits,
            "exact_fraction_absolute_inf_binary64_bits": exact_absolute_bits,
            "exact_fraction_relative_inf_binary64_bits": exact_relative_bits,
        }

    pairwise: Dict[str, PairwiseAgreement] = {}
    worst_absolute = 0.0
    worst_relative = 0.0
    for left_index, left in enumerate(ALGORITHMS):
        for right in ALGORITHMS[left_index + 1 :]:
            absolute = max(
                (abs(a - b) for a, b in zip(values[left], values[right], strict=True)),
                default=0.0,
            )
            relative = 0.0
            for index, (a, b) in enumerate(
                zip(values[left], values[right], strict=True)
            ):
                exact = float(
                    radial_closed(
                        n, n - expected_order[index][0], expected_order[index][3]
                    )
                )
                if exact:
                    relative = max(relative, abs(a - b) / abs(exact))
            pairwise[f"{left}_vs_{right}"] = {
                "absolute_inf_binary64_bits": float_bits(absolute),
                "relative_to_exact_inf_binary64_bits": float_bits(relative),
            }
            worst_absolute = max(worst_absolute, absolute)
            worst_relative = max(worst_relative, relative)
    if (
        worst_absolute > AGREEMENT_ABSOLUTE_LIMIT
        or worst_relative > AGREEMENT_RELATIVE_LIMIT
    ):
        fail(f"C++ algorithms disagree at n={n}")

    sentinels: Dict[str, Tuple[int, int, int, int]] = {}
    if n >= 1:
        sentinels = {
            "x_first": (n - 1, 1, 0, 0),
            "y_first": (n - 1, 0, 1, 0),
            "same_leaf_mixed": (n - 1, 0, 0, 1),
        }
    if n >= 2:
        sentinels["different_leaf_xy"] = (n - 2, 1, 1, 0)
    order_index = {tuple(a): index for index, a in enumerate(expected_order)}
    sentinel_values = {
        name: abs(values["dense"][order_index[coordinate]])
        for name, coordinate in sentinels.items()
    }
    min_sentinel = min(sentinel_values.values()) if sentinel_values else 1.0
    if n >= 1 and min_sentinel < NAMED_CHANNEL_MINIMUM:
        fail(f"named response-channel nonvacuity failed at n={n}")

    return {
        "n": n,
        "dense_coordinate_count": 4**n,
        "occupation_coordinate_count": expected_k,
        "radial_class_count": expected_r,
        "occupation_order": expected_order,
        "occupation_order_sha256": hashlib.sha256(
            canonical_json_bytes(expected_order)
        ).hexdigest(),
        "algorithms": parsed,
        "pairwise_agreement": pairwise,
        "named_channel_absolute_values_binary64_bits": {
            name: float_bits(value) for name, value in sorted(sentinel_values.items())
        },
        "minimum_named_channel_absolute_value_binary64_bits": float_bits(min_sentinel),
        "all_correctness_checks_passed": True,
    }


def parse_timing(text: str) -> TimingRecord:
    scalar: Dict[str, str] = {}
    batches: Dict[str, int] = {}
    samples: List[TimingSample] = []
    for raw_line in text.splitlines():
        fields = raw_line.split("\t")
        if fields[0] == "batch" and len(fields) == 3:
            batches[fields[1]] = int(fields[2])
        elif fields[0] == "sample" and len(fields) == 7:
            elapsed = int(fields[5])
            batch = int(fields[4])
            if elapsed <= 0 or batch <= 0:
                fail("timing sample contains a nonpositive duration or batch")
            checksum = float.fromhex(fields[6])
            if not math.isfinite(checksum) or checksum == 0.0:
                fail("timing checksum is non-finite or vacuous")
            samples.append(
                {
                    "cycle": int(fields[1]),
                    "position": int(fields[2]),
                    "algorithm": fields[3],
                    "batch_count": batch,
                    "elapsed_ns": elapsed,
                    "nanoseconds_per_evaluation_binary64_bits": float_bits(
                        elapsed / batch
                    ),
                    "checksum_binary64_bits": float_bits(checksum),
                }
            )
        elif len(fields) == 2:
            scalar[fields[0]] = fields[1]
        else:
            fail(f"malformed C++ timing line: {raw_line!r}")
    if scalar.get("protocol") != "rnt-star-cpp-timing-v1":
        fail("C++ timing protocol mismatch")
    cycles = int(scalar["cycles"])
    if cycles < TIMING_CYCLES or len(samples) != cycles * len(ALGORITHMS):
        fail("timing output does not contain the required interleaved cycles")
    for cycle in range(cycles):
        rows = [sample for sample in samples if sample["cycle"] == cycle]
        if sorted(sample["position"] for sample in rows) != list(
            range(len(ALGORITHMS))
        ):
            fail("timing positions are not a complete interleaving")
        observed = [
            sample["algorithm"]
            for sample in sorted(rows, key=lambda row: row["position"])
        ]
        expected = [
            ALGORITHMS[(cycle + position) % len(ALGORITHMS)]
            for position in range(len(ALGORITHMS))
        ]
        if observed != expected:
            fail("timing interleaving order is not the predeclared rotation")
    if set(batches) != set(ALGORITHMS):
        fail("timing calibration omitted an algorithm")
    target_nanoseconds = int(scalar["target_nanoseconds"])
    for algorithm in ALGORITHMS:
        elapsed_values = [
            int(sample["elapsed_ns"])
            for sample in samples
            if sample["algorithm"] == algorithm
        ]
        if statistics.median(elapsed_values) < 0.8 * target_nanoseconds:
            fail(f"{algorithm} timing batches are too short for the declared target")
    parsed_n = int(scalar["n"])
    for sample in samples:
        sample["n"] = parsed_n
    return {
        "n": parsed_n,
        "cycles": cycles,
        "target_nanoseconds": target_nanoseconds,
        "warmup_batches_per_algorithm": int(scalar["warmup_batches_per_algorithm"]),
        "cpp_compiler_macro": scalar["compiler"],
        "cplusplus": int(scalar["cplusplus"]),
        "adaptive_batch_counts": batches,
        "samples": samples,
        "sink_binary64_bits": float_bits(float.fromhex(scalar["sink"])),
    }


def bootstrap_lower_median_ratio(
    ratios: Sequence[float], *, seed: int, resamples: int
) -> float:
    if len(ratios) < TIMING_CYCLES:
        fail("bootstrap input lacks the predeclared timing cycles")
    rng = random.Random(seed)
    estimates: List[float] = []
    length = len(ratios)
    for _ in range(resamples):
        draw = [ratios[rng.randrange(length)] for _index in range(length)]
        estimates.append(statistics.median(draw))
    estimates.sort()
    return estimates[int(math.floor(0.05 * (resamples - 1)))]


def ratio_record(
    numerator: Sequence[float],
    denominator: Sequence[float],
    *,
    seed: int,
    resamples: int,
) -> RatioRecord:
    ratios = [left / right for left, right in zip(numerator, denominator, strict=True)]
    return {
        "estimator": "median of paired per-cycle ratios",
        "point_estimate_binary64_bits": float_bits(statistics.median(ratios)),
        "one_sided_lower_95_binary64_bits": float_bits(
            bootstrap_lower_median_ratio(ratios, seed=seed, resamples=resamples)
        ),
        "bootstrap_resamples": resamples,
        "bootstrap_seed": seed,
    }


def timing_summary(timing: TimingRecord, *, resamples: int) -> Dict[str, object]:
    n = timing["n"]
    raw_samples = timing["samples"]
    assert isinstance(raw_samples, list)
    per_algorithm: Dict[str, List[float]] = {algorithm: [] for algorithm in ALGORITHMS}
    for sample in raw_samples:
        assert isinstance(sample, dict)
        per_algorithm[str(sample["algorithm"])].append(
            bits_float(str(sample["nanoseconds_per_evaluation_binary64_bits"]))
        )
    if any(len(values) != timing["cycles"] for values in per_algorithm.values()):
        fail("timing summary found an incomplete algorithm series")
    medians = {
        algorithm: statistics.median(values)
        for algorithm, values in per_algorithm.items()
    }
    fastest = min(
        ("occupation", "rank", "closed"), key=lambda algorithm: medians[algorithm]
    )
    fastest_other = min(("rank", "closed"), key=lambda algorithm: medians[algorithm])
    seed_base = 20_260_901 + 10_000 * n
    ratios = {
        "dense_over_occupation": ratio_record(
            per_algorithm["dense"],
            per_algorithm["occupation"],
            seed=seed_base + 1,
            resamples=resamples,
        ),
        "dense_over_rank": ratio_record(
            per_algorithm["dense"],
            per_algorithm["rank"],
            seed=seed_base + 2,
            resamples=resamples,
        ),
        "dense_over_closed": ratio_record(
            per_algorithm["dense"],
            per_algorithm["closed"],
            seed=seed_base + 3,
            resamples=resamples,
        ),
        "dense_over_fastest_compressed": ratio_record(
            per_algorithm["dense"],
            per_algorithm[fastest],
            seed=seed_base + 4,
            resamples=resamples,
        ),
        "fastest_other_symmetry_aware_over_occupation": ratio_record(
            per_algorithm[fastest_other],
            per_algorithm["occupation"],
            seed=seed_base + 5,
            resamples=resamples,
        ),
    }
    runtime_claim_bound = bits_float(
        str(
            ratios["fastest_other_symmetry_aware_over_occupation"][
                "one_sided_lower_95_binary64_bits"
            ]
        )
    )
    return {
        "n": n,
        "median_nanoseconds_per_evaluation_binary64_bits": {
            algorithm: float_bits(value) for algorithm, value in sorted(medians.items())
        },
        "fastest_symmetry_aware_same_output_algorithm": fastest,
        "directional_time_ratios": ratios,
        "runtime_10000_claim_gate": {
            "comparison": "fastest_other_symmetry_aware_over_occupation",
            "selected_comparator_algorithm": fastest_other,
            "required_one_sided_lower_95": 10_000,
            "observed_one_sided_lower_95_binary64_bits": float_bits(
                runtime_claim_bound
            ),
            "authorized": runtime_claim_bound >= 10_000,
        },
    }


def git_text(*args: str) -> str:
    return run_text(["git", *args], timeout=30).strip()


def git_dirty() -> bool:
    completed = subprocess.run(
        ["git", "status", "--porcelain=v1", "--untracked-files=all"],
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return bool(completed.stdout)


def cpu_model() -> str:
    if platform.system() == "Darwin":
        completed = subprocess.run(
            ["sysctl", "-n", "machdep.cpu.brand_string"],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        if completed.returncode == 0 and completed.stdout.strip():
            return completed.stdout.strip()
        hardware = subprocess.run(
            ["system_profiler", "SPHardwareDataType"],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        if hardware.returncode == 0:
            for line in hardware.stdout.splitlines():
                stripped = line.strip()
                for label in ("Chip:", "Processor Name:"):
                    if stripped.startswith(label) and stripped[len(label) :].strip():
                        return stripped[len(label) :].strip()
    cpuinfo = pathlib.Path("/proc/cpuinfo")
    if cpuinfo.exists():
        for line in cpuinfo.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.lower().startswith("model name") and ":" in line:
                return line.split(":", 1)[1].strip()
    return platform.processor() or "unavailable"


def rounding_mode() -> int:
    library = ctypes.CDLL(None)
    function = library.fegetround
    function.restype = ctypes.c_int
    return int(function())


def provenance(
    binary: pathlib.Path,
    compiler: str,
    compile_argv: Sequence[str],
    *,
    dirty: bool,
) -> Dict[str, object]:
    compiler_version = subprocess.run(
        [compiler, "--version"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    ).stdout.strip()
    compiler_target = subprocess.run(
        [compiler, "-dumpmachine"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout.strip()
    clock = time.get_clock_info("perf_counter")
    source_paths = {
        "cpp_evaluators": CPP_SOURCE,
        "python_runner": RUNNER_SOURCE,
        "fraction_oracle": ORACLE_SOURCE,
        "semantic_validator": VALIDATOR_SOURCE,
        "json_schema": SCHEMA_PATH,
        "lean_star_matrix": ROOT / "RNT" / "V2" / "Physics" / "StarMatrix.lean",
        "lean_star_recurrence": ROOT
        / "RNT"
        / "V2"
        / "Physics"
        / "StarOccupationRecurrence.lean",
        "lean_star_radial_bridge": ROOT
        / "RNT"
        / "V2"
        / "Physics"
        / "StarRadialBridge.lean",
        "lake_manifest": ROOT / "lake-manifest.json",
        "lean_toolchain": ROOT / "lean-toolchain",
    }
    return {
        "replay_policy": PROVENANCE_REPLAY_POLICY,
        "git_commit_at_execution": git_text("rev-parse", "HEAD"),
        "git_tree_at_execution": git_text("rev-parse", "HEAD^{tree}"),
        "git_dirty_at_execution": dirty,
        "source_sha256": {
            name: sha256_file(path) for name, path in sorted(source_paths.items())
        },
        "binary_sha256": sha256_file(binary),
        "cpp_compiler_path": compiler,
        "cpp_compiler_version": compiler_version,
        "cpp_target": compiler_target,
        "compile_argv": list(compile_argv),
        "python_executable": pathlib.Path(sys.executable).name,
        "python_version": platform.python_version(),
        "cpu_model": cpu_model(),
        "logical_cpu_count": os.cpu_count(),
        "os_name": platform.system(),
        "os_release": platform.release(),
        "machine_arch": platform.machine(),
        "timer_clock": "C++ std::chrono::steady_clock",
        "host_perf_counter_resolution_ns": math.ceil(clock.resolution * 1_000_000_000),
        "ieee754_binary64": {
            "size_bytes": struct.calcsize("d"),
            "radix": sys.float_info.radix,
            "mantissa_bits": sys.float_info.mant_dig,
            "maximum_binary_exponent": sys.float_info.max_exp,
            "rounding_mode_fegetround": rounding_mode(),
        },
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
    }


def build_payload(
    args: argparse.Namespace,
    binary: pathlib.Path,
    compiler: str,
    compile_argv: Sequence[str],
) -> Dict[str, object]:
    is_full = args.mode == "full"
    dirty = git_dirty()
    if is_full and dirty:
        fail("--full requires a clean Git worktree before artifact generation")
    correctness_ns = list(range(4, 12)) if is_full else list(range(0, 7))
    exact_n_max = 5 if is_full else 3
    correctness = [correctness_run(binary, n) for n in correctness_ns]
    exact_report = verify_exact_range(exact_n_max)
    controls = negative_controls()

    clock_resolution_ns = math.ceil(
        time.get_clock_info("perf_counter").resolution * 1e9
    )
    minimum_target = max(TIMING_MIN_TARGET_NS, 10_000 * clock_resolution_ns)
    raw_timing: List[TimingSample] = []
    summaries: List[Dict[str, object]] = []
    timing_metadata: List[Dict[str, object]] = []
    if is_full:
        target_ns = args.target_microseconds * 1000
        if args.cycles < TIMING_CYCLES:
            fail(f"--full requires at least {TIMING_CYCLES} timing cycles")
        if target_ns < minimum_target:
            fail(f"--full target must be at least {minimum_target} ns")
        if args.bootstrap_resamples < BOOTSTRAP_RESAMPLES:
            fail(f"--full requires at least {BOOTSTRAP_RESAMPLES} bootstrap resamples")
        for n in range(4, 12):
            timing = parse_timing(
                run_text(
                    [
                        str(binary),
                        "timing",
                        str(n),
                        str(args.cycles),
                        str(args.target_microseconds),
                    ],
                    timeout=900,
                )
            )
            if timing["n"] != n or timing["target_nanoseconds"] != target_ns:
                fail("C++ timing scope drift")
            if timing["warmup_batches_per_algorithm"] < 5:
                fail("C++ timing omitted the five warm-up batches")
            timing_metadata.append(
                {key: value for key, value in timing.items() if key not in {"samples"}}
            )
            raw_timing.extend(timing["samples"])
            summaries.append(timing_summary(timing, resamples=args.bootstrap_resamples))

    max_residual = max(
        bits_float(
            str(algorithm["independent_recurrence_scaled_residual_binary64_bits"])
        )
        for run in correctness
        for algorithm in run["algorithms"].values()
    )
    min_nonvacuity = min(
        bits_float(str(run["minimum_named_channel_absolute_value_binary64_bits"]))
        for run in correctness
        if run["n"] >= 1
    )
    timing_integrity = (not is_full) or (
        len(raw_timing) == 8 * args.cycles * len(ALGORITHMS)
        and all(int(sample["elapsed_ns"]) > 0 for sample in raw_timing)
    )
    gates = {
        "scaled_residual_at_most_1e_minus_12": max_residual
        <= CORRECTNESS_RESIDUAL_LIMIT,
        "pairwise_absolute_agreement_at_most_1e_minus_12": all(
            bits_float(str(pair["absolute_inf_binary64_bits"]))
            <= AGREEMENT_ABSOLUTE_LIMIT
            for run in correctness
            for pair in run["pairwise_agreement"].values()
        ),
        "pairwise_relative_agreement_at_most_1e_minus_9": all(
            bits_float(str(pair["relative_to_exact_inf_binary64_bits"]))
            <= AGREEMENT_RELATIVE_LIMIT
            for run in correctness
            for pair in run["pairwise_agreement"].values()
        ),
        "cpp_fraction_relative_agreement_at_most_1e_minus_9": all(
            bits_float(str(algorithm["exact_fraction_relative_inf_binary64_bits"]))
            <= AGREEMENT_RELATIVE_LIMIT
            for run in correctness
            for algorithm in run["algorithms"].values()
        ),
        "named_channels_at_least_1e_minus_4": min_nonvacuity >= NAMED_CHANNEL_MINIMUM,
        "fraction_oracles_exact": bool(exact_report["all_exact_checks_passed"]),
        "negative_controls_discriminate": all(
            bool(record["passed"]) for record in controls.values()
        ),
        "timing_protocol_integrity": timing_integrity,
        "wall_time_ratio_is_not_an_acceptance_gate": True,
    }

    payload: Dict[str, object] = {
        "schema": "rnt-light.star-response-benchmark.v1",
        "schema_artifact": {
            "path": "benchmarks/schema/star-response-benchmark-v1.schema.json",
            "sha256": sha256_file(SCHEMA_PATH),
        },
        "mode": args.mode,
        "semantics": {
            "observable": "e0^T (H0 + sum_i(x_i B_i + y_i C_i))^-1 e0",
            "local_states": ["1", "x", "y", "xy"],
            "occupation_value": "common dense-word coefficient; neither orbit sum nor average",
            "occupation_order": (
                "active m=0..n, mixed r=0..m, x-only a1=0..m-r; tuple=(n-m,a1,m-r-a1,r)"
            ),
            "dense_word_index": "sum_i local_state[i] * 4^i; leaf 0 is least significant",
            "same_output_contract": (
                "every timed path materializes the full ordered choose(n+3,3) occupation array"
            ),
            "operation_counter_scope": (
                "source-level solver arithmetic and full output materialization; index setup, "
                "diagnostics, hashing, serialization, and I/O excluded; not CPU instructions"
            ),
            "coordinate_layers_at_n11": {
                "dense_word_slots": 4_194_304,
                "invariant_occupation_slots": 364,
                "distinct_named_star_radial_values": 78,
            },
            "binary64_encoding": "16 lowercase hexadecimal digits, big-endian IEEE-754 bits",
            "timing_is_observational": True,
            "coordinate_reduction_is_not_a_runtime_theorem": True,
        },
        "scope": {
            "correctness_n": correctness_ns,
            "fraction_oracle_n": [0, exact_n_max],
            "timing_n": list(range(4, 12)) if is_full else [],
            "algorithms": list(ALGORITHMS),
        },
        "correctness_runs": correctness,
        "fraction_oracle": exact_report,
        "negative_controls": controls,
        "timing_protocol": {
            "enabled": is_full,
            "cycles": args.cycles if is_full else 0,
            "warmup_batches_per_algorithm": 5 if is_full else 0,
            "adaptive_batch_target_ns": args.target_microseconds * 1000
            if is_full
            else 0,
            "minimum_target_ns": minimum_target,
            "interleaving": "cyclic rotation; every cycle contains every algorithm exactly once",
            "timed_scope": (
                "buffer allocation and overwrite, solver kernel, full occupation-output "
                "materialization, and full-output checksum; validation and serialization excluded"
            ),
            "bootstrap": (
                "one-sided lower 95 percent bound: fifth percentile of deterministic "
                "bootstrap medians of paired per-cycle directional ratios"
            ),
            "bootstrap_resamples": args.bootstrap_resamples if is_full else 0,
            "wall_time_threshold_in_ci": False,
            "metadata_by_n": timing_metadata,
        },
        "raw_timing_samples": raw_timing,
        "timing_summaries": summaries,
        "acceptance_gates": gates,
        "all_passed": all(gates.values()),
        "provenance": provenance(binary, compiler, compile_argv, dirty=dirty),
    }
    payload["canonical_payload_sha256_before_digest_field"] = hashlib.sha256(
        canonical_json_bytes(payload)
    ).hexdigest()
    validate_payload_semantics(payload, verify_bootstrap=False)
    return payload


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--smoke", dest="mode", action="store_const", const="smoke")
    mode.add_argument("--full", dest="mode", action="store_const", const="full")
    mode.add_argument(
        "--compile-only", dest="mode", action="store_const", const="compile"
    )
    parser.add_argument("--compiler")
    parser.add_argument("--cycles", type=int, default=TIMING_CYCLES)
    parser.add_argument("--target-microseconds", type=int, default=200_000)
    parser.add_argument("--bootstrap-resamples", type=int, default=BOOTSTRAP_RESAMPLES)
    parser.add_argument("--output", type=pathlib.Path)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    compiler = compiler_path(args.compiler)
    with tempfile.TemporaryDirectory(prefix="rnt-star-") as temporary:
        binary = pathlib.Path(temporary) / "star_benchmark"
        compile_argv = compile_cpp(compiler, binary)
        if args.mode == "compile":
            return 0
        payload = build_payload(args, binary, compiler, compile_argv)
    encoded = canonical_json_bytes(payload) + b"\n"
    if args.output is not None:
        destination = args.output
        if not destination.is_absolute():
            destination = ROOT / destination
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(encoded)
    sys.stdout.buffer.write(encoded)
    return 0 if payload["all_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
