#!/usr/bin/env python3
"""Run the complete RNT-LIGHT release gate without mutating the source tree."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass
from typing import NoReturn, Sequence


ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPECTED_LEAN = "leanprover/lean4:v4.21.0-rc3"
EXPECTED_MATHLIB = "48cebe313b2cc4203ff3f01ccaa171dc6197a528"


@dataclass(frozen=True)
class Gate:
    name: str
    display: str
    argv: tuple[str, ...]


def python_gate(name: str, display: str, *args: str) -> Gate:
    return Gate(name, display, (sys.executable, *args))


GATES = (
    Gate("test-driver build", "lake check-test", ("lake", "check-test")),
    Gate("lint-driver build", "lake check-lint", ("lake", "check-lint")),
    Gate("default roots", "lake build", ("lake", "build")),
    Gate(
        "public-root executable", "lake build check_all", ("lake", "build", "check_all")
    ),
    Gate("Lean regression suite", "lake test", ("lake", "test")),
    Gate("Lean linters", "lake lint", ("lake", "lint")),
    python_gate(
        "repository static analysis",
        ".venv/bin/python scripts/check_static_analysis.py",
        "scripts/check_static_analysis.py",
    ),
    python_gate(
        "reference validation",
        ".venv/bin/python -m unittest discover -s tests/reference",
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests/reference",
    ),
    python_gate(
        "Lean surface audit",
        ".venv/bin/python scripts/check_lean_surface.py",
        "scripts/check_lean_surface.py",
    ),
    python_gate(
        "provenance audit",
        ".venv/bin/python scripts/check_provenance.py",
        "scripts/check_provenance.py",
    ),
    python_gate(
        "generated statistics",
        ".venv/bin/python scripts/generate_stats.py --check",
        "scripts/generate_stats.py",
        "--check",
    ),
    python_gate(
        "public documentation",
        ".venv/bin/python scripts/check_docs.py",
        "scripts/check_docs.py",
    ),
)


def fail(message: str) -> NoReturn:
    raise SystemExit(f"release preflight failed: {message}")


def mathlib_revision() -> str:
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    for package in manifest.get("packages", []):
        if package.get("name") == "mathlib":
            revision = package.get("rev")
            if isinstance(revision, str):
                return revision
    fail("lake-manifest.json has no pinned mathlib revision")
    raise AssertionError("unreachable")


def preflight() -> None:
    if sys.version_info < (3, 10):
        fail("Python 3.10 or newer is required")
    if shutil.which("lake") is None:
        fail("lake is not available on PATH")
    actual_lean = (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip()
    if actual_lean != EXPECTED_LEAN:
        fail(f"Lean toolchain is {actual_lean!r}, expected {EXPECTED_LEAN!r}")
    actual_mathlib = mathlib_revision()
    if actual_mathlib != EXPECTED_MATHLIB:
        fail(f"Mathlib revision is {actual_mathlib}, expected {EXPECTED_MATHLIB}")
    verify_dependency_checkouts(required=False)


def git_manifest_dependencies() -> tuple[tuple[str, str], ...]:
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    packages = manifest.get("packages")
    if not isinstance(packages, list):
        fail("lake-manifest.json has no package array")
    dependencies: list[tuple[str, str]] = []
    for package in packages:
        if not isinstance(package, dict) or package.get("type") != "git":
            continue
        name_value: object = package.get("name")
        revision_value: object = package.get("rev")
        if not isinstance(name_value, str):
            fail("lake-manifest.json contains a Git dependency without a string name")
        if not isinstance(revision_value, str):
            fail(f"lake-manifest.json contains no string revision for {name_value}")
        dependencies.append((name_value, revision_value))
    if not dependencies:
        fail("lake-manifest.json contains no Git dependencies")
    return tuple(dependencies)


def verify_dependency_checkouts(required: bool) -> None:
    for name, expected_revision in git_manifest_dependencies():
        checkout = ROOT / ".lake" / "packages" / name
        if not checkout.exists():
            if required:
                fail(f"Lake did not materialize the pinned {name} checkout")
            continue
        completed = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=checkout,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        actual_revision = completed.stdout.strip()
        if actual_revision != expected_revision:
            fail(f"{name} checkout is {actual_revision}, expected {expected_revision}")
        status = subprocess.run(
            ["git", "status", "--porcelain=v1", "--untracked-files=all"],
            cwd=checkout,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if status.stdout:
            fail(f"pinned dependency checkout {name} is dirty")


def git_state() -> bytes:
    completed = subprocess.run(
        ["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return completed.stdout


def configured_gates(original_rnt: pathlib.Path | None) -> tuple[Gate, ...]:
    if original_rnt is None:
        return GATES
    argument = str(original_rnt)
    return tuple(
        Gate(
            gate.name,
            f"{gate.display} --original-rnt {shlex.quote(argument)}",
            (*gate.argv, "--original-rnt", argument),
        )
        if gate.name == "provenance audit"
        else gate
        for gate in GATES
    )


def configured_environment(original_rnt: pathlib.Path | None) -> dict[str, str]:
    environment = os.environ.copy()
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONWARNINGS"] = "error"
    environment.pop("RNT_ORIGINAL_REPOSITORY", None)
    if original_rnt is not None:
        environment["RNT_ORIGINAL_REPOSITORY"] = str(original_rnt)
    return environment


def normalize_original_rnt(original_rnt: pathlib.Path | None) -> pathlib.Path | None:
    if original_rnt is None:
        return None
    repository = original_rnt.expanduser().resolve()
    if not (repository / ".git").exists():
        fail(f"--original-rnt is not a Git repository: {repository}")
    return repository


def show_plan(original_rnt: pathlib.Path | None) -> None:
    for index, gate in enumerate(configured_gates(original_rnt), start=1):
        print(f"{index:02d}. {gate.display}")


def run(require_clean: bool, original_rnt: pathlib.Path | None) -> None:
    preflight()
    initial = git_state()
    if require_clean and initial:
        fail("--require-clean was requested but the initial worktree is dirty")

    environment = configured_environment(original_rnt)
    gates = configured_gates(original_rnt)
    try:
        for index, gate in enumerate(gates, start=1):
            print(f"\n[{index}/{len(gates)}] {gate.name}: {gate.display}", flush=True)
            subprocess.run(gate.argv, cwd=ROOT, env=environment, check=True)
            # `check-test` and `check-lint` validate the configured drivers but
            # do not materialize dependencies in a cold clone.  The default
            # build is the first gate that guarantees the pinned checkout.
            if index == 3:
                verify_dependency_checkouts(required=True)
    finally:
        final = git_state()
        if final != initial:
            fail("the release gate changed the worktree")
    print("\nRNT-LIGHT release gate: PASS", flush=True)


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--show-plan",
        action="store_true",
        help="print the exact command plan without executing any command",
    )
    parser.add_argument(
        "--require-clean",
        action="store_true",
        help="also require an initially clean git worktree",
    )
    parser.add_argument(
        "--original-rnt",
        type=pathlib.Path,
        metavar="PATH",
        help=(
            "also replay the pinned earliest-snapshot claims against a local clone of "
            "the original RNT repository"
        ),
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    original_rnt = normalize_original_rnt(args.original_rnt)
    if args.show_plan:
        show_plan(original_rnt)
        return 0
    run(args.require_clean, original_rnt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
