#!/usr/bin/env python3
"""Mutation tests for the generated release-integrity artifact."""

from __future__ import annotations

import importlib.util
import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from unittest import mock


ROOT = pathlib.Path(__file__).resolve().parents[2]
GENERATOR = ROOT / "scripts" / "generate_stats.py"
GENERATOR_SPEC = importlib.util.spec_from_file_location("rnt_generate_stats", GENERATOR)
if GENERATOR_SPEC is None or GENERATOR_SPEC.loader is None:
    raise RuntimeError("could not load release-integrity generator")
STATS = importlib.util.module_from_spec(GENERATOR_SPEC)
GENERATOR_SPEC.loader.exec_module(STATS)
REPRODUCER = ROOT / "scripts" / "reproduce.py"
REPRODUCER_SPEC = importlib.util.spec_from_file_location("rnt_reproduce", REPRODUCER)
if REPRODUCER_SPEC is None or REPRODUCER_SPEC.loader is None:
    raise RuntimeError("could not load release orchestrator")
REPRODUCE = importlib.util.module_from_spec(REPRODUCER_SPEC)
sys.modules[REPRODUCER_SPEC.name] = REPRODUCE
REPRODUCER_SPEC.loader.exec_module(REPRODUCE)
SURFACE_CHECKER = ROOT / "scripts" / "check_lean_surface.py"
SURFACE_SPEC = importlib.util.spec_from_file_location(
    "rnt_check_lean_surface", SURFACE_CHECKER
)
if SURFACE_SPEC is None or SURFACE_SPEC.loader is None:
    raise RuntimeError("could not load Lean surface checker")
SURFACE = importlib.util.module_from_spec(SURFACE_SPEC)
SURFACE_SPEC.loader.exec_module(SURFACE)


class ReleaseIntegrityMutationTests(unittest.TestCase):
    def test_retired_legacy_module_reintroduction_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rnt-retired-module-") as temporary:
            root = pathlib.Path(temporary)
            path = root / "RNT" / "Legacy.lean"
            path.parent.mkdir(parents=True)
            path.write_text("import RNT\n", encoding="utf-8")
            with (
                mock.patch.object(SURFACE, "ROOT", root),
                mock.patch.object(sys, "argv", [str(SURFACE_CHECKER)]),
                redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(SURFACE.main(), 1)

    def test_retired_legacy_import_reintroduction_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rnt-retired-import-") as temporary:
            root = pathlib.Path(temporary)
            path = root / "Probe.lean"
            path.write_text("import RNT.Legacy\n", encoding="utf-8")
            with (
                mock.patch.object(SURFACE, "ROOT", root),
                mock.patch.object(sys, "argv", [str(SURFACE_CHECKER)]),
                redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(SURFACE.main(), 1)

    def test_original_history_replay_is_explicitly_opt_in(self) -> None:
        ordinary = REPRODUCE.configured_gates(None)
        self.assertEqual(ordinary, REPRODUCE.GATES)
        ordinary_provenance = next(
            gate for gate in ordinary if gate.name == "provenance audit"
        )
        self.assertNotIn("--original-rnt", ordinary_provenance.argv)

        original = pathlib.Path("/example/original RNT")
        historical = REPRODUCE.configured_gates(original)
        historical_provenance = next(
            gate for gate in historical if gate.name == "provenance audit"
        )
        self.assertEqual(
            historical_provenance.argv[-2:],
            ("--original-rnt", str(original)),
        )
        self.assertIn(
            "--original-rnt '/example/original RNT'", historical_provenance.display
        )
        self.assertEqual(len(historical), len(ordinary))

    def test_original_history_argument_is_typed_as_a_path(self) -> None:
        args = REPRODUCE.parse_args(["--original-rnt", "/example/RNT"])
        self.assertEqual(args.original_rnt, pathlib.Path("/example/RNT"))

    def test_ambient_history_path_cannot_activate_deep_mode(self) -> None:
        ambient = "/private/tmp/ambient-rnt-must-not-leak"
        explicit = pathlib.Path("/explicit/original-rnt")
        with mock.patch.dict(
            REPRODUCE.os.environ,
            {"RNT_ORIGINAL_REPOSITORY": ambient},
            clear=False,
        ):
            ordinary = REPRODUCE.configured_environment(None)
            historical = REPRODUCE.configured_environment(explicit)
        self.assertNotIn("RNT_ORIGINAL_REPOSITORY", ordinary)
        self.assertEqual(historical["RNT_ORIGINAL_REPOSITORY"], str(explicit))
        self.assertEqual(ordinary["PYTHONDONTWRITEBYTECODE"], "1")
        self.assertEqual(ordinary["PYTHONWARNINGS"], "error")

    def test_full_gate_surface_is_in_integrity_set(self) -> None:
        required = {
            ".github/workflows/lean.yml",
            ".gitignore",
            "LICENSE",
            "README.md",
            "artifacts/provenance-manifest-v2.json",
            "docs/RESEARCH_PROGRAM.md",
            "docs/PROVENANCE.md",
            "docs/PRIOR_ART.md",
            "docs/TECHNICAL_VALIDATION.md",
            "tests/reference/test_docs_claims.py",
            "tests/reference/test_provenance.py",
            "tests/reference/test_release_integrity.py",
            "tests/reference/test_static_analysis.py",
            "benchmarks/star/README.md",
            "scripts/bootstrap_lint_tools.py",
            "scripts/check_docs.py",
            "scripts/check_provenance.py",
            "scripts/generate_stats.py",
            "scripts/reproduce.py",
            "scripts/check_static_analysis.py",
            "pyrightconfig.json",
            "requirements-lint.txt",
            "ruff.toml",
        }
        self.assertTrue(required.issubset(set(STATS.RELEASE_ARTIFACTS)))

    def test_provenance_note_mutation_makes_generated_gate_red(self) -> None:
        relative = "docs/PROVENANCE.md"
        with tempfile.TemporaryDirectory(prefix="rnt-release-integrity-") as temporary:
            root = pathlib.Path(temporary)
            report = root / relative
            report.parent.mkdir(parents=True)
            report.write_text("original provenance\n", encoding="utf-8")
            (root / "RNTTest" / "V2").mkdir(parents=True)
            (root / "RNTTest" / "V2" / "Axioms.lean").write_text("", encoding="utf-8")
            (root / "lake-manifest.json").write_text(
                json.dumps({"packages": [{"name": "mathlib", "rev": "test-revision"}]}),
                encoding="utf-8",
            )
            (root / "lean-toolchain").write_text("test-toolchain\n", encoding="utf-8")
            artifact = root / "artifacts" / "release-stats-v1.json"
            artifact.parent.mkdir(parents=True)

            with (
                mock.patch.object(STATS, "ROOT", root),
                mock.patch.object(STATS, "ARTIFACT", artifact),
                mock.patch.object(STATS, "RELEASE_ARTIFACTS", (relative,)),
            ):
                artifact.write_bytes(STATS.canonical_bytes(STATS.build_stats()))
                report.write_text("mutated provenance\n", encoding="utf-8")
                self.assertEqual(STATS.main(["--check"]), 1)

    def test_prior_art_mutation_makes_generated_gate_red(self) -> None:
        relative = "docs/PRIOR_ART.md"
        with tempfile.TemporaryDirectory(prefix="rnt-release-integrity-") as temporary:
            root = pathlib.Path(temporary)
            report = root / relative
            report.parent.mkdir(parents=True)
            report.write_text("scoped record\n", encoding="utf-8")
            (root / "RNTTest" / "V2").mkdir(parents=True)
            (root / "RNTTest" / "V2" / "Axioms.lean").write_text("", encoding="utf-8")
            (root / "lake-manifest.json").write_text(
                json.dumps({"packages": [{"name": "mathlib", "rev": "test-revision"}]}),
                encoding="utf-8",
            )
            (root / "lean-toolchain").write_text("test-toolchain\n", encoding="utf-8")
            artifact = root / "artifacts" / "release-stats-v1.json"
            artifact.parent.mkdir(parents=True)

            with (
                mock.patch.object(STATS, "ROOT", root),
                mock.patch.object(STATS, "ARTIFACT", artifact),
                mock.patch.object(STATS, "RELEASE_ARTIFACTS", (relative,)),
            ):
                artifact.write_bytes(STATS.canonical_bytes(STATS.build_stats()))
                report.write_text("scoped record changed\n", encoding="utf-8")
                self.assertEqual(STATS.main(["--check"]), 1)


if __name__ == "__main__":
    unittest.main()
