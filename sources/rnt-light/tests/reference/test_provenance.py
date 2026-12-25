#!/usr/bin/env python3
"""Mutation tests for the identity-free provenance contract."""

from __future__ import annotations

import copy
import importlib.util
import json
import pathlib
import tempfile
import unittest
from unittest import mock


ROOT = pathlib.Path(__file__).resolve().parents[2]
CHECKER_PATH = ROOT / "scripts" / "check_provenance.py"
SPEC = importlib.util.spec_from_file_location("rnt_check_provenance", CHECKER_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load provenance checker")
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


class ProvenanceMutationTests(unittest.TestCase):
    """Keep provenance structure, evidence, and language fail-closed."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = CHECKER.read_json(CHECKER.DEFAULT_MANIFEST)

    def validate_mutation(self, mutate: object) -> str:
        data = copy.deepcopy(self.manifest)
        if not callable(mutate):
            raise TypeError("mutation must be callable")
        mutate(data)
        with tempfile.TemporaryDirectory(prefix="rnt-provenance-") as temporary:
            path = pathlib.Path(temporary) / "manifest.json"
            path.write_text(
                json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            with self.assertRaises(CHECKER.ProvenanceError) as raised:
                CHECKER.validate(path)
        return str(raised.exception)

    def public_files(self, **extra: str) -> dict[str, str]:
        files = {
            "README.md": CHECKER.README.read_text(encoding="utf-8"),
            ".gitignore": (ROOT / ".gitignore").read_text(encoding="utf-8"),
        }
        files.update(extra)
        return files

    def test_current_manifest_passes(self) -> None:
        CHECKER.validate()

    def test_duplicate_json_key_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rnt-provenance-") as temporary:
            path = pathlib.Path(temporary) / "duplicate.json"
            path.write_text('{"schema":"a","schema":"b"}\n', encoding="utf-8")
            with self.assertRaises(CHECKER.ProvenanceError) as raised:
                CHECKER.read_json(path)
        self.assertIn("duplicate JSON key", str(raised.exception))

    def test_nonfinite_json_number_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rnt-provenance-") as temporary:
            path = pathlib.Path(temporary) / "nonfinite.json"
            path.write_text('{"value":NaN}\n', encoding="utf-8")
            with self.assertRaises(CHECKER.ProvenanceError) as raised:
                CHECKER.read_json(path)
        self.assertIn("non-finite JSON number", str(raised.exception))

    def test_top_level_drift_is_rejected(self) -> None:
        message = self.validate_mutation(lambda data: data.update({"extra": True}))
        self.assertIn("key set drift", message)

    def test_future_timestamp_is_rejected(self) -> None:
        message = self.validate_mutation(
            lambda data: data.update({"generated_at": "2999-01-01T00:00:00Z"})
        )
        self.assertIn("future", message)

    def test_workstream_id_must_be_anonymous(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            workstreams = data["workstreams"]
            if not isinstance(workstreams, list) or not isinstance(
                workstreams[0], dict
            ):
                raise TypeError("bad fixture")
            workstreams[0]["id"] = "named-role"

        message = self.validate_mutation(mutate)
        self.assertIn("workstream set drift", message)

    def test_workstream_hypothesis_is_required(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            workstreams = data["workstreams"]
            if not isinstance(workstreams, list) or not isinstance(
                workstreams[0], dict
            ):
                raise TypeError("bad fixture")
            workstreams[0]["hypothesis"] = ""

        message = self.validate_mutation(mutate)
        self.assertIn("is not text", message)

    def test_unknown_event_workstream_is_rejected(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            events = data["research_events"]
            if not isinstance(events, list) or not isinstance(events[0], dict):
                raise TypeError("bad fixture")
            events[0]["workstream_ids"] = ["W99"]

        message = self.validate_mutation(mutate)
        self.assertIn("unknown workstream", message)

    def test_claim_status_promotion_is_rejected(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            claims = data["claims"]
            if not isinstance(claims, list):
                raise TypeError("bad fixture")
            for claim in claims:
                if (
                    isinstance(claim, dict)
                    and claim.get("id") == "operator-specific-novelty"
                ):
                    claim["status"] = "Machine-checked"

        message = self.validate_mutation(mutate)
        self.assertIn("claim status drift", message)

    def test_evidence_digest_drift_is_rejected(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            claims = data["claims"]
            if not isinstance(claims, list) or not isinstance(claims[0], dict):
                raise TypeError("bad fixture")
            evidence = claims[0]["evidence"]
            if not isinstance(evidence, list) or not isinstance(evidence[0], dict):
                raise TypeError("bad fixture")
            evidence[0]["sha256"] = "0" * 64

        message = self.validate_mutation(mutate)
        self.assertIn("evidence digest drift", message)

    def test_theorem_anchor_drift_is_rejected(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            claims = data["claims"]
            if not isinstance(claims, list):
                raise TypeError("bad fixture")
            for claim in claims:
                if (
                    isinstance(claim, dict)
                    and claim.get("id") == "permutation-occupation-algebra"
                ):
                    bindings = claim["theorem_anchors"]
                    if not isinstance(bindings, list) or not isinstance(
                        bindings[0], dict
                    ):
                        raise TypeError("bad fixture")
                    bindings[0]["public"] = "RNT.missingTheorem"

        message = self.validate_mutation(mutate)
        self.assertIn("missing public theorem anchor", message)

    def test_external_review_cannot_close_silently(self) -> None:
        def mutate(data: dict[str, object]) -> None:
            review = data["external_review"]
            if not isinstance(review, dict):
                raise TypeError("bad fixture")
            review["status"] = "complete"

        message = self.validate_mutation(mutate)
        self.assertIn("external review gate was closed", message)

    def test_single_attribution_is_required(self) -> None:
        readme = CHECKER.README.read_text(encoding="utf-8")
        with self.assertRaises(CHECKER.ProvenanceError) as raised:
            CHECKER.validate_public_language(
                self.public_files(**{"README.md": readme + readme})
            )
        self.assertIn("exactly one attribution", str(raised.exception))

    def test_attribution_cannot_escape_readme(self) -> None:
        readme = CHECKER.README.read_text(encoding="utf-8")
        line = next(
            item
            for item in readme.splitlines()
            if item.startswith(CHECKER.ATTRIBUTION_PREFIX)
        )
        originator = line[len(CHECKER.ATTRIBUTION_PREFIX) : -1]
        with self.assertRaises(CHECKER.ProvenanceError) as raised:
            CHECKER.validate_public_language(
                self.public_files(**{"docs/example.md": originator})
            )
        self.assertIn("must occur once", str(raised.exception))

    def test_retired_public_language_is_rejected(self) -> None:
        forbidden = "".join(
            chr(code) for code in (105, 110, 118, 101, 115, 116, 111, 114)
        )
        with self.assertRaises(CHECKER.ProvenanceError) as raised:
            CHECKER.validate_public_language(
                self.public_files(**{"docs/example.md": forbidden})
            )
        self.assertIn("retired public-language token", str(raised.exception))

    def test_original_history_authorship_uses_readme_attribution(self) -> None:
        readme = CHECKER.README.read_text(encoding="utf-8")
        line = next(
            item
            for item in readme.splitlines()
            if item.startswith(CHECKER.ATTRIBUTION_PREFIX)
        )
        originator = line[len(CHECKER.ATTRIBUTION_PREFIX) : -1]
        original = self.manifest["original_program"]
        if not isinstance(original, dict):
            raise TypeError("bad fixture")
        commit = original["earliest_snapshot"]
        tree = original["snapshot_tree"]
        recorded = original["recorded_at"]
        blobs = original["source_blobs"]
        if not isinstance(blobs, dict):
            raise TypeError("bad fixture")

        def output(_repository: pathlib.Path, arguments: list[str]) -> str:
            if arguments[:2] == ["rev-list", "--max-parents=0"]:
                return str(commit)
            if arguments[-1] == str(commit) and "--format=%T" in arguments:
                return str(tree)
            if arguments[-1] == str(commit) and "--format=%aI" in arguments:
                return str(recorded)
            if arguments[-1] == str(commit) and "--format=%an" in arguments:
                return originator
            if arguments[-1] == str(commit) and "--format=%cn" in arguments:
                return originator
            if arguments[0] == "rev-parse":
                relative = arguments[1].split(":", maxsplit=1)[1]
                return str(blobs[relative])
            raise AssertionError(arguments)

        with (
            tempfile.TemporaryDirectory(prefix="rnt-original-") as temporary,
            mock.patch.object(CHECKER, "git_output", side_effect=output),
        ):
            repository = pathlib.Path(temporary)
            (repository / ".git").mkdir()
            CHECKER.validate_original_history(repository, self.manifest, originator)


if __name__ == "__main__":
    unittest.main()
