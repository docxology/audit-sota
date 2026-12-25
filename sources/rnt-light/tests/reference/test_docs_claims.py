#!/usr/bin/env python3
"""Negative tests for artifact-bound public documentation claims."""

from __future__ import annotations

import hashlib
import importlib.util
import pathlib
import tempfile
import unittest
from unittest import mock


ROOT = pathlib.Path(__file__).resolve().parents[2]
CHECKER = ROOT / "scripts" / "check_docs.py"
CHECKER_SPEC = importlib.util.spec_from_file_location("rnt_check_docs", CHECKER)
if CHECKER_SPEC is None or CHECKER_SPEC.loader is None:
    raise RuntimeError("could not load documentation checker")
DOCS_CHECKER = importlib.util.module_from_spec(CHECKER_SPEC)
CHECKER_SPEC.loader.exec_module(DOCS_CHECKER)


class DocumentationClaimMutationTests(unittest.TestCase):
    def test_readme_mixed_response_sign_drift_is_rejected(self) -> None:
        source = DOCS_CHECKER.README.read_text(encoding="utf-8")
        original = "| Edge and ground on the same branch | `-4/125` |"
        self.assertIn(original, source)
        mutated = source.replace(original, original.replace("-4/125", "4/125"))
        mutated += f"\n<!-- stale response table canary {original} -->\n"
        with self.assertRaises(DOCS_CHECKER.DocumentationError) as raised:
            DOCS_CHECKER.validate_response_example(mutated)
        self.assertIn("three-branch response table drifted", str(raised.exception))

    def assert_readme_mutation_rejected(
        self,
        old: str,
        new: str,
        expected_error: str,
    ) -> None:
        source = DOCS_CHECKER.README.read_text(encoding="utf-8")
        self.assertIn(old, source)
        mutated = (
            source.replace(old, new, 1) + f"\n<!-- stale README canary {old} -->\n"
        )
        with self.assertRaises(DOCS_CHECKER.DocumentationError) as raised:
            DOCS_CHECKER.validate_required_content(mutated)
        self.assertIn(expected_error, str(raised.exception))

    def test_readme_hero_count_drift_is_rejected(self) -> None:
        self.assert_readme_mutation_rejected(
            "**17,179,869,184 response words**",
            "**17,179,869,185 response words**",
            "README hundred-million coordinate claim drifted",
        )

    def test_readme_dense_rank_timing_drift_is_rejected(self) -> None:
        self.assert_readme_mutation_rejected(
            "between those two named implementations",
            "between all numerical implementations",
            "README headline timing comparator drifted",
        )

    def test_readme_symmetry_contract_drift_is_rejected(self) -> None:
        self.assert_readme_mutation_rejected(
            "the load and observable invariant, and the equilibrium unique",
            "the load and observable present, and the equilibrium computed",
            "README symmetry contract drifted",
        )

    def test_readme_application_bridge_drift_is_rejected(self) -> None:
        self.assert_readme_mutation_rejected(
            "| Communications and sensing | antenna elements, channels, sensor branches |",
            "| Communications and sensing | all communication systems |",
            "README application bridge contract drifted",
        )

    def test_readme_n32_scale_drift_is_rejected(self) -> None:
        self.assert_readme_mutation_rejected(
            "| 32 | 18,446,744,073,709,551,616 | 128 EiB | 6,545 | 561 |",
            "| 32 | 18,446,744,073,709,551,617 | 128 EiB | 6,545 | 561 |",
            "README scale table drifted",
        )

    def test_external_probe_set_includes_prior_art_links(self) -> None:
        with mock.patch.object(DOCS_CHECKER, "probe_url") as probe:
            links = DOCS_CHECKER.validate_document_links(skip_external=False)
        self.assertGreater(len(links), 0)
        self.assertEqual(
            {call.args[0] for call in probe.call_args_list},
            links,
        )
        prior_art_links = set(DOCS_CHECKER.markdown_links(DOCS_CHECKER.PRIOR_ART))
        self.assertTrue(prior_art_links <= links)

    def test_star_metric_drift_is_rejected_by_active_docs_path(self) -> None:
        technical = DOCS_CHECKER.TECHNICAL.read_text(encoding="utf-8")
        captured = "57098.878150055716"
        mutated = "57098.878150055717"
        self.assertIn(captured, technical)
        self.assertNotIn(mutated, technical)

        with tempfile.TemporaryDirectory(prefix="rnt-docs-") as temporary:
            path = pathlib.Path(temporary) / "TECHNICAL_VALIDATION.md"
            path.write_text(
                technical.replace(captured, mutated)
                + f"\n<!-- stale checker canary {captured} -->\n",
                encoding="utf-8",
            )
            with mock.patch.object(DOCS_CHECKER, "TECHNICAL", path):
                with self.assertRaises(DOCS_CHECKER.DocumentationError) as raised:
                    DOCS_CHECKER.validate_required_content(
                        DOCS_CHECKER.README.read_text(encoding="utf-8")
                    )

        self.assertIn("Technical star timing paragraph drifted", str(raised.exception))

    def assert_prior_art_mutation_rejected(self, old: str, new: str) -> None:
        source = DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8")
        self.assertIn(old, source)
        with tempfile.TemporaryDirectory(prefix="rnt-prior-art-") as temporary:
            path = pathlib.Path(temporary) / "PRIOR_ART.md"
            path.write_text(source.replace(old, new), encoding="utf-8")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            with (
                mock.patch.object(DOCS_CHECKER, "PRIOR_ART", path),
                mock.patch.object(DOCS_CHECKER, "EXPECTED_PRIOR_ART_SHA256", digest),
            ):
                with self.assertRaises(DOCS_CHECKER.DocumentationError):
                    DOCS_CHECKER.validate_prior_art()

    def assert_prior_art_append_rejected(self, addition: str) -> None:
        source = DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="rnt-prior-art-") as temporary:
            path = pathlib.Path(temporary) / "PRIOR_ART.md"
            path.write_text(f"{source}\n{addition}\n", encoding="utf-8")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            with (
                mock.patch.object(DOCS_CHECKER, "PRIOR_ART", path),
                mock.patch.object(DOCS_CHECKER, "EXPECTED_PRIOR_ART_SHA256", digest),
            ):
                with self.assertRaises(DOCS_CHECKER.DocumentationError):
                    DOCS_CHECKER.validate_prior_art()

    def assert_prior_art_append_accepted(self, addition: str) -> None:
        source = DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="rnt-prior-art-") as temporary:
            path = pathlib.Path(temporary) / "PRIOR_ART.md"
            path.write_text(f"{source}\n{addition}\n", encoding="utf-8")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            with (
                mock.patch.object(DOCS_CHECKER, "PRIOR_ART", path),
                mock.patch.object(DOCS_CHECKER, "EXPECTED_PRIOR_ART_SHA256", digest),
            ):
                DOCS_CHECKER.validate_prior_art()

    def test_prior_art_unbound_digest_drift_is_rejected(self) -> None:
        source = DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory(prefix="rnt-prior-art-") as temporary:
            path = pathlib.Path(temporary) / "PRIOR_ART.md"
            path.write_text(f"{source}\nUnbound edit.\n", encoding="utf-8")
            with mock.patch.object(DOCS_CHECKER, "PRIOR_ART", path):
                with self.assertRaises(DOCS_CHECKER.DocumentationError) as raised:
                    DOCS_CHECKER.validate_prior_art()
        self.assertIn("canonical artifact digest drift", str(raised.exception))

    def test_prior_art_status_promotion_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "**Claim status:** `Research frontier`",
            "**Claim status:** `Machine-checked`",
        )

    def test_prior_art_search_date_drift_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "**Search date:** 2026-09-02",
            "**Search date:** 2026-09-03",
        )

    def test_prior_art_absence_overclaim_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "It is not\nproof that no earlier result exists",
            "It is proof that no earlier result exists",
        )

    def test_prior_art_minimality_overclaim_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "The number 78 is not claimed to be minimal.",
            "The number 78 is minimal.",
        )

    def test_prior_art_full_operator_overclaim_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "The local `x/y` flip fixes the Schur-center perturbation and radial center\n"
            "compliance. It does not fix the full lifted physical matrix or the full lifted\n"
            "equilibrium and must not be advertised as a symmetry of either object.",
            "The full lifted operator is local-flip equivariant.",
        )

    def test_prior_art_subscription_gate_closure_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "subscription-database and patent-search gate must\nremain open",
            "subscription-database and patent-search gate is complete",
        )

    def test_prior_art_closest_graph_warning_removal_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "https://arxiv.org/abs/2603.04963",
            "https://example.invalid/removed-graph-warning",
        )

    def test_prior_art_espacenet_availability_overclaim_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "Espacenet was not accessed.",
            "Espacenet was fully searched.",
        )

    def test_prior_art_subscription_coverage_overclaim_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "not systematically searched through authenticated subscriptions.",
            "systematically searched through authenticated subscriptions.",
        )

    def test_prior_art_hidden_caveat_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "The number 78 is not claimed to be minimal.",
            "<!-- The number 78 is not claimed to be minimal. -->",
        )

    def test_prior_art_downscope_section_removal_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "## Automatic downscope rules",
            "## Removed claim controls",
        )

    def test_prior_art_recurrence_falsifier_polarity_is_bound(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "If multiplication by the declared Schur-center perturbation does not preserve\n"
            "   the radial pullback, retract the finite radial recurrence claim.",
            "If multiplication by the declared Schur-center perturbation preserves\n"
            "   the radial pullback, retract the finite radial recurrence claim.",
        )

    def test_prior_art_open_gate_forbids_all_legal_conclusions(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "make no novelty, priority,\n"
            "   patentability, or freedom-to-operate claim.",
            "make no priority claim.",
        )

    def test_prior_art_append_only_overclaims_are_rejected(self) -> None:
        additions = (
            "RNT‑LIGHT provides the world’s first machine-checked proof.",
            "The 78-coordinate reduction is m&#105;n<i>i</i>mal.",
            "The full physical operator is invariant under every local x/y flip.",
            "A complete patent search found no relevant patents.",
            "All subscription databases were systematically searched.",
            "This is the first machine-checked proof of the reduction.",
            "We present the first exact proof of this construction.",
            "The 78-coordinate construction is minimal.",
            "The full lifted operator commutes with every local flip.",
            "Local flips are symmetries of the full equilibrium.",
            "We found no relevant patents after an exhaustive patent search.",
            "We systematically searched every authenticated subscription database.",
            "The full physical system reduces exactly to 78 dimensions.",
            "Our work is the first machine-checked proof of this reduction.",
            "RNT-LIGHT offers the first exact proof of this construction.",
            "No previous publication contains this result.",
            "The 78-coordinate construction is provably minimal.",
            "Every local flip preserves the full physical operator.",
            "The full operator admits local flips as exact symmetries.",
            "We completed an exhaustive patent search and found nothing relevant.",
            "Every authenticated subscription database has been systematically searched.",
            "The full lifted operator can be compressed to 78 dimensions.",
            "We achieve a 78-dimensional reduction of the full operator.",
        )
        for addition in additions:
            with self.subTest(addition=addition):
                self.assert_prior_art_append_rejected(addition)

    def test_prior_art_negative_novelty_sentence_is_accepted(self) -> None:
        self.assert_prior_art_append_accepted("The literature does not prove novelty.")

    def test_prior_art_canonical_source_rows_are_bound(self) -> None:
        source = DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8")
        for authors, title, url, year in DOCS_CHECKER.EXPECTED_PRIOR_ART_SOURCES:
            marker = f"| {authors}, [*{title}*]({url}), {year} |"
            row = next(
                (line for line in source.splitlines() if line.startswith(marker)), None
            )
            self.assertIsNotNone(row, marker)
            with self.subTest(source=authors):
                self.assert_prior_art_mutation_rejected(str(row), "")

    def test_prior_art_source_title_and_year_drift_are_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "https://doi.org/10.5802/aif.2111), 2005",
            "https://doi.org/10.5802/aif.2111), 1905",
        )
        self.assert_prior_art_mutation_rejected(
            "Bivariate P-polynomial association schemes",
            "Unrelated title",
        )

    def test_prior_art_parenthesized_doi_is_not_truncated(self) -> None:
        expected = "https://doi.org/10.1016/0097-3165%2895%2990050-0"
        links = set(DOCS_CHECKER.markdown_links(DOCS_CHECKER.PRIOR_ART))
        self.assertIn(expected, links)
        self.assertNotIn("https://doi.org/10.1016/0097-3165(95", links)

    def test_prior_art_theorem_anchor_drift_is_rejected(self) -> None:
        self.assert_prior_art_mutation_rejected(
            "- `tensorFlip_radialTensor`;",
            "- `tensorFlip_starCompliance`;",
        )

    def test_prior_art_hidden_html_evidence_is_rejected(self) -> None:
        source_row = next(
            line
            for line in DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8").splitlines()
            if line.startswith("| C. Godsil, [*Generalized Hamming schemes*]")
        )
        mutations = (
            (
                "The number 78 is not claimed to be minimal.",
                "<div hidden>\nThe number 78 is not claimed to be minimal.\n</div>",
            ),
            (source_row, f"<div hidden>\n{source_row}\n</div>"),
            (
                "- `tensorFlip_radialTensor`;",
                "<div hidden>\n- `tensorFlip_radialTensor`;\n</div>",
            ),
        )
        for old, new in mutations:
            with self.subTest(old=old):
                self.assert_prior_art_mutation_rejected(old, new)

    def test_prior_art_fenced_code_evidence_is_rejected(self) -> None:
        source_row = next(
            line
            for line in DOCS_CHECKER.PRIOR_ART.read_text(encoding="utf-8").splitlines()
            if line.startswith("| C. Godsil, [*Generalized Hamming schemes*]")
        )
        mutations = (
            (
                "The number 78 is not claimed to be minimal.",
                "```text\nThe number 78 is not claimed to be minimal.\n```",
            ),
            (source_row, f"```markdown\n{source_row}\n```"),
            (
                "- `tensorFlip_radialTensor`;",
                "```markdown\n- `tensorFlip_radialTensor`;\n```",
            ),
            (
                "The number 78 is not claimed to be minimal.",
                "````text\nThe number 78 is not claimed to be minimal.\n````",
            ),
            (source_row, f"````markdown\n{source_row}\n````"),
            (
                "- `tensorFlip_radialTensor`;",
                "````markdown\n- `tensorFlip_radialTensor`;\n````",
            ),
            (
                "The number 78 is not claimed to be minimal.",
                "```text\nThe number 78 is not claimed to be minimal.",
            ),
        )
        for old, new in mutations:
            with self.subTest(old=old):
                self.assert_prior_art_mutation_rejected(old, new)


if __name__ == "__main__":
    unittest.main()
