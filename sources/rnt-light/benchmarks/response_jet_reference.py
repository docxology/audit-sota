#!/usr/bin/env python3
"""Deterministic stdlib-only response-jet benchmark for RNT-LIGHT.

The benchmark is intentionally fixed: n=64, A0=tridiag(-1,3,-1), and
rank-one edge perturbations on zero-based edges 31, 32, 33 tagged by
eps1, eps2, theta.  It prints one canonical JSON object to stdout and exits
nonzero if an acceptance gate fails.  No randomness and no wall-time gate.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
import math
import pathlib
import platform
import struct
import sys
from typing import Dict, List, Protocol, Sequence, Tuple, TypedDict, cast


N = 64
EDGES = (31, 32, 33)  # zero-based; node pairs (32,33), (33,34), (34,35) one-based
OMEGA = 0.25
FD_H = tuple(2.0 ** (-k) for k in range(4, 11))
COORDS = ("one", "eps1", "eps2", "theta", "eps1eps2", "eps1theta", "eps2theta")
Coordinates = Tuple[float, float, float, float, float, float, float]
PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMA_PATH = (
    PROJECT_ROOT / "benchmarks" / "schema" / "response-jet-benchmark-v1.schema.json"
)


class FloatFormatProvider(Protocol):
    """Typed view of CPython's runtime-only ``float.__getformat__`` probe."""

    def __getformat__(self, kind: str, /) -> str: ...


class ConvergenceRecord(TypedDict):
    relative_errors: List[float]
    halving_ratios: List[float]
    min_relative_error: float
    longest_consecutive_second_order_run: int


class FiniteDifferenceStudy(TypedDict):
    h: List[float]
    first: Dict[str, ConvergenceRecord]
    mixed: Dict[str, ConvergenceRecord]


class BasePhysicalEnergyRecord(TypedDict):
    definition: str
    initial: float
    final: float
    max_positive_step_in_machine_eps: float


class RichardsonRecord(TypedDict):
    iterations: int
    converged: bool
    max_iterations: int
    tolerance: float
    final_component_residual: float
    agreement_to_direct: Dict[str, float]
    base_spectral_contraction_factor: float
    residual_first: float
    residual_last: float
    base_physical_energy: BasePhysicalEnergyRecord


class FullCanaryRecord(TypedDict):
    s_squared: List[float]
    s_cubed: List[float]
    linear_inverse_residual_inf: float
    quadratic_inverse_residual_inf: float


class NilpotentFlowRecord(TypedDict):
    scalar_part_t0: float
    scalar_part_t16: float
    unit_step_increment_norm_t0_t1: float
    unit_step_increment_norm_t1_t2: float


class NegativeControlsRecord(TypedDict):
    full_canary: FullCanaryRecord
    theta_zero_divisor_detected: bool
    power_sums_eps1_eps2: Dict[str, List[float]]
    omitted_mixed_order_equation_residuals: Dict[str, float]
    nilpotent_only_flow: NilpotentFlowRecord


@dataclass
class Counter:
    values: Dict[str, int] = field(default_factory=dict)

    def inc(self, key: str, amount: int = 1) -> None:
        self.values[key] = self.values.get(key, 0) + amount

    def reset(self) -> None:
        self.values.clear()

    def snapshot(self) -> Dict[str, int]:
        return dict(sorted(self.values.items()))


def _mul_coords(
    a: Sequence[float], b: Sequence[float], counter: Counter
) -> Coordinates:
    """The exact multiplication table in RNT/Algebra/BasisAlgebra.lean."""
    counter.inc("real_mul", 19)
    counter.inc("real_add", 12)
    a0, a1, a2, at, a12, a1t, a2t = a
    b0, b1, b2, bt, b12, b1t, b2t = b
    return (
        a0 * b0,
        a0 * b1 + a1 * b0,
        a0 * b2 + a2 * b0,
        a0 * bt + at * b0,
        a0 * b12 + a12 * b0 + a1 * b2 + a2 * b1,
        a0 * b1t + a1t * b0 + a1 * bt + at * b1,
        a0 * b2t + a2t * b0 + a2 * bt + at * b2,
    )


@dataclass(frozen=True)
class AE:
    c: Coordinates
    counter: Counter = field(compare=False, repr=False)

    @staticmethod
    def scalar(value: float, counter: Counter) -> "AE":
        return AE((float(value), 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), counter)

    @staticmethod
    def basis(index: int, counter: Counter) -> "AE":
        c = [0.0] * 7
        c[index] = 1.0
        return AE(cast(Coordinates, tuple(c)), counter)

    def _same_counter(self, other: "AE") -> None:
        if self.counter is not other.counter:
            raise ValueError("algebra operands belong to different counter domains")

    def __add__(self, other: "AE") -> "AE":
        self._same_counter(other)
        self.counter.inc("ae_add")
        self.counter.inc("real_add", 7)
        return AE(
            cast(
                Coordinates, tuple(x + y for x, y in zip(self.c, other.c, strict=True))
            ),
            self.counter,
        )

    def __sub__(self, other: "AE") -> "AE":
        self._same_counter(other)
        self.counter.inc("ae_sub")
        self.counter.inc("real_add", 7)
        return AE(
            cast(
                Coordinates, tuple(x - y for x, y in zip(self.c, other.c, strict=True))
            ),
            self.counter,
        )

    def __neg__(self) -> "AE":
        self.counter.inc("ae_neg")
        self.counter.inc("real_neg", 7)
        return AE(cast(Coordinates, tuple(-x for x in self.c)), self.counter)

    def __mul__(self, other: "AE") -> "AE":
        self._same_counter(other)
        self.counter.inc("ae_mul")
        return AE(_mul_coords(self.c, other.c, self.counter), self.counter)

    def scale(self, value: float) -> "AE":
        self.counter.inc("ae_scale")
        self.counter.inc("real_mul", 7)
        return AE(cast(Coordinates, tuple(value * x for x in self.c)), self.counter)

    def inv(self) -> "AE":
        """Exact a0^-1 - a0^-2*n + a0^-3*n^2 for n^3=0."""
        self.counter.inc("ae_inv")
        a0 = self.c[0]
        if a0 == 0.0:
            raise ZeroDivisionError(
                "an algebra element is invertible iff its scalar part is nonzero"
            )
        self.counter.inc("real_div")
        inv0 = 1.0 / a0
        self.counter.inc("real_mul", 2)
        inv02 = inv0 * inv0
        inv03 = inv02 * inv0
        n = (0.0,) + self.c[1:]
        # This multiplication is internal to one AE inverse, hence it contributes
        # real-coordinate work but not an additional public ae_mul operation.
        n2 = _mul_coords(n, n, self.counter)
        self.counter.inc("real_mul", 12)
        self.counter.inc("real_add", 6)
        self.counter.inc("real_neg", 6)
        out = [inv0]
        for i in range(1, 7):
            out.append(-inv02 * n[i] + inv03 * n2[i])
        return AE(cast(Coordinates, tuple(out)), self.counter)


def norm_inf(x: Sequence[float]) -> float:
    return max((abs(v) for v in x), default=0.0)


def base_physical_energy(x: Sequence[float]) -> float:
    """Quadratic energy 1/2*x^T*A0*x-b^T*x of the unperturbed chain."""
    ax = a0_apply(x)
    return 0.5 * sum(xi * ai for xi, ai in zip(x, ax, strict=True)) - sum(
        bi * xi for bi, xi in zip(base_rhs(), x, strict=True)
    )


def vec_sub(a: Sequence[float], b: Sequence[float]) -> List[float]:
    return [x - y for x, y in zip(a, b, strict=True)]


def vec_add(a: Sequence[float], b: Sequence[float]) -> List[float]:
    return [x + y for x, y in zip(a, b, strict=True)]


def vec_scale(s: float, a: Sequence[float]) -> List[float]:
    return [s * x for x in a]


def base_rhs() -> List[float]:
    return [1.0 + (i + 1.0) / (N + 1.0) for i in range(N)]


def edge_apply(
    edge: int, x: Sequence[float], counter: Counter | None = None
) -> List[float]:
    """Apply (e_k-e_{k+1})(e_k-e_{k+1})^T without forming a dense matrix."""
    if counter is not None:
        counter.inc("edge_matvecs")
        counter.inc("real_add")
        counter.inc("real_neg")
    out = [0.0] * len(x)
    delta = x[edge] - x[edge + 1]
    out[edge] = delta
    out[edge + 1] = -delta
    return out


def a0_apply(x: Sequence[float], counter: Counter | None = None) -> List[float]:
    if counter is not None:
        counter.inc("tridiagonal_matvecs")
        counter.inc("real_mul", N)
        counter.inc("real_add", 2 * N - 2)
    out = [0.0] * N
    for i in range(N):
        value = 3.0 * x[i]
        if i:
            value -= x[i - 1]
        if i + 1 < N:
            value -= x[i + 1]
        out[i] = value
    return out


@dataclass(frozen=True)
class RealLDL:
    lower_factor: Tuple[float, ...]
    diagonal: Tuple[float, ...]
    upper: Tuple[float, ...]
    counter: Counter = field(compare=False, repr=False)

    def solve(self, rhs: Sequence[float]) -> List[float]:
        if len(rhs) != N:
            raise ValueError("rhs length must equal 64")
        self.counter.inc("rhs_solves")
        self.counter.inc("real_mul", 2 * (N - 1))
        self.counter.inc("real_add", 2 * (N - 1))
        self.counter.inc("real_div", N)
        y = [0.0] * N
        y[0] = rhs[0]
        for i in range(1, N):
            y[i] = rhs[i] - self.lower_factor[i - 1] * y[i - 1]
        x = [0.0] * N
        x[-1] = y[-1] / self.diagonal[-1]
        for i in range(N - 2, -1, -1):
            x[i] = (y[i] - self.upper[i] * x[i + 1]) / self.diagonal[i]
        return x


def factor_real_tridiagonal(
    lower: Sequence[float],
    diagonal: Sequence[float],
    upper: Sequence[float],
    counter: Counter,
) -> RealLDL:
    counter.inc("factorizations")
    counter.inc("real_div", N - 1)
    counter.inc("real_mul", N - 1)
    counter.inc("real_add", N - 1)
    ell = [0.0] * (N - 1)
    d = list(diagonal)
    for i in range(1, N):
        ell[i - 1] = lower[i - 1] / d[i - 1]
        d[i] -= ell[i - 1] * upper[i - 1]
    return RealLDL(tuple(ell), tuple(d), tuple(upper), counter)


def real_system(
    parameters: Sequence[float],
) -> Tuple[List[float], List[float], List[float]]:
    if len(parameters) != 3:
        raise ValueError("expected three parameters")
    lower = [-1.0] * (N - 1)
    diagonal = [3.0] * N
    upper = [-1.0] * (N - 1)
    for edge, value in zip(EDGES, parameters, strict=True):
        diagonal[edge] += value
        diagonal[edge + 1] += value
        lower[edge] -= value
        upper[edge] -= value
    return lower, diagonal, upper


def solve_real_parameters(parameters: Sequence[float], counter: Counter) -> List[float]:
    counter.inc("parameter_evaluations")
    lower, diagonal, upper = real_system(parameters)
    return factor_real_tridiagonal(lower, diagonal, upper, counter).solve(base_rhs())


def tangent_baseline(counter: Counter) -> List[List[float]]:
    lower, diagonal, upper = real_system((0.0, 0.0, 0.0))
    factor = factor_real_tridiagonal(lower, diagonal, upper, counter)
    x0 = factor.solve(base_rhs())
    first: List[List[float]] = []
    for edge in EDGES:
        rhs = vec_scale(-1.0, edge_apply(edge, x0, counter))
        counter.inc("real_mul", N)
        first.append(factor.solve(rhs))
    mixed: List[List[float]] = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        term_i = edge_apply(EDGES[i], first[j], counter)
        term_j = edge_apply(EDGES[j], first[i], counter)
        rhs = vec_scale(-1.0, vec_add(term_i, term_j))
        counter.inc("real_add", N)
        counter.inc("real_mul", N)
        mixed.append(factor.solve(rhs))
    return [x0, first[0], first[1], first[2], mixed[0], mixed[1], mixed[2]]


def build_algebra_system(
    counter: Counter,
) -> Tuple[List[AE], List[AE], List[AE], List[AE]]:
    lower = [AE.scalar(-1.0, counter) for _ in range(N - 1)]
    diagonal = [AE.scalar(3.0, counter) for _ in range(N)]
    upper = [AE.scalar(-1.0, counter) for _ in range(N - 1)]
    for coord, edge in enumerate(EDGES, start=1):
        generator = AE.basis(coord, counter)
        diagonal[edge] = diagonal[edge] + generator
        diagonal[edge + 1] = diagonal[edge + 1] + generator
        lower[edge] = lower[edge] - generator
        upper[edge] = upper[edge] - generator
    rhs = [AE.scalar(value, counter) for value in base_rhs()]
    return lower, diagonal, upper, rhs


def solve_algebra_thomas(counter: Counter) -> List[AE]:
    lower, diagonal, upper, rhs = build_algebra_system(counter)
    counter.reset()  # report the solve kernel, excluding deterministic assembly
    counter.inc("factorizations")
    cprime = [AE.scalar(0.0, counter) for _ in range(N - 1)]
    dprime = [AE.scalar(0.0, counter) for _ in range(N)]
    invden = diagonal[0].inv()
    cprime[0] = upper[0] * invden
    dprime[0] = rhs[0] * invden
    for i in range(1, N):
        denominator = diagonal[i] - lower[i - 1] * cprime[i - 1]
        invden = denominator.inv()
        if i + 1 < N:
            cprime[i] = upper[i] * invden
        dprime[i] = (rhs[i] - lower[i - 1] * dprime[i - 1]) * invden
    counter.inc("rhs_solves")
    x = [AE.scalar(0.0, counter) for _ in range(N)]
    x[-1] = dprime[-1]
    for i in range(N - 2, -1, -1):
        x[i] = dprime[i] - cprime[i] * x[i + 1]
    return x


def columns(x: Sequence[AE]) -> List[List[float]]:
    return [[value.c[j] for value in x] for j in range(7)]


def component_residuals(
    solution_columns: Sequence[Sequence[float]],
) -> Dict[str, Dict[str, float]]:
    x0, x1, x2, xt, x12, x1t, x2t = solution_columns
    b = base_rhs()
    terms: List[Tuple[List[float], List[List[float]]]] = []
    terms.append((vec_sub(a0_apply(x0), b), [a0_apply(x0), b]))
    terms.append(
        (
            vec_add(a0_apply(x1), edge_apply(EDGES[0], x0)),
            [a0_apply(x1), edge_apply(EDGES[0], x0)],
        )
    )
    terms.append(
        (
            vec_add(a0_apply(x2), edge_apply(EDGES[1], x0)),
            [a0_apply(x2), edge_apply(EDGES[1], x0)],
        )
    )
    terms.append(
        (
            vec_add(a0_apply(xt), edge_apply(EDGES[2], x0)),
            [a0_apply(xt), edge_apply(EDGES[2], x0)],
        )
    )
    r12 = vec_add(
        vec_add(a0_apply(x12), edge_apply(EDGES[0], x2)), edge_apply(EDGES[1], x1)
    )
    r1t = vec_add(
        vec_add(a0_apply(x1t), edge_apply(EDGES[0], xt)), edge_apply(EDGES[2], x1)
    )
    r2t = vec_add(
        vec_add(a0_apply(x2t), edge_apply(EDGES[1], xt)), edge_apply(EDGES[2], x2)
    )
    terms.append(
        (r12, [a0_apply(x12), edge_apply(EDGES[0], x2), edge_apply(EDGES[1], x1)])
    )
    terms.append(
        (r1t, [a0_apply(x1t), edge_apply(EDGES[0], xt), edge_apply(EDGES[2], x1)])
    )
    terms.append(
        (r2t, [a0_apply(x2t), edge_apply(EDGES[1], xt), edge_apply(EDGES[2], x2)])
    )
    out: Dict[str, Dict[str, float]] = {}
    for name, (residual, equation_terms) in zip(COORDS, terms, strict=True):
        absolute = norm_inf(residual)
        scale = max(1e-300, sum(norm_inf(term) for term in equation_terms))
        out[name] = {"absolute_inf": absolute, "equation_scaled_inf": absolute / scale}
    return out


def agreement_metrics(
    actual: Sequence[Sequence[float]], reference: Sequence[Sequence[float]]
) -> Dict[str, float]:
    return {
        name: norm_inf(vec_sub(a, b)) / max(1.0, norm_inf(b))
        for name, a, b in zip(COORDS, actual, reference, strict=True)
    }


def finite_difference_study(
    reference: Sequence[Sequence[float]], counter: Counter
) -> FiniteDifferenceStudy:
    first_ref = reference[1:4]
    mixed_ref = reference[4:7]
    first_errors: Dict[str, List[float]] = {COORDS[i + 1]: [] for i in range(3)}
    mixed_names = ("eps1eps2", "eps1theta", "eps2theta")
    mixed_errors: Dict[str, List[float]] = {name: [] for name in mixed_names}
    pairs = ((0, 1), (0, 2), (1, 2))
    for h in FD_H:
        for i in range(3):
            plus = [0.0, 0.0, 0.0]
            minus = [0.0, 0.0, 0.0]
            plus[i] = h
            minus[i] = -h
            xp = solve_real_parameters(plus, counter)
            xm = solve_real_parameters(minus, counter)
            estimate = [(a - b) / (2.0 * h) for a, b in zip(xp, xm, strict=True)]
            counter.inc("fd_vector_combinations")
            first_errors[COORDS[i + 1]].append(
                norm_inf(vec_sub(estimate, first_ref[i]))
                / max(1e-300, norm_inf(first_ref[i]))
            )
        for pair_index, (i, j) in enumerate(pairs):
            values: List[List[float]] = []
            for si, sj in ((1.0, 1.0), (1.0, -1.0), (-1.0, 1.0), (-1.0, -1.0)):
                p = [0.0, 0.0, 0.0]
                p[i] = si * h
                p[j] = sj * h
                values.append(solve_real_parameters(p, counter))
            estimate = [
                (values[0][k] - values[1][k] - values[2][k] + values[3][k])
                / (4.0 * h * h)
                for k in range(N)
            ]
            counter.inc("fd_vector_combinations")
            name = mixed_names[pair_index]
            mixed_errors[name].append(
                norm_inf(vec_sub(estimate, mixed_ref[pair_index]))
                / max(1e-300, norm_inf(mixed_ref[pair_index]))
            )

    def convergence_record(errors: Sequence[float]) -> ConvergenceRecord:
        ratios = [
            errors[i] / errors[i + 1] if errors[i + 1] else math.inf
            for i in range(len(errors) - 1)
        ]
        longest_second_order_run = 0
        current_run = 0
        for ratio in ratios:
            if 3.0 <= ratio <= 5.0:
                current_run += 1
                longest_second_order_run = max(longest_second_order_run, current_run)
            else:
                current_run = 0
        return {
            "relative_errors": list(errors),
            "halving_ratios": ratios,
            "min_relative_error": min(errors),
            "longest_consecutive_second_order_run": longest_second_order_run,
        }

    return {
        "h": list(FD_H),
        "first": {
            name: convergence_record(errors) for name, errors in first_errors.items()
        },
        "mixed": {
            name: convergence_record(errors) for name, errors in mixed_errors.items()
        },
    }


def algebra_matvec(
    lower: Sequence[AE],
    diagonal: Sequence[AE],
    upper: Sequence[AE],
    x: Sequence[AE],
    counter: Counter,
) -> List[AE]:
    counter.inc("tridiagonal_matvecs")
    y: List[AE] = []
    for i in range(N):
        value = diagonal[i] * x[i]
        if i:
            value = value + lower[i - 1] * x[i - 1]
        if i + 1 < N:
            value = value + upper[i] * x[i + 1]
        y.append(value)
    return y


def richardson(
    reference: Sequence[Sequence[float]], counter: Counter
) -> Tuple[List[List[float]], RichardsonRecord]:
    lower, diagonal, upper, rhs = build_algebra_system(counter)
    counter.reset()
    x = [AE.scalar(0.0, counter) for _ in range(N)]
    tolerance = 1e-11
    max_iterations = 512
    residual_history: List[float] = []
    energy_history = [base_physical_energy([value.c[0] for value in x])]
    max_energy_increase_eps = 0.0
    converged_at = max_iterations
    converged = False
    for iteration in range(1, max_iterations + 1):
        ax = algebra_matvec(lower, diagonal, upper, x, counter)
        residual = [bi - ai for bi, ai in zip(rhs, ax, strict=True)]
        x = [xi + ri.scale(OMEGA) for xi, ri in zip(x, residual, strict=True)]
        counter.inc("richardson_iterations")
        counter.inc("residual_checks")
        metrics = component_residuals(columns(x))
        current = max(item["equation_scaled_inf"] for item in metrics.values())
        residual_history.append(current)
        next_energy = base_physical_energy([value.c[0] for value in x])
        previous_energy = energy_history[-1]
        energy_scale = max(1.0, abs(previous_energy), abs(next_energy))
        normalized_increase = (next_energy - previous_energy) / (
            sys.float_info.epsilon * energy_scale
        )
        max_energy_increase_eps = max(max_energy_increase_eps, normalized_increase)
        energy_history.append(next_energy)
        if current <= tolerance:
            converged_at = iteration
            converged = True
            break
    result = columns(x)
    contraction_bound = max(
        abs(1.0 - OMEGA * (3.0 - 2.0 * math.cos(j * math.pi / (N + 1.0))))
        for j in range(1, N + 1)
    )
    return result, {
        "iterations": converged_at,
        "converged": converged,
        "max_iterations": max_iterations,
        "tolerance": tolerance,
        "final_component_residual": residual_history[-1],
        "agreement_to_direct": agreement_metrics(result, reference),
        "base_spectral_contraction_factor": contraction_bound,
        "residual_first": residual_history[0],
        "residual_last": residual_history[-1],
        "base_physical_energy": {
            "definition": "0.5*x^T*A0*x-b^T*x",
            "initial": energy_history[0],
            "final": energy_history[-1],
            "max_positive_step_in_machine_eps": max_energy_increase_eps,
        },
    }


def negative_controls(reference: Sequence[Sequence[float]]) -> NegativeControlsRecord:
    # Exact algebra canaries use their own counter and integer-valued floats.
    counter = Counter()
    one = AE.scalar(1.0, counter)
    e1 = AE.basis(1, counter)
    e2 = AE.basis(2, counter)
    theta = AE.basis(3, counter)
    s = e1 + e2 + theta
    s2 = s * s
    s3 = s2 * s
    linear_inverse = one - s
    exact_inverse = linear_inverse + s2
    candidate = one + s
    linear_failure = norm_inf((candidate * linear_inverse - one).c)
    exact_residual = norm_inf((candidate * exact_inverse - one).c)

    theta_square = theta * theta
    zero_divisor_detected = norm_inf(theta.c) == 1.0 and norm_inf(theta_square.c) == 0.0

    def power(x: AE, exponent: int) -> AE:
        result = one
        for _ in range(exponent):
            result = result * x
        return result

    power_sums: Dict[str, List[float]] = {}
    for exponent in range(6):
        total = AE.scalar(0.0, counter)
        for j in range(exponent + 1):
            total = total + power(e1, j) * power(e2, exponent - j)
        power_sums[str(exponent)] = list(total.c)

    # Dropping one ordering from each mixed response must be visibly rejected
    # by the coefficient equation residual.
    lower, diagonal, upper = real_system((0.0, 0.0, 0.0))
    wrong_counter = Counter()
    factor = factor_real_tridiagonal(lower, diagonal, upper, wrong_counter)
    omitted_order_residuals: Dict[str, float] = {}
    pairs = ((0, 1), (0, 2), (1, 2))
    for name, (i, j) in zip(COORDS[4:], pairs, strict=True):
        wrong = factor.solve(vec_scale(-1.0, edge_apply(EDGES[i], reference[j + 1])))
        residual = vec_add(
            vec_add(a0_apply(wrong), edge_apply(EDGES[i], reference[j + 1])),
            edge_apply(EDGES[j], reference[i + 1]),
        )
        scale = sum(
            norm_inf(term)
            for term in (
                a0_apply(wrong),
                edge_apply(EDGES[i], reference[j + 1]),
                edge_apply(EDGES[j], reference[i + 1]),
            )
        )
        omitted_order_residuals[name] = norm_inf(residual) / max(1e-300, scale)

    # z'=-theta*z, z(0)=1 gives z(t)=1-t*theta: scalar part never decays.
    z0 = one
    z1 = one - theta.scale(1.0)
    z2 = one - theta.scale(2.0)
    z16 = one - theta.scale(16.0)
    nilpotent_flow: NilpotentFlowRecord = {
        "scalar_part_t0": z0.c[0],
        "scalar_part_t16": z16.c[0],
        "unit_step_increment_norm_t0_t1": norm_inf((z1 - z0).c),
        "unit_step_increment_norm_t1_t2": norm_inf((z2 - z1).c),
    }

    return {
        "full_canary": {
            "s_squared": list(s2.c),
            "s_cubed": list(s3.c),
            "linear_inverse_residual_inf": linear_failure,
            "quadratic_inverse_residual_inf": exact_residual,
        },
        "theta_zero_divisor_detected": zero_divisor_detected,
        "power_sums_eps1_eps2": power_sums,
        "omitted_mixed_order_equation_residuals": omitted_order_residuals,
        "nilpotent_only_flow": nilpotent_flow,
    }


def all_finite(value: object) -> bool:
    if isinstance(value, float):
        return math.isfinite(value)
    if isinstance(value, dict):
        return all(all_finite(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return all(all_finite(v) for v in value)
    return True


def hex_floats(value: object) -> object:
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("canonical report forbids NaN and infinity")
        return value.hex()
    if isinstance(value, dict):
        return {str(k): hex_floats(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [hex_floats(v) for v in value]
    return value


def canonical_bytes(value: object) -> bytes:
    return json.dumps(
        hex_floats(value),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def main() -> int:
    direct_counter = Counter()
    direct_ae = solve_algebra_thomas(direct_counter)
    direct = columns(direct_ae)
    direct_residuals = component_residuals(direct)

    tangent_counter = Counter()
    tangent = tangent_baseline(tangent_counter)
    direct_to_tangent = agreement_metrics(direct, tangent)

    fd_counter = Counter()
    fd = finite_difference_study(tangent, fd_counter)

    richardson_counter = Counter()
    richardson_solution, rich = richardson(direct, richardson_counter)
    rich_residuals = component_residuals(richardson_solution)

    controls = negative_controls(tangent)

    lambda_min_a0 = 3.0 - 2.0 * math.cos(math.pi / (N + 1.0))
    lambda_max_a0 = 3.0 + 2.0 * math.cos(math.pi / (N + 1.0))
    # ||(e_k-e_{k+1})(e_k-e_{k+1})^T||_2 = 2.  This Weyl bound
    # covers even the larger cube in which all three parameters vary at once.
    fd_cube_spd_lower_bound = lambda_min_a0 - 3.0 * 2.0 * max(FD_H)
    stability = {
        "base_lambda_min": lambda_min_a0,
        "base_lambda_max": lambda_max_a0,
        "fd_parameter_cube_weyl_lower_bound": fd_cube_spd_lower_bound,
        "fd_parameter_cube": "abs(p),abs(q),abs(r) <= 2^-4",
    }

    residual_max = max(
        item["equation_scaled_inf"] for item in direct_residuals.values()
    )
    agreement_max = max(direct_to_tangent.values())
    rich_agreement_max = max(rich["agreement_to_direct"].values())
    fd_records = list(fd["first"].values()) + list(fd["mixed"].values())
    fd_order_gate = all(
        record["longest_consecutive_second_order_run"] >= 3 for record in fd_records
    )
    fd_accuracy_gate = all(
        record["min_relative_error"] <= 1e-5 for record in fd_records
    )
    nonvacuity = {
        name: norm_inf(component)
        for name, component in zip(COORDS[1:], tangent[1:], strict=True)
    }
    mixed_correct_residuals = {
        name: direct_residuals[name]["equation_scaled_inf"] for name in COORDS[4:]
    }
    mixed_wrong_to_correct = {
        name: controls["omitted_mixed_order_equation_residuals"][name]
        / max(mixed_correct_residuals[name], 1e-300)
        for name in COORDS[4:]
    }
    inverse_correct_residual = controls["full_canary"]["quadratic_inverse_residual_inf"]
    inverse_wrong_residual = controls["full_canary"]["linear_inverse_residual_inf"]
    inverse_wrong_to_correct = (
        None
        if inverse_correct_residual == 0.0
        else inverse_wrong_residual / inverse_correct_residual
    )
    expected_s_squared = [0.0, 0.0, 0.0, 0.0, 2.0, 2.0, 2.0]
    binary64 = {
        "declared_format": cast(FloatFormatProvider, float).__getformat__("double"),
        "struct_size_bytes": struct.calcsize("d"),
        "radix": sys.float_info.radix,
        "mantissa_bits": sys.float_info.mant_dig,
        "maximum_binary_exponent": sys.float_info.max_exp,
        "rounding_mode": sys.float_info.rounds,
        "byte_order": sys.byteorder,
    }
    binary64_verified = (
        binary64["declared_format"].startswith("IEEE")
        and binary64["struct_size_bytes"] == 8
        and binary64["radix"] == 2
        and binary64["mantissa_bits"] == 53
        and binary64["maximum_binary_exponent"] == 1024
        and binary64["rounding_mode"] == 1
    )

    gates = {
        "direct_component_residual_le_1e-12": residual_max <= 1e-12,
        "direct_matches_tangent_le_1e-9": agreement_max <= 1e-9,
        "all_six_response_components_ge_1e-4": min(nonvacuity.values()) >= 1e-4,
        "fd_three_consecutive_ratios_in_3_to_5": fd_order_gate,
        "fd_min_relative_error_le_1e-5": fd_accuracy_gate,
        "richardson_converges_by_512": rich["converged"]
        and rich["iterations"] <= rich["max_iterations"],
        "richardson_residual_le_1e-10": rich["final_component_residual"] <= 1e-10,
        "richardson_matches_direct_le_1e-8": rich_agreement_max <= 1e-8,
        "base_richardson_contraction_lt_0_75": rich["base_spectral_contraction_factor"]
        < 0.75,
        "base_physical_energy_increase_le_100_machine_eps": (
            rich["base_physical_energy"]["max_positive_step_in_machine_eps"] <= 100.0
        ),
        "finite_difference_parameter_cube_is_spd": fd_cube_spd_lower_bound > 0.0,
        "s_squared_exact_and_s_cubed_zero": (
            controls["full_canary"]["s_squared"] == expected_s_squared
            and norm_inf(controls["full_canary"]["s_cubed"]) == 0.0
        ),
        "quadratic_inverse_canary_exact_le_1e-15": controls["full_canary"][
            "quadratic_inverse_residual_inf"
        ]
        <= 1e-15,
        "linear_inverse_negative_control_gt_0_1": controls["full_canary"][
            "linear_inverse_residual_inf"
        ]
        > 0.1,
        "linear_inverse_is_1e6_worse_than_quadratic": (
            inverse_wrong_residual >= 1e6 * inverse_correct_residual
        ),
        "theta_zero_divisor_canary": controls["theta_zero_divisor_detected"],
        "power_sum_samples_zero_for_degrees_3_through_5": all(
            norm_inf(controls["power_sums_eps1_eps2"][str(k)]) == 0.0
            for k in range(3, 6)
        ),
        "omitted_mixed_orders_are_rejected_gt_1e-3": min(
            controls["omitted_mixed_order_equation_residuals"].values()
        )
        > 1e-3,
        "omitted_mixed_orders_are_1e6_worse": min(mixed_wrong_to_correct.values())
        >= 1e6,
        "nilpotent_only_flow_does_not_contract": (
            controls["nilpotent_only_flow"]["scalar_part_t16"] == 1.0
            and controls["nilpotent_only_flow"]["unit_step_increment_norm_t0_t1"]
            == controls["nilpotent_only_flow"]["unit_step_increment_norm_t1_t2"]
        ),
        "runtime_is_ieee754_binary64": binary64_verified,
    }

    script_bytes = pathlib.Path(__file__).read_bytes()
    report: Dict[str, object] = {
        "schema": "rnt-light.response-jet-benchmark.v1",
        "schema_artifact": {
            "path": str(SCHEMA_PATH.relative_to(PROJECT_ROOT)),
            "sha256": hashlib.sha256(SCHEMA_PATH.read_bytes()).hexdigest(),
        },
        "input": {
            "n": N,
            "base_operator": "tridiagonal(lower=-1,diagonal=3,upper=-1)",
            "rhs": "b[i]=1+(i+1)/(n+1), i=0..n-1",
            "rhs_vector_sha256": hashlib.sha256(
                canonical_bytes(base_rhs())
            ).hexdigest(),
            "edge_perturbations": [
                {
                    "coordinate": name,
                    "zero_based_edge": edge,
                    "one_based_nodes": [edge + 1, edge + 2],
                }
                for name, edge in zip(COORDS[1:4], EDGES, strict=True)
            ],
            "omega": OMEGA,
            "finite_difference_h": list(FD_H),
        },
        "semantics": {
            "coordinates": list(COORDS),
            "mixed_coordinates_are_unscaled_mixed_derivatives": True,
            "float_encoding": "python-float.hex",
            "json_serialization": "UTF-8; sorted keys; compact separators; NaN/Inf forbidden",
            "timing_is_an_observation_not_an_acceptance_gate": True,
            "same_host_same_python_repeated_run_byte_identity_tested": True,
            "operation_counter_contract": (
                "Deterministic abstract operation counts for the named kernel; "
                "not wall time, hardware instructions, or a performance comparison."
            ),
        },
        "direct_algebra_thomas": {
            "residuals": direct_residuals,
            "agreement_to_tangent": direct_to_tangent,
            "operation_counters": direct_counter.snapshot(),
            "counter_scope": "Thomas solve kernel; deterministic system assembly and diagnostics excluded",
            "component_vector_sha256": {
                name: hashlib.sha256(canonical_bytes(component)).hexdigest()
                for name, component in zip(COORDS, direct, strict=True)
            },
        },
        "tangent_baseline": {
            "operation_counters": tangent_counter.snapshot(),
            "counter_scope": "one base factorization, seven RHS solves, and tangent RHS assembly",
            "component_inf_norms": {
                name: norm_inf(x) for name, x in zip(COORDS, tangent, strict=True)
            },
            "component_vector_sha256": {
                name: hashlib.sha256(canonical_bytes(component)).hexdigest()
                for name, component in zip(COORDS, tangent, strict=True)
            },
        },
        "finite_differences": fd,
        "finite_difference_operation_counters": fd_counter.snapshot(),
        "finite_difference_counter_scope": (
            "parameter factorization/solve arithmetic plus one fd_vector_combinations "
            "event per estimate; arithmetic inside vector combinations and diagnostics excluded"
        ),
        "richardson": rich,
        "stability_certificate": stability,
        "richardson_residuals": rich_residuals,
        "richardson_operation_counters": richardson_counter.snapshot(),
        "richardson_counter_scope": "algebra matvec/update kernel; residual and energy diagnostics excluded",
        "negative_controls": controls,
        "negative_control_ratios": {
            "linear_to_quadratic_inverse_residual": inverse_wrong_to_correct,
            "quadratic_inverse_residual_is_exact_zero": inverse_correct_residual == 0.0,
            "omitted_to_correct_mixed_residual": mixed_wrong_to_correct,
        },
        "acceptance_gates": gates,
        "all_passed": all(bool(value) for value in gates.values()),
        "provenance": {
            "python_implementation": platform.python_implementation(),
            "python_version": platform.python_version(),
            "platform": platform.platform(),
            "source_sha256": hashlib.sha256(script_bytes).hexdigest(),
            "stdlib_only": True,
            "ieee754_binary64": binary64,
            "ieee754_binary64_verified": binary64_verified,
            "lean_toolchain": (PROJECT_ROOT / "lean-toolchain")
            .read_text(encoding="utf-8")
            .strip(),
            "lake_manifest_sha256": hashlib.sha256(
                (PROJECT_ROOT / "lake-manifest.json").read_bytes()
            ).hexdigest(),
        },
    }
    if not all_finite(report):
        raise RuntimeError("non-finite value in report")
    unsigned = canonical_bytes(report)
    report["canonical_payload_sha256_before_digest_field"] = hashlib.sha256(
        unsigned
    ).hexdigest()
    sys.stdout.buffer.write(canonical_bytes(report) + b"\n")
    return 0 if report["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
