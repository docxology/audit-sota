#!/usr/bin/env python3
"""Generate deterministic, source-bound release statistics for RNT-LIGHT."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
from typing import Sequence


ROOT = pathlib.Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "artifacts" / "release-stats-v1.json"
IGNORED_PARTS = {".git", ".lake"}
RELEASE_ARTIFACTS = (
    ".github/workflows/lean.yml",
    ".gitignore",
    "LICENSE",
    "README.md",
    "artifacts/provenance-manifest-v2.json",
    "artifacts/response-jet-observation-v1.json",
    "artifacts/star-response-benchmark-v1.json",
    "benchmarks/response_jet_reference.py",
    "benchmarks/star/star_benchmark.cpp",
    "benchmarks/star/star_fraction_oracle.py",
    "benchmarks/star/run_star_benchmark.py",
    "benchmarks/star/validate_star_artifact.py",
    "benchmarks/star/README.md",
    "benchmarks/schema/response-jet-benchmark-v1.schema.json",
    "benchmarks/schema/star-response-benchmark-v1.schema.json",
    "tests/reference/test_response_jet.py",
    "tests/reference/test_star_response.py",
    "tests/reference/test_star_artifact.py",
    "tests/reference/test_docs_claims.py",
    "tests/reference/test_provenance.py",
    "tests/reference/test_release_integrity.py",
    "tests/reference/test_static_analysis.py",
    "docs/RESEARCH_PROGRAM.md",
    "docs/PROVENANCE.md",
    "docs/PRIOR_ART.md",
    "docs/TECHNICAL_VALIDATION.md",
    "scripts/check_docs.py",
    "scripts/check_provenance.py",
    "scripts/check_lean_surface.py",
    "scripts/check_static_analysis.py",
    "scripts/bootstrap_lint_tools.py",
    "scripts/generate_stats.py",
    "scripts/reproduce.py",
    "pyrightconfig.json",
    "requirements-lint.txt",
    "ruff.toml",
)


def source_files() -> list[pathlib.Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.lean")
        if not IGNORED_PARTS.intersection(path.relative_to(ROOT).parts)
    )


def line_count(paths: Sequence[pathlib.Path]) -> int:
    return sum(len(path.read_text(encoding="utf-8").splitlines()) for path in paths)


def aggregate_sha256(paths: Sequence[pathlib.Path]) -> str:
    digest = hashlib.sha256()
    for path in paths:
        relative = path.relative_to(ROOT).as_posix().encode("utf-8")
        content = path.read_bytes()
        digest.update(len(relative).to_bytes(8, "big"))
        digest.update(relative)
        digest.update(len(content).to_bytes(8, "big"))
        digest.update(content)
    return digest.hexdigest()


def mathlib_revision() -> str:
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    for package in manifest["packages"]:
        if package.get("name") == "mathlib":
            return str(package["rev"])
    raise RuntimeError("mathlib revision missing from lake-manifest.json")


def lexical_declaration_counts(paths: Sequence[pathlib.Path]) -> dict[str, int]:
    text = "\n".join(path.read_text(encoding="utf-8") for path in paths)
    return {
        "definitions_and_abbreviations": len(
            re.findall(r"\b(?:def|abbrev)\s+[A-Za-z_][A-Za-z0-9_']*", text)
        ),
        "theorems_and_lemmas": len(
            re.findall(r"\b(?:theorem|lemma)\s+[A-Za-z_][A-Za-z0-9_']*", text)
        ),
    }


def build_stats() -> dict[str, object]:
    lean = source_files()
    v2 = [
        path for path in lean if path.relative_to(ROOT).as_posix().startswith("RNT/V2")
    ]
    guards = (ROOT / "RNTTest" / "V2" / "Axioms.lean").read_text(encoding="utf-8")
    active_guards = re.findall(
        r"(?m)^#guard_msgs in #print axioms [A-Za-z_][A-Za-z0-9_.]*$",
        guards,
    )
    return {
        "schema": "rnt-light.release-stats.v1",
        "pinned_environment": {
            "lean_toolchain": (ROOT / "lean-toolchain")
            .read_text(encoding="utf-8")
            .strip(),
            "mathlib_revision": mathlib_revision(),
        },
        "formal_surface": {
            "lean_files": len(lean),
            "lean_lines": line_count(lean),
            "v2_source_files": len(v2),
            "v2_source_lines": line_count(v2),
            "lexical_declaration_counts": lexical_declaration_counts(lean),
            "pinned_axiom_guards": len(active_guards),
            "aggregate_source_sha256": aggregate_sha256(lean),
        },
        "declared_theorem_contract": {
            "response_algebra_dimension": 7,
            "first_response_channels": 3,
            "pairwise_mixed_channels": 3,
            "ordinary_weight_homology_dimensions_0_through_3": [1, 2, 2, 2],
            "cotangent_width": 3,
            "tensor_dimension_formula": "7^n",
            "exact_oracle_sites": 4,
            "executable_validation_sites": 64,
        },
        "release_artifact_sha256": {
            relative: hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
            for relative in RELEASE_ARTIFACTS
        },
        "evidence_classes": [
            "Machine-checked",
            "Executable validation",
            "Research frontier",
        ],
    }


def canonical_bytes(value: object) -> bytes:
    return (
        json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="write the tracked artifact")
    mode.add_argument(
        "--check", action="store_true", help="compare with the tracked artifact"
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    expected = canonical_bytes(build_stats())
    if args.write:
        ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
        ARTIFACT.write_bytes(expected)
        print(ARTIFACT.relative_to(ROOT))
        return 0
    if args.check:
        if not ARTIFACT.exists():
            print(
                f"missing generated artifact: {ARTIFACT.relative_to(ROOT)}",
                file=sys.stderr,
            )
            return 1
        if ARTIFACT.read_bytes() != expected:
            print(
                "release statistics are stale; run "
                "`python3 scripts/generate_stats.py --write`",
                file=sys.stderr,
            )
            return 1
        print("Generated release statistics: PASS")
        return 0
    sys.stdout.buffer.write(expected)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
