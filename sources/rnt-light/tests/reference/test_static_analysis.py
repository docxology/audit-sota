#!/usr/bin/env python3
"""Mutation tests for the fail-closed multi-language static-analysis gate."""

from __future__ import annotations

import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
CHECKER = ROOT / "scripts" / "check_static_analysis.py"
SPEC = importlib.util.spec_from_file_location("rnt_check_static_analysis", CHECKER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load static-analysis gate")
STATIC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STATIC)


class StaticAnalysisMutationTests(unittest.TestCase):
    def test_missing_analyzer_is_a_failure(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rnt-missing-analyzer-") as temporary:
            with self.assertRaises(STATIC.StaticAnalysisError):
                STATIC.tool_path(pathlib.Path(temporary), "ruff")

    def test_pyright_warning_is_a_failure(self) -> None:
        report = {
            "generalDiagnostics": [
                {
                    "severity": "warning",
                    "file": "mutant.py",
                    "message": "mutant warning",
                }
            ],
            "summary": {"filesAnalyzed": 1, "errorCount": 0, "warningCount": 1},
        }
        with self.assertRaises(STATIC.StaticAnalysisError):
            STATIC.validate_pyright_report(report, expected_files=1)

    def test_pyright_coverage_omission_is_a_failure(self) -> None:
        report = {
            "generalDiagnostics": [],
            "summary": {"filesAnalyzed": 1, "errorCount": 0, "warningCount": 0},
        }
        with self.assertRaises(STATIC.StaticAnalysisError):
            STATIC.validate_pyright_report(report, expected_files=2)

    def test_duplicate_json_key_is_a_failure(self) -> None:
        with self.assertRaises(STATIC.StaticAnalysisError):
            STATIC.reject_duplicate_keys([("claim", True), ("claim", False)])

    def test_clean_pyright_report_is_accepted(self) -> None:
        report = {
            "generalDiagnostics": [],
            "summary": {"filesAnalyzed": 3, "errorCount": 0, "warningCount": 0},
        }
        STATIC.validate_pyright_report(report, expected_files=3)

    def test_nonfinite_json_number_is_a_failure(self) -> None:
        with self.assertRaises(STATIC.StaticAnalysisError):
            STATIC.parse_json_text('{"claim": NaN}', label="mutant.json")

    def test_misspelled_schema_keyword_is_a_failure(self) -> None:
        mutant = {
            "$schema": STATIC.EXPECTED_JSON_SCHEMA_DRAFT,
            "type": "object",
            "requried": ["claim"],
        }
        with self.assertRaises(STATIC.StaticAnalysisError):
            STATIC.audit_schema_keywords(mutant, label="mutant schema")

    def test_orphan_lean_source_is_a_failure(self) -> None:
        graph = {
            "RNT.lean": ("RNT/Core.lean",),
            "RNT/Core.lean": (),
            "RNT/Orphan.lean": (),
        }
        self.assertEqual(
            STATIC.unreachable_lean_sources(graph, ("RNT.lean",)),
            ("RNT/Orphan.lean",),
        )

    def test_python_formatter_is_a_distinct_gate_layer(self) -> None:
        names = [name for name, _ in STATIC.default_layers()]
        self.assertIn("Ruff format", names)

    def test_python_suppression_is_a_failure(self) -> None:
        source = "value = missing_name  # " + "no" + "qa: F821\n"
        findings = STATIC.python_escape_findings(source, label="mutant.py")
        self.assertEqual(len(findings), 1)

    def test_typing_any_is_a_failure(self) -> None:
        source = "from typing import " + "A" + "ny\nvalue: " + "A" + "ny\n"
        findings = STATIC.python_escape_findings(source, label="mutant.py")
        self.assertEqual(len(findings), 1)

    def test_later_layers_run_after_an_earlier_failure(self) -> None:
        calls: list[str] = []

        def first() -> None:
            calls.append("first")
            raise STATIC.StaticAnalysisError("deliberate first-layer failure")

        def second() -> None:
            calls.append("second")

        failures = STATIC.evaluate_layers((("first", first), ("second", second)))
        self.assertEqual(calls, ["first", "second"])
        self.assertEqual(len(failures), 1)
        self.assertIn("deliberate first-layer failure", failures[0])


if __name__ == "__main__":
    unittest.main()
