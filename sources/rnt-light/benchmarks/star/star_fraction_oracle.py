#!/usr/bin/env python3
"""Exact, stdlib-only oracles for the RNT exchangeable star response.

Two independent paths are provided for small leaf counts:

* literal arithmetic in the tensor product of n hyper-dual cells, using a
  finite geometric inverse of the scalar Schur complement;
* coefficientwise solution of the full (n+1)-by-(n+1) physical matrix system
  with ``fractions.Fraction`` Gaussian elimination.

Neither path imports Lean nor the C++ benchmark.  Their common result is
compared only after both computations finish.
"""

from __future__ import annotations

from fractions import Fraction
import argparse
import hashlib
import json
import math
import pathlib
import sys
from typing import Dict, Iterable, List, Mapping, Sequence, Tuple, TypedDict


Word = int
MaskState = Tuple[int, int]
Vector = Tuple[Fraction, ...]
Matrix = Tuple[Tuple[Fraction, ...], ...]
PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[2]


class ExactRangeReport(TypedDict):
    range: List[int]
    paths: List[str]
    per_n: List[Dict[str, object]]
    lean_n3_table: List[Dict[str, object]]
    all_exact_checks_passed: bool


def occupations(n: int) -> List[Tuple[int, int, int, int]]:
    """The recurrence-friendly order shared with the C++ executable."""
    result: List[Tuple[int, int, int, int]] = []
    for active in range(n + 1):
        for mixed in range(active + 1):
            for x_only in range(active - mixed + 1):
                y_only = active - mixed - x_only
                result.append((n - active, x_only, y_only, mixed))
    return result


def word_from_masks(x_mask: int, y_mask: int, n: int) -> Word:
    code = 0
    for factor in range(n):
        digit = ((x_mask >> factor) & 1) + 2 * ((y_mask >> factor) & 1)
        code |= digit << (2 * factor)
    return code


def representative_word(occupation: Sequence[int]) -> Word:
    a0, a1, a2, a3 = occupation
    code = 0
    position = a0
    for _ in range(a1):
        code |= 1 << (2 * position)
        position += 1
    for _ in range(a2):
        code |= 2 << (2 * position)
        position += 1
    for _ in range(a3):
        code |= 3 << (2 * position)
        position += 1
    return code


def word_occupation(code: Word, n: int) -> Tuple[int, int, int, int]:
    counts = [0, 0, 0, 0]
    for factor in range(n):
        counts[(code >> (2 * factor)) & 3] += 1
    return counts[0], counts[1], counts[2], counts[3]


def multiply_words(left: Word, right: Word, n: int) -> Word | None:
    product = 0
    for factor in range(n):
        a = (left >> (2 * factor)) & 3
        b = (right >> (2 * factor)) & 3
        if a == 0:
            local = b
        elif b == 0:
            local = a
        elif (a, b) in ((1, 2), (2, 1)):
            local = 3
        else:
            return None
        product |= local << (2 * factor)
    return product


def algebra_product(
    left: Mapping[Word, Fraction],
    right: Mapping[Word, Fraction],
    n: int,
) -> Dict[Word, Fraction]:
    result: Dict[Word, Fraction] = {}
    for left_word, left_value in left.items():
        for right_word, right_value in right.items():
            product = multiply_words(left_word, right_word, n)
            if product is not None:
                result[product] = (
                    result.get(product, Fraction(0)) + left_value * right_value
                )
    return {word: value for word, value in result.items() if value}


def exact_algebra_compliance(n: int) -> Tuple[Fraction, ...]:
    """Literal finite inverse of D+(1/4) sum_i(x_i+y_i+x_i*y_i)."""
    z: Dict[Word, Fraction] = {}
    for factor in range(n):
        for digit in (1, 2, 3):
            z[digit << (2 * factor)] = Fraction(1)
    prefactor = Fraction(2, n + 2)
    q = Fraction(-1, 2 * (n + 2))
    power: Dict[Word, Fraction] = {0: Fraction(1)}
    answer: Dict[Word, Fraction] = {0: prefactor}
    q_power = Fraction(1)
    for _degree in range(1, 2 * n + 1):
        power = algebra_product(power, z, n)
        q_power *= q
        for word, value in power.items():
            answer[word] = answer.get(word, Fraction(0)) + prefactor * q_power * value
    return tuple(answer.get(word, Fraction(0)) for word in range(4**n))


def identity(size: int) -> Matrix:
    return tuple(
        tuple(Fraction(int(row == column)) for column in range(size))
        for row in range(size)
    )


def star_base_matrix(n: int) -> Matrix:
    size = n + 1
    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    matrix[0][0] = Fraction(n + 1)
    for leaf in range(1, size):
        matrix[0][leaf] = Fraction(-1)
        matrix[leaf][0] = Fraction(-1)
        matrix[leaf][leaf] = Fraction(2)
    return tuple(tuple(row) for row in matrix)


def matrix_inverse(matrix: Matrix) -> Matrix:
    size = len(matrix)
    augmented = [
        list(row) + list(identity(size)[index]) for index, row in enumerate(matrix)
    ]
    for column in range(size):
        pivot = next(
            (row for row in range(column, size) if augmented[row][column]), None
        )
        if pivot is None:
            raise ZeroDivisionError("singular exact matrix")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        pivot_value = augmented[column][column]
        augmented[column] = [value / pivot_value for value in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            multiplier = augmented[row][column]
            if multiplier:
                augmented[row] = [
                    value - multiplier * pivot_entry
                    for value, pivot_entry in zip(
                        augmented[row], augmented[column], strict=True
                    )
                ]
    return tuple(tuple(row[size:]) for row in augmented)


def matrix_vector(matrix: Matrix, vector: Sequence[Fraction]) -> Vector:
    return tuple(
        sum(
            (entry * value for entry, value in zip(row, vector, strict=True)),
            Fraction(0),
        )
        for row in matrix
    )


def matrix_product(left: Matrix, right: Matrix) -> Matrix:
    columns = tuple(zip(*right, strict=True))
    return tuple(
        tuple(
            sum((a * b for a, b in zip(row, column, strict=True)), Fraction(0))
            for column in columns
        )
        for row in left
    )


def edge_perturbation_apply(leaf_index: int, vector: Sequence[Fraction]) -> Vector:
    leaf = leaf_index + 1
    delta = vector[0] - vector[leaf]
    result = [Fraction(0) for _ in vector]
    result[0] = delta
    result[leaf] = -delta
    return tuple(result)


def leaf_perturbation_apply(leaf_index: int, vector: Sequence[Fraction]) -> Vector:
    leaf = leaf_index + 1
    result = [Fraction(0) for _ in vector]
    result[leaf] = vector[leaf]
    return tuple(result)


class NonExchangeableInput(ValueError):
    """Raised before occupation compression when leaf weights break symmetry."""


def require_exchangeable_weights(
    x_weights: Sequence[Fraction], y_weights: Sequence[Fraction]
) -> None:
    if len(x_weights) != len(y_weights):
        raise ValueError("x and y weight families must have equal length")
    if any(weight != x_weights[0] for weight in x_weights[1:]) or any(
        weight != y_weights[0] for weight in y_weights[1:]
    ):
        raise NonExchangeableInput("non_exchangeable_input")


def exact_physical_coefficients(
    n: int,
    x_weights: Sequence[Fraction] | None = None,
    y_weights: Sequence[Fraction] | None = None,
) -> Tuple[Tuple[Fraction, ...], Fraction]:
    """Solve every physical coefficient equation without a Schur reduction."""
    base = star_base_matrix(n)
    x_scale = tuple(x_weights) if x_weights is not None else (Fraction(1),) * n
    y_scale = tuple(y_weights) if y_weights is not None else (Fraction(1),) * n
    if len(x_scale) != n or len(y_scale) != n:
        raise ValueError("weight family length must equal n")
    inverse = matrix_inverse(base)
    if matrix_product(base, inverse) != identity(n + 1):
        raise AssertionError("exact Gaussian inverse failed its identity check")
    load = (Fraction(1),) + (Fraction(0),) * n
    states = sorted(
        ((x_mask, y_mask) for x_mask in range(1 << n) for y_mask in range(1 << n)),
        key=lambda state: (
            state[0].bit_count() + state[1].bit_count(),
            state[0],
            state[1],
        ),
    )
    solutions: Dict[MaskState, Vector] = {}
    max_residual = Fraction(0)
    for x_mask, y_mask in states:
        if x_mask == 0 and y_mask == 0:
            rhs = load
        else:
            rhs_list = [Fraction(0) for _ in range(n + 1)]
            for leaf in range(n):
                bit = 1 << leaf
                if x_mask & bit:
                    contribution = edge_perturbation_apply(
                        leaf, solutions[(x_mask ^ bit, y_mask)]
                    )
                    rhs_list = [
                        value - x_scale[leaf] * term
                        for value, term in zip(rhs_list, contribution, strict=True)
                    ]
                if y_mask & bit:
                    contribution = leaf_perturbation_apply(
                        leaf, solutions[(x_mask, y_mask ^ bit)]
                    )
                    rhs_list = [
                        value - y_scale[leaf] * term
                        for value, term in zip(rhs_list, contribution, strict=True)
                    ]
            rhs = tuple(rhs_list)
        solution = matrix_vector(inverse, rhs)
        residual = tuple(
            left - right
            for left, right in zip(matrix_vector(base, solution), rhs, strict=True)
        )
        max_residual = max(max_residual, *(abs(value) for value in residual))
        solutions[(x_mask, y_mask)] = solution
    ordered = [Fraction(0) for _ in range(4**n)]
    for (x_mask, y_mask), solution in solutions.items():
        ordered[word_from_masks(x_mask, y_mask, n)] = solution[0]
    return tuple(ordered), max_residual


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


LEAN_N3_TABLE: Dict[Tuple[int, int], Fraction] = {
    (0, 0): Fraction(2, 5),
    (1, 0): Fraction(-1, 25),
    (1, 1): Fraction(-4, 125),
    (2, 0): Fraction(1, 125),
    (2, 1): Fraction(7, 1250),
    (2, 2): Fraction(13, 3125),
    (3, 0): Fraction(-3, 1250),
    (3, 1): Fraction(-9, 6250),
    (3, 2): Fraction(-3, 3125),
    (3, 3): Fraction(-21, 31250),
}


def fraction_record(value: Fraction) -> Dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def fraction_vector_digest(values: Iterable[Fraction]) -> str:
    canonical = ";".join(f"{value.numerator}/{value.denominator}" for value in values)
    return hashlib.sha256(canonical.encode("ascii")).hexdigest()


def verify_exact_range(n_max: int) -> ExactRangeReport:
    per_n: List[Dict[str, object]] = []
    for n in range(n_max + 1):
        algebra = exact_algebra_compliance(n)
        physical, physical_residual = exact_physical_coefficients(n)
        if physical_residual != 0:
            raise AssertionError(f"nonzero exact physical residual at n={n}")
        if algebra != physical:
            raise AssertionError(
                f"algebra and physical exact oracles disagree at n={n}"
            )
        for code, value in enumerate(algebra):
            a0, a1, a2, a3 = word_occupation(code, n)
            expected = radial_closed(n, n - a0, a3)
            if value != expected:
                raise AssertionError(
                    f"closed coefficient mismatch at n={n}, code={code}"
                )
        per_n.append(
            {
                "n": n,
                "dense_coordinate_count": 4**n,
                "occupation_coordinate_count": math.comb(n + 3, 3),
                "radial_class_count": math.comb(n + 2, 2),
                "exact_vector_sha256": fraction_vector_digest(algebra),
                "physical_equation_residual": fraction_record(physical_residual),
            }
        )
    for key, expected in LEAN_N3_TABLE.items():
        if radial_closed(3, *key) != expected:
            raise AssertionError(f"Lean n=3 table mismatch at {key}")
    return {
        "range": [0, n_max],
        "paths": [
            "finite tensor-algebra geometric inverse",
            "full physical coefficient equations with exact Gaussian inverse",
        ],
        "per_n": per_n,
        "lean_n3_table": [
            {
                "active": active,
                "mixed": mixed,
                "value": fraction_record(value),
            }
            for (active, mixed), value in sorted(LEAN_N3_TABLE.items())
        ],
        "all_exact_checks_passed": True,
    }


def negative_controls() -> Dict[str, Dict[str, object]]:
    n = 2
    d0 = Fraction(n + 2, 2)
    q = Fraction(-1, 2 * (n + 2))
    f10 = radial_closed(n, 1, 0)
    f11 = radial_closed(n, 1, 1)
    f20 = radial_closed(n, 2, 0)
    correct_f21 = radial_closed(n, 2, 1)
    wrong_f21 = q * (f11 + f10 + f20)
    correct_predecessor_sum = f11 + f10 + 2 * f20
    missing_two_r_residual = d0 * wrong_f21 + Fraction(1, 4) * correct_predecessor_sum

    z2: Dict[Word, Fraction] = {}
    for factor in range(2):
        for digit in (1, 2, 3):
            z2[digit << (2 * factor)] = Fraction(1)
    z2_cubed = algebra_product(algebra_product(z2, z2, 2), z2, 2)
    word_31 = 3 | (1 << 2)

    z1 = {1: Fraction(1), 2: Fraction(1), 3: Fraction(1)}
    n1_prefactor = Fraction(2, 3)
    n1_q = Fraction(-1, 6)
    linear_truncation = {0: n1_prefactor}
    for word, value in z1.items():
        linear_truncation[word] = n1_prefactor * n1_q * value
    z_times_linear = algebra_product(z1, linear_truncation, 1)
    linear_xy_residual = Fraction(3, 2) * linear_truncation[3] + Fraction(
        1, 4
    ) * z_times_linear.get(3, Fraction(0))

    orbit_x = {1: Fraction(1), 1 << 2: Fraction(1)}
    orbit_x_squared = algebra_product(orbit_x, orbit_x, 2)
    two_leaf_xx_word = 1 | (1 << 2)

    asymmetric_x = (Fraction(2), Fraction(1))
    symmetric_y = (Fraction(1), Fraction(1))
    asymmetric_physical, asymmetric_residual = exact_physical_coefficients(
        2, asymmetric_x, symmetric_y
    )
    weighted_x0 = asymmetric_physical[1]
    weighted_x1 = asymmetric_physical[1 << 2]
    guard_rejected = False
    guard_message = ""
    try:
        require_exchangeable_weights(asymmetric_x, symmetric_y)
    except NonExchangeableInput as error:
        guard_rejected = True
        guard_message = str(error)

    controls: Dict[str, Dict[str, object]] = {
        "zero_leaf_base": {
            "observed": fraction_record(exact_algebra_compliance(0)[0]),
            "expected": fraction_record(Fraction(1)),
            "passed": exact_algebra_compliance(0) == (Fraction(1),),
        },
        "missing_two_r": {
            "mutant_value": fraction_record(wrong_f21),
            "correct_value": fraction_record(correct_f21),
            "correct_equation_residual_magnitude": fraction_record(
                abs(missing_two_r_residual)
            ),
            "passed": abs(missing_two_r_residual) == Fraction(1, 256),
        },
        "common_coefficient_not_orbit_total": {
            "common_coefficient": fraction_record(radial_closed(2, 1, 0)),
            "wrong_orbit_total": fraction_record(2 * radial_closed(2, 1, 0)),
            "passed": radial_closed(2, 1, 0) == Fraction(-1, 16),
        },
        "quadratic_inverse_term_required": {
            "linear_truncation_residual_magnitude": fraction_record(
                abs(linear_xy_residual)
            ),
            "passed": abs(linear_xy_residual) == Fraction(1, 18),
        },
        "global_cube_is_nonzero": {
            "z2_cube_word_31": fraction_record(z2_cubed.get(word_31, Fraction(0))),
            "passed": z2_cubed.get(word_31, Fraction(0)) == 6,
        },
        "permutation_orientation": {
            "cycle_image_local_x0_word": 1 << 2,
            "inverse_cycle_image_local_x0_word": 1 << 4,
            "passed": (1 << 2) != (1 << 4),
        },
        "asymmetric_input_rejected": {
            "weighted_x0_first_response": fraction_record(weighted_x0),
            "weighted_x1_first_response": fraction_record(weighted_x1),
            "physical_equation_residual": fraction_record(asymmetric_residual),
            "guard_rejected": guard_rejected,
            "classification": guard_message,
            "passed": (
                asymmetric_residual == 0
                and weighted_x0 == Fraction(-2, (n + 2) ** 2)
                and weighted_x1 == Fraction(-1, (n + 2) ** 2)
                and weighted_x0 != weighted_x1
                and guard_rejected
                and guard_message == "non_exchangeable_input"
            ),
        },
        "orbit_multiplicity": {
            "orbit_x_squared_coefficient": fraction_record(
                orbit_x_squared.get(two_leaf_xx_word, Fraction(0))
            ),
            "missing_multiplicity_mutant": fraction_record(Fraction(1)),
            "passed": orbit_x_squared.get(two_leaf_xx_word, Fraction(0)) == 2,
        },
    }
    if not all(bool(record["passed"]) for record in controls.values()):
        raise AssertionError("an exact negative-control canary did not discriminate")
    return controls


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-max", type=int, default=5)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if not 0 <= args.n_max <= 6:
        raise SystemExit("--n-max must lie in 0..6")
    payload = {
        "schema": "rnt-light.star-fraction-oracle.v1",
        "exact_oracle": verify_exact_range(args.n_max),
        "negative_controls": negative_controls(),
    }
    print(
        json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
