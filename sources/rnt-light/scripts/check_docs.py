#!/usr/bin/env python3
"""Validate the public RNT-LIGHT claims, examples, links, and artifacts."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import os
import pathlib
import re
import struct
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.request
from typing import Iterable, Sequence


ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
README = ROOT / "README.md"
TECHNICAL = ROOT / "docs" / "TECHNICAL_VALIDATION.md"
PROVENANCE_NOTE = ROOT / "docs" / "PROVENANCE.md"
PRIOR_ART = ROOT / "docs" / "PRIOR_ART.md"
EXPECTED_PRIOR_ART_SHA256 = (
    "efa6a3e5536aa118a066d13f38a715c2a35a86b84bb4dc0f6616dc41f023950a"
)
FRONTIER = ROOT / "docs" / "RESEARCH_PROGRAM.md"
EXAMPLES = ROOT / "docs" / "READMEExamples.lean"
WORKFLOW = ROOT / ".github" / "workflows" / "lean.yml"
OBSERVATION = ROOT / "artifacts" / "response-jet-observation-v1.json"
STAR_OBSERVATION = ROOT / "artifacts" / "star-response-benchmark-v1.json"
AXIOM_GUARDS = ROOT / "RNTTest" / "V2" / "Axioms.lean"

EXPECTED_PRIOR_ART_SOURCES = (
    (
        "F. Vaccarino",
        "The ring of multisymmetric functions",
        "https://doi.org/10.5802/aif.2111",
        "2005",
    ),
    (
        "D. Rydh",
        "A minimal set of generators for the ring of multisymmetric functions",
        "https://doi.org/10.5802/aif.2312",
        "2007",
    ),
    (
        "C. Godsil",
        "Generalized Hamming schemes",
        "https://arxiv.org/abs/1011.1044",
        "2010",
    ),
    (
        "W. Godsil and W. Martin",
        "Quotients of association schemes",
        "https://doi.org/10.1016/0097-3165%2895%2990050-0",
        "1995",
    ),
    (
        "P.-A. Bernard et al.",
        "Bivariate P-polynomial association schemes",
        "https://doi.org/10.5802/alco.344",
        "2024",
    ),
    (
        "P. Buchholz",
        "Exact and ordinary lumpability in finite Markov chains",
        "https://doi.org/10.2307/3215235",
        "1994",
    ),
    (
        "F. Dörfler and F. Bullo",
        "Kron Reduction of Graphs with Applications to Electrical Networks",
        "https://arxiv.org/abs/1102.2950",
        "2011/2013",
    ),
    (
        "J. Fike and J. Alonso",
        "The Development of Hyper-Dual Numbers for Exact Second-Derivative Calculations",
        "https://doi.org/10.2514/6.2011-886",
        "2011",
    ),
    (
        "F. Smola and J. Fleuriot",
        "Hyperdual Numbers and Forward Differentiation",
        "https://isa-afp.org/entries/Hyperdual.html",
        "2021",
    ),
    (
        "Y. Li, L. Sun, C. Bu",
        "Quadratic form estimations for Hessian matrices of resistance distance and Kirchhoff index of positive-weighted graphs",
        "https://arxiv.org/abs/2603.04963",
        "2026",
    ),
    (
        "Y. Watanabe",
        "Terwilliger Algebra of the Ordered Hamming Scheme",
        "https://arxiv.org/abs/2407.06550",
        "2024",
    ),
)

EXPECTED_PRIOR_ART_ANCHORS = (
    "starResponse_carrier_dimensions",
    "invariantStarCompliance_eq_radialLift",
    "occupationConvolution_starZ_radial_finite",
    "starResponse_carrier_dimensions_eleven",
    "radialOccupationFiberEquiv",
    "tensorFlip_radialTensor",
    "closedRadialTensor_eq_starCompliance",
    "tensorFlip_liftedStarSolution_one_leaf_not_fixed",
    "dense_to_occupation_coordinate_ratio_unbounded",
    "dense_to_radial_coordinate_ratio_unbounded",
    "occupation_to_radial_coordinate_ratio_unbounded",
)

CAPTURED_RUNTIME = {
    "python_implementation": "CPython",
    "python_version": "3.14.2",
    "platform": "macOS-26.6.2-arm64-arm-64bit-Mach-O",
}
CAPTURED_CANONICAL_PAYLOAD_SHA256 = (
    "6b27af310959d213a031c3dfadfb92eb59a6b7fb9a270eb1e32ec77430d17156"
)
STAR_OBSERVATION_SHA256 = (
    "0dca9f06933e0e54948e00d3bc6ebc94f69366eba3cb8dcc190200c562e8f5e4"
)
STAR_SOURCE_COMMIT = "2e42383466e7dab1bc3e7435f5fb5dd62fabd6e7"
STAR_SOURCE_TREE = "c71958754197730af6caee31554e2fc8a5986e5c"

SECTIONS = (
    "# RNT-LIGHT",
    "## Why mixed responses matter",
    "## What this project contributes",
    "## The computational result",
    "## How the reduction works",
    "## Certified physical observable",
    "## Executable evidence",
    "## Exact finite response calculus",
    "## Where the mechanism can matter",
    "## Claim ledger",
    "## Reproduction",
    "## Scope",
    "## Origin, prior art, and research frontier",
)
STATUSES = {"Machine-checked", "Executable validation", "Research frontier"}
EXPECTED_CLAIM_LEDGER = (
    (
        "Seven-dimensional finite response calculus, exact inverse, typed mixed channels, and tensor carrier",
        "`presentationAlgEquiv`, `finrank_responseAlgebra`, `matrix_perturbed_inverse_formula_two_sided`, `Jet2`, `evalJet2`, `polynomial_aeval_taylor_order_two`, `responseTensorPower_finrank`",
        "**Machine-checked**",
    ),
    (
        "Permutation invariants of the B4 tensor power and exact occupation multiplication",
        "`cellResponseTensorPower_finrank`, `occupationCoordinateEquiv`, `occupationOrbitBasis_mul`, `binarySector_complement_pairing`",
        "**Machine-checked**",
    ),
    (
        "Named star equilibrium and dense/occupation coefficient equality for every finite n",
        "`starBaseMatrix_posDef`, `starSolve_spec`, `StarResponse.liftedStarMatrix_solution_unique`, `StarResponse.denseStarCompliance_eq_starCompliance`, `StarResponse.invariantStarCompliance_eq_starOccupationEvaluator`",
        "**Machine-checked**",
    ),
    (
        "Center-compliance factorization and exact 4^n to choose(n+3,3) to choose(n+2,2) ledger",
        "`StarResponse.invariantStarCompliance_eq_radialLift`, `StarResponse.occupationConvolution_starZ_radial_finite`, `StarResponse.starResponse_carrier_dimensions`, `StarResponse.starResponse_carrier_dimensions_eleven`, `StarResponse.radialOccupationFiberEquiv`",
        "**Machine-checked**",
    ),
    (
        "Unbounded dense/occupation, dense/radial, and occupation/radial coordinate-count ratios",
        "`dense_to_occupation_coordinate_ratio_unbounded`, `dense_to_radial_coordinate_ratio_unbounded`, `occupation_to_radial_coordinate_ratio_unbounded`",
        "**Machine-checked**",
    ),
    (
        "Fixed 64-site response calculation with tangent, finite-difference, iterative, and canary checks",
        "response artifact, schema, reference tests",
        "**Executable validation**",
    ),
    (
        "Four same-output star evaluators, exact small-n oracles, negative controls, and 960 timing samples",
        "star artifact, semantic validator, replay test",
        "**Executable validation**",
    ),
    (
        "Identity-free record of the AI-assisted verification methodology and release gates; not independent attestation of historical process",
        "provenance manifest, axiom guards, release checkers",
        "**Executable validation**",
    ),
    (
        "Novelty, priority, patentability, and freedom to operate",
        "scoped prior-art ledger and open external-review gates",
        "**Research frontier**",
    ),
    (
        "A 10,000-fold advantage over the fastest valid structured same-output baseline on another operator family",
        "versioned predeclared benchmark protocol and promotion gate",
        "**Research frontier**",
    ),
    (
        "PDE, optimization, graph, quantum, lattice, action, cascade, and synthesis extensions",
        "promotion contracts in the Research Program",
        "**Research frontier**",
    ),
)
HERO = "Prove the symmetry. Remove the redundant computation."
BADGE_TARGET = "https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml"
BADGE_IMAGE = f"{BADGE_TARGET}/badge.svg"
REPRODUCTION_COMMAND = ".venv/bin/python scripts/reproduce.py"
DOI = "https://doi.org/10.2514/6.2011-886"
DOI_PROBE = "https://api.crossref.org/works/10.2514/6.2011-886"

PUBLIC_FILES = (README, TECHNICAL, FRONTIER)
FORBIDDEN = (
    (r"\bspeedups?\b", "unqualified performance language"),
    (r"production[ -]solver", "production-solver claim"),
    (r"HPC scalability", "HPC claim"),
    (r"axiom[- ]free", "false axiom claim"),
    (r"autonomous scientific", "autonomous-science claim"),
    (r"autonomous knowledge", "autonomous-knowledge claim"),
    (r"(?:∞|infinity)[ -]categor", "infinity-category claim"),
    (r"H(?:\^|³|3)_?red", "nonstandard H3 label"),
    (r"100% proof coverage", "coverage overclaim"),
    (r"arbitrary matrix inversion", "inverse overclaim"),
    (
        r"\b(?:every|all|arbitrary)\s+(?:stable|parameterized)\s+systems?\b",
        "fixed-example universalization",
    ),
    (r"\bvalidates? every public claim\b", "unbounded repository-validation claim"),
    (
        r"\b(?:is|becomes|serves as)\s+(?:automatically\s+)?(?:the\s+)?Laplacian\b",
        "automatic-Laplacian claim",
    ),
    (r"\breduced cohomology\b", "nonstandard reduced-cohomology label"),
    (
        r"\bis (?:an? )?(?:compressed|efficient) representation\b",
        "representation-efficiency claim",
    ),
    (r"full Hessian", "derivative overclaim"),
    (r"third derivative", "derivative overclaim"),
)


class DocumentationError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise DocumentationError(message)


def expect_string(value: object, message: str) -> str:
    if not isinstance(value, str):
        raise DocumentationError(message)
    return value


def expect_string_list(value: object, message: str) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise DocumentationError(message)
    return value


def ordered_sections(readme: str) -> None:
    positions = [readme.find(section) for section in SECTIONS]
    require(
        all(position >= 0 for position in positions),
        "README is missing a required section",
    )
    require(positions == sorted(positions), "README sections are out of release order")
    headings = re.findall(r"(?m)^#{1,2} .+$", readme)
    require(
        tuple(headings) == SECTIONS, "README contains an unexpected top-level section"
    )


def fenced_blocks(text: str, language: str) -> list[str]:
    return re.findall(rf"```{re.escape(language)}\n(.*?)```", text, flags=re.DOTALL)


def validate_claim_ledger(readme: str) -> None:
    match = re.search(
        r"<!-- CLAIM_LEDGER_START -->\n(.*?)<!-- CLAIM_LEDGER_END -->",
        readme,
        flags=re.DOTALL,
    )
    require(match is not None, "README claim ledger markers are missing")
    assert match is not None
    rows = [line for line in match.group(1).splitlines() if line.startswith("|")]
    require(len(rows) >= 5, "README claim ledger is unexpectedly short")
    header = [cell.strip() for cell in rows[0].strip("|").split("|")]
    require(
        header == ["Claim", "Theorem or artifact", "Status"],
        "claim ledger header is not canonical",
    )
    claims = rows[2:]
    parsed_claims = [
        tuple(cell.strip() for cell in line.strip("|").split("|")) for line in claims
    ]
    require(
        tuple(parsed_claims) == EXPECTED_CLAIM_LEDGER,
        "README claim ledger drifted from the canonical claim-evidence-status contract",
    )
    seen: set[str] = set()
    for line in claims:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        require(len(cells) == 3, f"malformed claim row: {line}")
        require(
            bool(cells[0]) and bool(cells[1]), f"empty claim or evidence cell: {line}"
        )
        status = cells[2].replace("**", "")
        require(status in STATUSES, f"invalid or combined claim status: {status}")
        require(cells[0] not in seen, f"duplicate claim row: {cells[0]}")
        seen.add(cells[0])
    used = {
        cells[2].replace("**", "")
        for cells in (
            [cell.strip() for cell in row.strip("|").split("|")] for row in claims
        )
    }
    require(used == STATUSES, "claim ledger must use all three evidence classes")


def machine_checked_ledger_declarations(readme: str) -> set[str]:
    match = re.search(
        r"<!-- CLAIM_LEDGER_START -->\n(.*?)<!-- CLAIM_LEDGER_END -->",
        readme,
        flags=re.DOTALL,
    )
    require(match is not None, "README claim ledger markers are missing")
    assert match is not None
    declarations: set[str] = set()
    for line in match.group(1).splitlines()[2:]:
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 3 or cells[2].replace("**", "") != "Machine-checked":
            continue
        names = re.findall(r"`([^`]+)`", cells[1])
        require(bool(names), f"machine-checked row has no theorem names: {line}")
        for name in names:
            require(
                re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]*", name) is not None,
                f"non-declaration token in machine-checked evidence: {name}",
            )
            declarations.add(f"RNT.V2.{name}")
    return declarations


def axiom_guard_dependencies() -> dict[str, frozenset[str]]:
    source = AXIOM_GUARDS.read_text(encoding="utf-8")
    active = re.findall(
        r"(?m)^#guard_msgs in #print axioms ([A-Za-z_][A-Za-z0-9_.]*)$",
        source,
    )
    require(
        source.count("#guard_msgs") == len(active),
        "axiom report contains a commented, malformed, or noncanonical guard",
    )
    pair_pattern = re.compile(
        r"(?m)^/-- info: '([A-Za-z_][A-Za-z0-9_.]*)' "
        r"(?:(?:depends on axioms: \[([^\]]+)\])|(does not depend on any axioms)) -/\n"
        r"#guard_msgs in #print axioms ([A-Za-z_][A-Za-z0-9_.]*)$"
    )
    pairs = pair_pattern.findall(source)
    require(
        len(pairs) == len(active),
        "axiom guards are not paired with exact expected messages",
    )
    require(
        len(active) == len(set(active)), "axiom report contains duplicate declarations"
    )

    dependencies: dict[str, frozenset[str]] = {}
    for expected_declaration, encoded, empty_phrase, active_declaration in pairs:
        require(
            expected_declaration == active_declaration,
            "axiom expected-message declaration differs from its active guard",
        )
        if empty_phrase:
            names = frozenset()
        else:
            normalized = re.sub(r"\s+", " ", encoded.strip())
            names = frozenset(normalized.split(", "))
        dependencies[active_declaration] = names

    ceiling = frozenset({"propext", "Classical.choice", "Quot.sound"})
    require(
        all(names <= ceiling for names in dependencies.values()),
        "axiom report contains a dependency outside the permitted ceiling",
    )
    union = frozenset().union(*dependencies.values())
    require(
        union == ceiling,
        "axiom dependency union is not the reported three-principle ceiling",
    )
    require(
        any(names == ceiling for names in dependencies.values()),
        "axiom report has no endpoint attaining the reported maximal ceiling",
    )
    require(
        dependencies.get("RNT.Algebra.BasisAlgebra.basis_cardinality")
        == frozenset({"propext", "Quot.sound"}),
        "internal carrier endpoint axiom dependencies drifted",
    )
    return dependencies


def validate_public_language() -> None:
    for path in PUBLIC_FILES:
        require(path.exists(), f"missing public document: {path.relative_to(ROOT)}")
        text = path.read_text(encoding="utf-8")
        for pattern, label in FORBIDDEN:
            require(
                re.search(pattern, text, flags=re.IGNORECASE) is None,
                f"{path.relative_to(ROOT)} contains {label}",
            )


def markdown_links(path: pathlib.Path) -> Iterable[str]:
    text = path.read_text(encoding="utf-8")
    yield from re.findall(r"!?(?:\[[^\]]*\])\(([^)]+)\)", text)


def validate_local_links(markdown_files: Sequence[pathlib.Path]) -> set[str]:
    external: set[str] = {BADGE_TARGET}
    for source in markdown_files:
        for raw_target in markdown_links(source):
            target = raw_target.strip().strip("<>").split()[0]
            if target.startswith("https://"):
                external.add(target)
                continue
            require(
                not target.startswith("http://"),
                f"insecure link in {source.name}: {target}",
            )
            if target.startswith("#"):
                local = ""
                fragment = target[1:]
            else:
                parts = target.split("#", 1)
                local = parts[0]
                fragment = parts[1] if len(parts) == 2 else ""
            resolved = source if not local else (source.parent / local).resolve()
            require(resolved.is_relative_to(ROOT), f"link escapes repository: {target}")
            require(resolved.exists(), f"broken local link in {source.name}: {target}")
            if fragment and resolved.suffix.lower() == ".md":
                headings = re.findall(
                    r"(?m)^#{1,6}\s+(.+?)\s*$",
                    resolved.read_text(encoding="utf-8"),
                )
                anchors = {
                    re.sub(r"[^a-z0-9 _-]", "", heading.casefold())
                    .strip()
                    .replace(" ", "-")
                    for heading in headings
                }
                require(
                    fragment.casefold() in anchors, f"broken Markdown anchor: {target}"
                )
    return external


def without_html_comments(text: str) -> str:
    """Remove invisible Markdown comments before checking public claims."""
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def without_code_blocks(text: str) -> str:
    """Exclude fenced and indented code from prose evidence extraction."""
    output: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    for line in text.splitlines(keepends=True):
        if fence_char is None:
            opener = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if opener:
                marker = opener.group(1)
                fence_char = marker[0]
                fence_length = len(marker)
                continue
            if re.match(r"^(?: {4}|\t)", line):
                continue
            output.append(line)
            continue
        closing = re.match(
            rf"^ {{0,3}}{re.escape(fence_char)}{{{fence_length},}}[ \t]*(?:\r?\n)?$",
            line,
        )
        if closing:
            fence_char = None
            fence_length = 0
    return "".join(output)


def normalized_claim_text(text: str) -> str:
    """Expose typographic and inline-HTML variants before claim scanning."""
    visible = unicodedata.normalize("NFKC", html.unescape(without_html_comments(text)))
    visible = "".join(
        character for character in visible if unicodedata.category(character) != "Cf"
    )
    visible = re.sub(r"<[^>]*>", "", visible)
    visible = visible.translate(
        str.maketrans(
            {
                "\u00a0": " ",
                "\u200b": "",
                "\u2010": "-",
                "\u2011": "-",
                "\u2012": "-",
                "\u2013": "-",
                "\u2014": "-",
                "\u2018": "'",
                "\u2019": "'",
            }
        )
    )
    return " ".join(visible.split())


def prior_art_section(text: str, heading: str) -> str:
    marker = f"## {heading}"
    require(marker in text, f"prior-art section missing: {marker}")
    tail = text.split(marker, 1)[1]
    return tail.split("\n## ", 1)[0]


def validate_prior_art_sources(visible: str) -> None:
    section = prior_art_section(visible, "Closest primary sources")
    facts: list[tuple[str, str, str, str]] = []
    source_row = re.compile(
        r"^\|\s*(.+?),\s+\[\*(.+?)\*\]\((https://[^)]+)\),\s*([^|]+?)\s*\|"
    )
    for line in section.splitlines():
        match = source_row.match(line)
        if match:
            facts.append(
                (
                    match.group(1).strip(),
                    match.group(2).strip(),
                    match.group(3).strip(),
                    match.group(4).strip(),
                )
            )
    require(
        tuple(facts) == EXPECTED_PRIOR_ART_SOURCES,
        "prior-art canonical source ledger drift",
    )


def validate_prior_art_anchors(visible: str) -> None:
    section = prior_art_section(visible, "Theorem-to-artifact binding")
    anchors = tuple(re.findall(r"(?m)^- `([A-Za-z_][A-Za-z0-9_']*)`[;.]$", section))
    require(
        anchors == EXPECTED_PRIOR_ART_ANCHORS,
        "prior-art theorem-to-artifact anchor set drift",
    )
    lean_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in sorted((ROOT / "RNT").rglob("*.lean"))
    )
    declared = set(
        re.findall(
            r"\b(?:theorem|lemma|def|abbrev|structure|inductive)\s+"
            r"([A-Za-z_][A-Za-z0-9_']*)",
            lean_text,
        )
    )
    public_surface = (ROOT / "RNTTest" / "PublicSurface.lean").read_text(
        encoding="utf-8"
    )
    for anchor in anchors:
        require(anchor in declared, f"prior-art Lean anchor is not declared: {anchor}")
        require(
            re.search(
                rf"(?m)^#check\s+RNT(?:\.[A-Za-z0-9_']+)*\.{re.escape(anchor)}$",
                public_surface,
            )
            is not None,
            f"prior-art Lean anchor is not on the checked public surface: {anchor}",
        )


def validate_prior_art() -> None:
    """Keep the scoped literature claim and its automatic downscope live."""
    require(PRIOR_ART.is_file(), "missing scoped prior-art ledger")
    require(
        hashlib.sha256(PRIOR_ART.read_bytes()).hexdigest() == EXPECTED_PRIOR_ART_SHA256,
        "prior-art canonical artifact digest drift",
    )
    visible = without_html_comments(PRIOR_ART.read_text(encoding="utf-8"))
    require(
        re.search(r"<\s*/?\s*[A-Za-z][^>]*>", visible) is None,
        "prior-art evidence ledger may not contain raw HTML",
    )
    visible = without_code_blocks(visible)
    normalized = normalized_claim_text(visible)
    required_headings = {
        "# Scoped prior-art map: star center-compliance reduction",
        "## Exact claim under review",
        "## Known ingredients versus project-specific conjunction",
        "## Closest primary sources",
        "## Dated query ledger",
        "## Backward and forward citation observations",
        "## Database and patent availability",
        "## Theorem-to-artifact binding",
        "## Automatic downscope rules",
        "## Admissible public wording",
    }
    headings = set(re.findall(r"(?m)^#{1,6} .+$", visible))
    require(required_headings <= headings, "prior-art section set drift")
    required = (
        "**Search date:** 2026-09-02",
        "**Claim status:** `Research frontier`",
        "not proof that no earlier result exists",
        "not a legal opinion on novelty",
        "The number 78 is not claimed to be minimal.",
        "full lifted operator",
        "full equilibrium",
        "not establish the all-\\(n\\) theorem",
        "MathSciNet",
        "zbMATH",
        "Scopus",
        "Web of Science",
        "not systematically searched through authenticated subscriptions.",
        "Google Patents",
        "Espacenet was not accessed",
        "subscription-database and patent-search gate must remain open",
        "If multiplication by the declared Schur-center perturbation does not preserve "
        "the radial pullback, retract the finite radial recurrence claim.",
        "While any subscription-database, patent, or independent external-review item "
        "remains open, retain status `Research frontier` and make no novelty, priority, "
        "patentability, or freedom-to-operate claim. Closing those items removes only "
        "this gate and does not itself establish any such conclusion.",
        "https://doi.org/10.5802/aif.2111",
        "https://doi.org/10.5802/aif.2312",
        "https://arxiv.org/abs/1011.1044",
        "https://doi.org/10.5802/alco.344",
        "https://doi.org/10.2307/3215235",
        "https://arxiv.org/abs/1102.2950",
        "https://isa-afp.org/entries/Hyperdual.html",
        "https://arxiv.org/abs/2603.04963",
    )
    for token in required:
        require(token in normalized, f"prior-art boundary/source missing: {token}")
    validate_prior_art_sources(visible)
    validate_prior_art_anchors(visible)
    forbidden_positive = (
        r"\b(?:world|globally)\s+(?:novel|first)\b",
        r"\b(?:rnt(?:-light)?|this(?: (?:work|project|result|theorem|construction))?|"
        r"our (?:work|project|result|theorem|construction)|we)\s+"
        r"(?:is|are|offers?|provides?|presents?|delivers?|establish(?:es|ed)?|proves?)\s+"
        r"(?:the )?(?:world's )?first\b",
        r"\bno (?:previous|prior|earlier) (?:publication|paper|work|result)\s+"
        r"(?:contains?|proves?|establishes?|presents?)\s+(?:this|the)\s+"
        r"(?:result|theorem|reduction|construction)\b",
        r"\b(?:rnt(?:-light)?|this (?:work|project|result|theorem)|lean)\s+"
        r"(?:proves?|establishes?|confirms?)\s+(?:global )?"
        r"(?:novelty|priority|patentability)\b",
        r"\b(?:novelty|priority|patentability)\s+(?:is|has been)\s+"
        r"(?:proved|established|confirmed)\b",
        r"\bpatent[- ]clear\b",
        r"\bfreedom to operate (?:is )?(?:established|confirmed)\b",
        r"\b(?:the )?(?:78[- ](?:coordinate|state)\s+)?"
        r"(?:reduction|construction|carrier|state space|radial (?:reduction|carrier|factorization))\s+"
        r"(?:is|has been (?:proved|shown))\s+(?:(?:provably|demonstrably|globally) )?"
        r"(?:minimal|optimal|irreducible)\b",
        r"\b(?:is|provides|achieves) (?:a )?78[- ]dimensional reduction of the full\b",
        r"\b(?:the )?full (?:lifted )?(?:physical )?"
        r"(?:operator|matrix|equilibrium|solution)\s+"
        r"(?:is|are|was|has been)\s+(?:globally )?"
        r"(?:local(?:ly)?[- ]flip[- ]?)?"
        r"(?:invariant|equivariant|reduced|compressed)\b",
        r"\b(?:the )?full (?:lifted )?(?:physical )?"
        r"(?:operator|matrix|equilibrium|solution)\s+commutes? with\s+"
        r"(?:every|all)\s+(?:local )?(?:x/y )?flips?\b",
        r"\b(?:every|all)\s+(?:local )?(?:x/y )?flips?\s+"
        r"(?:preserves?|fix(?:es)?|leaves invariant)\s+(?:the )?full\s+"
        r"(?:lifted )?(?:physical )?(?:operator|matrix|equilibrium|solution)\b",
        r"\b(?:the )?full (?:lifted )?(?:physical )?"
        r"(?:operator|matrix|equilibrium|solution)\s+admits?\s+"
        r"(?:local )?(?:x/y )?flips? as (?:exact )?symmetr(?:y|ies)\b",
        r"\blocal (?:x/y )?flips?\s+(?:are|form|define|provide)\s+"
        r"(?:exact )?symmetr(?:y|ies) of (?:the )?full (?:lifted )?"
        r"(?:physical )?(?:operator|matrix|equilibrium|solution)\b",
        r"\b(?:the )?full (?:lifted )?(?:physical )?"
        r"(?:system|operator|equilibrium|solution)\s+"
        r"(?:reduces|compresses|collapses)\s+(?:exactly )?(?:to )?"
        r"78(?:[- ]dimensional|\s+dimensions)\b",
        r"\b(?:the )?full (?:lifted )?(?:physical )?"
        r"(?:system|operator|equilibrium|solution)\s+can be\s+"
        r"(?:reduced|compressed|collapsed)\s+(?:exactly )?(?:to )?"
        r"78(?:[- ]dimensional|\s+dimensions)\b",
        r"\b(?:we|rnt(?:-light)?|this (?:work|project))\s+"
        r"(?:achieve|achieves|provide|provides|deliver|delivers)\s+"
        r"(?:an? )?78[- ]dimensional reduction of (?:the )?full\b",
        r"\b(?:a|the|our) (?:complete|comprehensive|exhaustive) patent search\s+"
        r"(?:found|identified|showed|shows|established|establishes|confirmed|confirms)\b",
        r"\b(?:we|the (?:authors|project|team))\s+(?:found|identified|located)\s+"
        r"no (?:relevant )?patents?\b",
        r"\b(?:we|the (?:authors|project|team))\s+"
        r"(?:completed|performed|conducted)\s+(?:an? )?"
        r"(?:complete|comprehensive|exhaustive) patent search\b",
        r"\ball (?:authenticated )?(?:subscription )?databases\s+"
        r"(?:were|have been)\s+(?:(?:fully|comprehensively)\s+)?"
        r"systematically searched\b",
        r"\b(?:we|the (?:authors|project|team))\s+"
        r"(?:systematically|comprehensively|exhaustively|fully)\s+searched\s+"
        r"(?:all|every)\s+(?:authenticated )?(?:subscription )?databases?\b",
        r"\b(?:all|every)\s+(?:authenticated )?(?:subscription )?databases?\s+"
        r"(?:has|have) been\s+(?:systematically|comprehensively|exhaustively|fully)\s+searched\b",
        r"\bsubscription[- ]database and patent[- ]search gate is complete\b",
    )
    for pattern in forbidden_positive:
        require(
            re.search(pattern, normalized, flags=re.IGNORECASE) is None,
            f"prior-art overclaim: {pattern}",
        )


def probe_url(url: str) -> None:
    probe = DOI_PROBE if url == DOI else url.split("#", 1)[0]
    last_error = "unknown error"
    for attempt in range(2):
        request = urllib.request.Request(
            probe,
            headers={"User-Agent": "RNT-LIGHT-doc-check/1.0"},
            method="GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                require(
                    response.status < 400,
                    f"external link returned {response.status}: {url}",
                )
                body = response.read() if url == DOI else response.read(1)
                if url == DOI:
                    record = json.loads(body.decode("utf-8"))["message"]
                    require(
                        str(record.get("DOI", "")).casefold() == "10.2514/6.2011-886",
                        "Crossref returned the wrong DOI record",
                    )
                    require(
                        str(record.get("URL", "")).casefold() == DOI.casefold(),
                        "Crossref URL mismatch",
                    )
                return
        except urllib.error.HTTPError as error:
            last_error = f"HTTP {error.code}"
        except urllib.error.URLError as error:
            last_error = str(error.reason)
        if attempt == 0:
            time.sleep(1)
    raise DocumentationError(f"external link failed ({last_error}): {url}")


def compile_readme_example(readme: str) -> None:
    blocks = fenced_blocks(readme, "lean")
    require(len(blocks) == 1, "README must contain exactly one Lean block")
    extracted = blocks[0].rstrip() + "\n"
    require(
        EXAMPLES.read_text(encoding="utf-8") == extracted,
        "README Lean block is not synchronized",
    )
    require(
        all(token not in extracted for token in ("--", "/-", "-/", '"')),
        "README Lean block must not contain comments or strings",
    )
    code_lines = [line.strip() for line in extracted.splitlines() if line.strip()]
    require(
        code_lines[0] == "import RNT",
        "README Lean block must import the canonical public root",
    )
    checked_declarations: list[str] = []
    for line in code_lines[1:]:
        match = re.fullmatch(r"#check\s+([A-Za-z_][A-Za-z0-9_.]*)", line)
        require(match is not None, f"noncanonical README Lean line: {line}")
        assert match is not None
        checked_declarations.append(match.group(1))
    require(
        len(checked_declarations) == len(set(checked_declarations)),
        "README Lean block contains duplicate #check declarations",
    )
    ledger_kernel_declarations = machine_checked_ledger_declarations(readme)
    ledger_public_declarations = {
        declaration.replace("RNT.V2.", "RNT.", 1)
        for declaration in ledger_kernel_declarations
    }
    required_declarations = {
        "RNT.finrank_responseAlgebra",
        "RNT.presentationAlgEquiv",
        "RNT.responseIdeal_sq_ne_bot",
        "RNT.responseIdeal_pow_three_eq_bot",
        "RNT.residueEquiv",
        "RNT.cotangent_finrank",
        "RNT.responseDegree_theta",
        "RNT.rntWeight_theta",
        "RNT.weightHomology_zero_finrank",
        "RNT.weightHomology_one_finrank",
        "RNT.weightHomology_two_finrank",
        "RNT.weightHomology_three_finrank",
        "RNT.ordinaryH_three_finrank",
        "RNT.chosenH3_finrank",
        "RNT.matrix_perturbed_inverse_formula_two_sided",
        "RNT.fullCanary_linear_inverse_fails",
        "RNT.Jet2",
        "RNT.polynomial_aeval_taylor_order_two",
        "RNT.responseTensorPower_finrank",
        "RNT.starClosedCoefficient_three_table",
        "RNT.AlgebraLift",
        "RNT.Oracle.base_equation",
        "RNT.Oracle.first_B0_equation",
        "RNT.Oracle.first_B1_equation",
        "RNT.Oracle.first_B2_equation",
        "RNT.Oracle.mixed_B0_B1_equation",
        "RNT.Oracle.mixed_B0_B2_equation",
        "RNT.Oracle.mixed_B1_B2_equation",
        "RNT.Oracle.x0_unique",
        "RNT.Oracle.xB0_unique",
        "RNT.Oracle.xB1_unique",
        "RNT.Oracle.xB2_unique",
        "RNT.Oracle.xB0B1_unique",
        "RNT.Oracle.xB0B2_unique",
        "RNT.Oracle.xB1B2_unique",
        "RNT.Oracle.exactResponseStep_fixed",
        "RNT.Oracle.exactResponseStep_ne_self",
        "RNT.Oracle.exactResponseFlow_iterate",
        "RNT.Oracle.exactResponseFlow_fixed",
        "RNT.Oracle.exactResponseEnergy_step",
        "RNT.Oracle.exactResponseFlow_tendsto",
        "RNT.exactResponseCarrierSystem",
        "RNT.oneFactorCascade_eq_zero",
    }
    required_declarations.update(ledger_public_declarations)
    for declaration in sorted(required_declarations):
        require(
            declaration in checked_declarations,
            f"README Lean block omits {declaration}",
        )
    guarded_declarations = set(axiom_guard_dependencies())
    require(
        ledger_kernel_declarations <= guarded_declarations,
        "machine-checked ledger declarations lack pinned axiom guards: "
        + ", ".join(sorted(ledger_kernel_declarations - guarded_declarations)),
    )
    environment = os.environ.copy()
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    with tempfile.NamedTemporaryFile(
        "w", suffix=".lean", encoding="utf-8"
    ) as temporary:
        temporary.write(extracted)
        temporary.flush()
        subprocess.run(
            ["lake", "env", "lean", "-DwarningAsError=true", temporary.name],
            cwd=ROOT,
            env=environment,
            check=True,
        )


def validate_reproduction_entrypoint(readme: str) -> None:
    blocks = fenced_blocks(readme, "bash")
    setup = (
        "python3 -m venv .venv\n"
        ".venv/bin/python -m pip install -r requirements-lint.txt\n"
        ".venv/bin/python scripts/bootstrap_lint_tools.py"
    )
    require(
        blocks
        == [
            REPRODUCTION_COMMAND + "\n",
            setup + "\n",
            REPRODUCTION_COMMAND + "\n",
        ],
        "README setup and reproduction commands are not canonical",
    )
    completed = subprocess.run(
        [sys.executable, "scripts/reproduce.py", "--show-plan"],
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    )
    expected = [
        "lake check-test",
        "lake check-lint",
        "lake build",
        "lake build check_all",
        "lake test",
        "lake lint",
        ".venv/bin/python scripts/check_static_analysis.py",
        ".venv/bin/python -m unittest discover -s tests/reference",
        ".venv/bin/python scripts/check_lean_surface.py",
        ".venv/bin/python scripts/check_provenance.py",
        ".venv/bin/python scripts/generate_stats.py --check",
        ".venv/bin/python scripts/check_docs.py",
    ]
    actual = [
        re.sub(r"^\d+\.\s+", "", line) for line in completed.stdout.splitlines() if line
    ]
    require(
        actual == expected, "reproduction command plan is incomplete or out of order"
    )


def parse_markdown_table(section: str) -> list[list[str]]:
    return [
        [cell.strip() for cell in line.strip("|").split("|")]
        for line in section.splitlines()
        if line.startswith("|")
    ]


def validate_technical_structure(technical: str) -> None:
    multiplication = re.search(
        r"### Full multiplication table\n(.*?)(?=\n#{2,3} )",
        technical,
        flags=re.DOTALL,
    )
    require(
        multiplication is not None, "Technical Note multiplication table is missing"
    )
    assert multiplication is not None
    rows = parse_markdown_table(multiplication.group(1))
    labels = ["1", "e1", "e2", "t", "e12", "e1t", "e2t"]
    require(
        len(rows) == 9,
        "multiplication table must have a header, separator, and seven rows",
    )
    require(rows[0] == ["·", *labels], "multiplication table header is malformed")
    require(
        [row[0] for row in rows[2:]] == labels,
        "multiplication table row labels are malformed",
    )
    require(all(len(row) == 8 for row in rows), "multiplication table must be 7 by 7")
    expected_products = [
        ["1", "e1", "e2", "t", "e12", "e1t", "e2t"],
        ["e1", "0", "e12", "e1t", "0", "0", "0"],
        ["e2", "e12", "0", "e2t", "0", "0", "0"],
        ["t", "e1t", "e2t", "0", "0", "0", "0"],
        ["e12", "0", "0", "0", "0", "0", "0"],
        ["e1t", "0", "0", "0", "0", "0", "0"],
        ["e2t", "0", "0", "0", "0", "0", "0"],
    ]
    require(
        [row[1:] for row in rows[2:]] == expected_products,
        "multiplication table disagrees with the seven-coordinate algebra",
    )

    for token in (
        "1e-12",
        "1e-9",
        "1e-4",
        "omega = 1/4",
        "1e-10",
        "512",
        "1e-8",
        "[3,5]",
        "1e-5",
        "100 machine epsilons",
        "greater than 1e-3",
        "at least 1e6",
    ):
        require(
            token in technical, f"Technical Note omits acceptance threshold {token}"
        )


def validate_research_table(frontier: str) -> None:
    rows = parse_markdown_table(frontier)
    require(len(rows) >= 10, "Research Program table is missing rows")
    require(
        rows[0]
        == ["Domain", "Research question", "Required bridge", "Promotion criterion"],
        "Research Program table header is malformed",
    )
    domain_rows = rows[2:10]
    expected = [
        "PDE",
        "Optimization",
        "Graph",
        "Quantum",
        "Lattice",
        "Action",
        "Cascade",
        "Synthesis",
    ]
    require(
        [row[0] for row in domain_rows] == expected,
        "Research Program domains are incomplete or reordered",
    )
    require(
        all(len(row) == 4 and all(row) for row in domain_rows),
        "Research Program contains an empty contract",
    )


def maximum_hex(values: Iterable[str]) -> str:
    return max(values, key=float.fromhex)


def minimum_hex(values: Iterable[str]) -> str:
    return min(values, key=float.fromhex)


def payload_observation_signature(payload: dict[str, object]) -> dict[str, object]:
    direct = payload["direct_algebra_thomas"]
    tangent = payload["tangent_baseline"]
    finite = payload["finite_differences"]
    richardson = payload["richardson"]
    stability = payload["stability_certificate"]
    controls = payload["negative_controls"]
    ratios = payload["negative_control_ratios"]
    assert isinstance(direct, dict)
    assert isinstance(tangent, dict)
    assert isinstance(finite, dict)
    assert isinstance(richardson, dict)
    assert isinstance(stability, dict)
    assert isinstance(controls, dict)
    assert isinstance(ratios, dict)

    residuals = direct["residuals"]
    agreement = direct["agreement_to_tangent"]
    norms = tangent["component_inf_norms"]
    assert (
        isinstance(residuals, dict)
        and isinstance(agreement, dict)
        and isinstance(norms, dict)
    )
    fd_records = [
        record
        for section in (finite["first"], finite["mixed"])
        for record in section.values()
    ]
    rich_agreement = richardson["agreement_to_direct"]
    rich_energy = richardson["base_physical_energy"]
    omitted = controls["omitted_mixed_order_equation_residuals"]
    omitted_ratios = ratios["omitted_to_correct_mixed_residual"]
    assert isinstance(rich_agreement, dict) and isinstance(rich_energy, dict)
    assert isinstance(omitted, dict) and isinstance(omitted_ratios, dict)
    mixed_order = ("eps1eps2", "eps1theta", "eps2theta")
    response_order = ("eps1", "eps2", "theta", *mixed_order)

    return {
        "base_lambda_min": stability["base_lambda_min"],
        "base_richardson_contraction": richardson["base_spectral_contraction_factor"],
        "fd_cube_weyl_lower_bound": stability["fd_parameter_cube_weyl_lower_bound"],
        "finite_difference_min_consecutive_run": min(
            int(record["longest_consecutive_second_order_run"]) for record in fd_records
        ),
        "max_direct_tangent_agreement": maximum_hex(agreement.values()),
        "max_normalized_coefficient_residual": maximum_hex(
            record["equation_scaled_inf"] for record in residuals.values()
        ),
        "max_richardson_direct_agreement": maximum_hex(rich_agreement.values()),
        "min_omitted_to_correct_ratio": minimum_hex(omitted_ratios.values()),
        "min_six_response_norm": minimum_hex(norms[name] for name in response_order),
        "omitted_order_residuals": [omitted[name] for name in mixed_order],
        "physical_energy_max_positive_step_in_machine_eps": rich_energy[
            "max_positive_step_in_machine_eps"
        ],
        "richardson_iterations": int(richardson["iterations"]),
        "richardson_residual": richardson["final_component_residual"],
        "worst_channel_best_fd_relative_error": maximum_hex(
            record["min_relative_error"] for record in fd_records
        ),
    }


def artifact_observation_signature(observation: dict[str, object]) -> dict[str, object]:
    observed = observation["observed"]
    assert isinstance(observed, dict)
    signature: dict[str, object] = {}
    for key, value in observed.items():
        if isinstance(value, dict):
            signature[key] = value["hex"]
        elif isinstance(value, list):
            signature[key] = [item["hex"] for item in value]
        else:
            signature[key] = value
    return signature


def markdown_scientific(decimal: str) -> str:
    if "e" not in decimal.lower():
        return f"${decimal}$"
    mantissa, exponent = re.split(r"[eE]", decimal)
    return f"${mantissa}\\times10^{{{int(exponent)}}}$"


def english_count(value: int) -> str:
    words = {1: "one", 7: "seven"}
    require(value in words, f"public route count has no canonical word: {value}")
    return words[value]


def validate_observation_artifact(technical: str, readme: str) -> None:
    observation = json.loads(OBSERVATION.read_text(encoding="utf-8"))
    require(
        set(observation)
        == {"schema", "source_report", "observed", "operation_counters"},
        "observation artifact is not a closed top-level object",
    )
    require(
        observation.get("schema") == "rnt-light.response-jet-observation.v1",
        "observation artifact has the wrong schema",
    )
    source = observation["source_report"]
    require(isinstance(source, dict), "observation provenance is malformed")
    require(
        set(source)
        == {
            "captured_canonical_payload_sha256",
            "lake_manifest_sha256",
            "platform",
            "python_implementation",
            "python_version",
            "runner_sha256",
            "schema_sha256",
        },
        "observation provenance has missing or extra fields",
    )
    sha256_fields = (
        "captured_canonical_payload_sha256",
        "lake_manifest_sha256",
        "runner_sha256",
        "schema_sha256",
    )
    for field in sha256_fields:
        require(
            isinstance(source.get(field), str)
            and re.fullmatch(r"[0-9a-f]{64}", source[field]) is not None,
            f"observation provenance has malformed {field}",
        )
    for field, expected in CAPTURED_RUNTIME.items():
        require(
            source.get(field) == expected, f"observation artifact has altered {field}"
        )
        require(expected in technical, f"Technical Note omits captured {field}")
    require(
        source.get("captured_canonical_payload_sha256")
        == CAPTURED_CANONICAL_PAYLOAD_SHA256,
        "observation artifact has altered captured canonical-payload digest",
    )
    require(
        CAPTURED_CANONICAL_PAYLOAD_SHA256 in technical,
        "Technical Note omits captured canonical-payload digest",
    )
    bindings = {
        "runner_sha256": ROOT / "benchmarks" / "response_jet_reference.py",
        "schema_sha256": ROOT
        / "benchmarks"
        / "schema"
        / "response-jet-benchmark-v1.schema.json",
        "lake_manifest_sha256": ROOT / "lake-manifest.json",
    }
    for field, path in bindings.items():
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        require(source.get(field) == actual, f"observation artifact has stale {field}")

    observed = observation["observed"]
    assert isinstance(observed, dict)
    expected_observed = {
        "base_lambda_min",
        "base_richardson_contraction",
        "fd_cube_weyl_lower_bound",
        "finite_difference_min_consecutive_run",
        "max_direct_tangent_agreement",
        "max_normalized_coefficient_residual",
        "max_richardson_direct_agreement",
        "min_omitted_to_correct_ratio",
        "min_six_response_norm",
        "omitted_order_residuals",
        "physical_energy_max_positive_step_in_machine_eps",
        "richardson_iterations",
        "richardson_residual",
        "worst_channel_best_fd_relative_error",
    }
    require(set(observed) == expected_observed, "observation metric set is incomplete")
    for value in observed.values():
        if isinstance(value, dict):
            require(set(value) == {"decimal", "hex"}, "observed scalar is malformed")
            decoded = float.fromhex(value["hex"])
            require(math.isfinite(decoded), "observation contains a non-finite float")
            require(
                float(value["decimal"]).hex() == value["hex"],
                "decimal and hex observation disagree",
            )
            require(
                value["decimal"] in technical,
                f"Technical Note omits observed value {value['decimal']}",
            )
        elif isinstance(value, list):
            for item in value:
                require(
                    set(item) == {"decimal", "hex"}, "observed vector item is malformed"
                )
                decoded = float.fromhex(item["hex"])
                require(
                    math.isfinite(decoded), "observation contains a non-finite float"
                )
                require(
                    float(item["decimal"]).hex() == item["hex"],
                    "decimal and hex observation disagree",
                )
                require(
                    item["decimal"] in technical,
                    f"Technical Note omits observed value {item['decimal']}",
                )
        else:
            require(
                isinstance(value, int) and not isinstance(value, bool),
                "observed discrete value is malformed",
            )

    technical_lines = set(technical.splitlines())
    require(
        "| Gate | Threshold | Observed worst case |" in technical_lines,
        "Technical acceptance-table header drifted",
    )
    technical_rows = (
        "| Normalized coefficient residual | at most `1e-12` | "
        f"`{observed['max_normalized_coefficient_residual']['decimal']}` |",
        "| Algebra/tangent scaled agreement | at most `1e-9` | "
        f"`{observed['max_direct_tangent_agreement']['decimal']}` |",
        "| Six response-channel norms | at least `1e-4` | "
        f"`{observed['min_six_response_norm']['decimal']}` |",
        "| Consecutive finite-difference ratios in `[3,5]` | at least 3 | "
        f"at least {observed['finite_difference_min_consecutive_run']} |",
        "| Best relative finite-difference error per channel | at most `1e-5` | "
        f"worst channel `{observed['worst_channel_best_fd_relative_error']['decimal']}` |",
        "| Richardson iterations | at most 512 | "
        f"{observed['richardson_iterations']} |",
        "| Richardson normalized residual | at most `1e-10` | "
        f"`{observed['richardson_residual']['decimal']}` |",
        "| Richardson/direct scaled agreement | at most `1e-8` | "
        f"`{observed['max_richardson_direct_agreement']['decimal']}` |",
        "| Positive physical base-energy step | at most `100 machine epsilons` | "
        f"`{observed['physical_energy_max_positive_step_in_machine_eps']['decimal']}` |",
    )
    for row in technical_rows:
        require(
            row in technical_lines,
            f"Technical Note observation row is not artifact-bound: {row}",
        )

    normalized_technical = " ".join(technical.split())
    require(
        "Values below are observations from the provenance-bound binary64 run. "
        "Thresholds, not the decimal observations, define acceptance."
        in normalized_technical,
        "Technical acceptance semantics drifted",
    )
    provenance_contract = (
        "The decimal observations above were captured with implementation "
        f"`{CAPTURED_RUNTIME['python_implementation']}`, version "
        f"`{CAPTURED_RUNTIME['python_version']}`, and exact platform identifier "
        f"`{CAPTURED_RUNTIME['platform']}`. The captured unsigned canonical-payload "
        f"SHA-256 is `{CAPTURED_CANONICAL_PAYLOAD_SHA256}`. Those four values are "
        "fixed independently in the documentation checker; the artifact cannot weaken "
        "verification by relabelling its own runtime."
    )
    require(
        provenance_contract in normalized_technical,
        "Technical capture provenance drifted",
    )
    technical_metric_contracts = (
        r"$$ \frac{\lVert\mathrm{LHS}-\mathrm{RHS}\rVert_\infty} "
        r"{\max(10^{-300},\sum_j\lVert\text{equation term}_j\rVert_\infty)}. $$",
        r"Route and iterative agreement use "
        r"$\lVert x-y\rVert_\infty/\max(1,\lVert y\rVert_\infty)$; finite-difference "
        r"relative error uses "
        r"$\lVert x_h-y\rVert_\infty/\max(10^{-300},\lVert y\rVert_\infty)$.",
        r"The nonvacuity gate applies $\lVert\cdot\rVert_\infty$ to each of the six "
        r"tangent response channels.",
        r"The monitored physical quantity is only the scalar/base coordinate, "
        r"$E(x)=\tfrac12x^T A_0x-b^Tx$.",
        r"$$ \max_k\frac{\max(0,E_{k+1}-E_k)} "
        r"{\epsilon_{\mathrm{mach}}\max(1,|E_k|,|E_{k+1}|)}. $$",
    )
    for contract in technical_metric_contracts:
        require(
            contract in normalized_technical,
            f"Technical metric contract drifted: {contract}",
        )
    stability_claims = (
        f"$\\lambda_{{\\min}}(A_0)={observed['base_lambda_min']['decimal']}$",
        "a finite-difference-cube Weyl lower bound of "
        f"`{observed['fd_cube_weyl_lower_bound']['decimal']}`",
        "a base Richardson contraction factor of "
        f"`{observed['base_richardson_contraction']['decimal']}`",
    )
    for claim in stability_claims:
        require(
            claim in normalized_technical,
            f"Technical stability claim is not artifact-bound: {claim}",
        )

    omitted_decimals = [item["decimal"] for item in observed["omitted_order_residuals"]]
    omitted_claim = (
        f"residuals `{omitted_decimals[0]}`, `{omitted_decimals[1]}`, and "
        f"`{omitted_decimals[2]}`. Each is greater than 1e-3, and the smallest "
        "wrong/correct ratio is "
        f"`{observed['min_omitted_to_correct_ratio']['decimal']}`, which is at least 1e6."
    )
    require(
        omitted_claim in normalized_technical,
        "Technical negative-control observations are not artifact-bound",
    )

    normalized_readme = " ".join(readme.split())
    evidence_ceiling_contracts = (
        (
            normalized_readme,
            "The independent 64-site diffusion-chain demonstrator computes seven response "
            "channels by an algebra-valued Thomas solve and a base-factorization/tangent "
            "route. It establishes correctness for one fixed stable system; it is not a "
            "runtime comparison.",
            "README",
        ),
        (
            normalized_technical,
            "The release demonstrates exact algebra, coefficient identities, finite response "
            "carriers, a certified four-site oracle, reproducible sensitivities for one "
            "fixed 64-site system, and a theorem-linked executable star observable. The "
            "star artifact records a large dense/compressed time ratio for one fixed host "
            "and named system, while explicitly rejecting the 10000-fold claim against its "
            "fastest structured baseline. The release does not establish a broad "
            "model-class theorem, state-dependent categorical observables, physical "
            "dissipation of the full response state, or universal performance.",
            "Technical Note",
        ),
    )
    for document, contract, label in evidence_ceiling_contracts:
        require(contract in document, f"{label} fixed-example evidence ceiling drifted")
    counters = observation["operation_counters"]
    assert isinstance(counters, dict)
    require(
        set(counters) == {"direct", "tangent", "finite_difference", "richardson"},
        "observation counter scopes are incomplete",
    )
    counter_section_patterns = {
        "direct": r"\*\*Algebra Thomas counters\*\*(.*?)(?=\n\n\*\*Tangent counters\*\*)",
        "tangent": r"\*\*Tangent counters\*\*(.*?)(?=\n\n\*\*Finite-difference counters\*\*)",
        "finite_difference": r"\*\*Finite-difference counters\*\*(.*?)(?=\n\n\*\*Richardson operation counters\*\*)",
        "richardson": r"\*\*Richardson operation counters\*\*(.*?)(?=\n\nExecutable anchors:)",
    }
    for scope, counter_map in counters.items():
        section_match = re.search(
            counter_section_patterns[scope], technical, flags=re.DOTALL
        )
        require(
            section_match is not None, f"Technical Note omits {scope} counter scope"
        )
        assert section_match is not None
        section = section_match.group(1)
        parsed_pairs = re.findall(r"\b([a-z][a-z0-9_]*)=(\d+)\b", section)
        require(
            len(parsed_pairs) == len({name for name, _ in parsed_pairs}),
            f"Technical Note duplicates a {scope} counter",
        )
        parsed_counters = {name: int(value) for name, value in parsed_pairs}
        require(
            parsed_counters == counter_map,
            f"Technical Note {scope} counter map is not artifact-bound",
        )

    completed = subprocess.run(
        [sys.executable, "benchmarks/response_jet_reference.py"],
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    payload = json.loads(completed.stdout)
    require(
        payload.get("all_passed") is True, "current executable validation did not pass"
    )
    current_counters = {
        "direct": payload["direct_algebra_thomas"]["operation_counters"],
        "tangent": payload["tangent_baseline"]["operation_counters"],
        "finite_difference": payload["finite_difference_operation_counters"],
        "richardson": payload["richardson_operation_counters"],
    }
    require(current_counters == counters, "operation counters drifted")

    expected_counter_scopes = {
        "direct": "Thomas solve kernel; deterministic system assembly and diagnostics excluded",
        "tangent": "one base factorization, seven RHS solves, and tangent RHS assembly",
        "finite_difference": (
            "parameter factorization/solve arithmetic plus one fd_vector_combinations "
            "event per estimate; arithmetic inside vector combinations and diagnostics excluded"
        ),
        "richardson": "algebra matvec/update kernel; residual and energy diagnostics excluded",
    }
    fresh_counter_scopes = {
        "direct": payload["direct_algebra_thomas"]["counter_scope"],
        "tangent": payload["tangent_baseline"]["counter_scope"],
        "finite_difference": payload["finite_difference_counter_scope"],
        "richardson": payload["richardson_counter_scope"],
    }
    for scope, expected_scope in expected_counter_scopes.items():
        require(
            fresh_counter_scopes[scope] == expected_scope,
            f"fresh {scope} counter scope drifted",
        )
        section_match = re.search(
            counter_section_patterns[scope], technical, flags=re.DOTALL
        )
        require(
            section_match is not None, f"Technical Note omits {scope} counter scope"
        )
        assert section_match is not None
        require(
            f"`{expected_scope}`" in " ".join(section_match.group(1).split()),
            f"Technical Note {scope} counter semantics are not payload-bound",
        )

    richardson_payload = payload["richardson"]
    require(
        isinstance(richardson_payload, dict), "fresh Richardson report is malformed"
    )
    physical_energy = richardson_payload["base_physical_energy"]
    require(
        isinstance(physical_energy, dict)
        and physical_energy["definition"] == "0.5*x^T*A0*x-b^T*x",
        "fresh physical-energy definition drifted",
    )

    controls = payload["negative_controls"]
    control_ratios = payload["negative_control_ratios"]
    gates = payload["acceptance_gates"]
    require(
        isinstance(controls, dict)
        and isinstance(control_ratios, dict)
        and isinstance(gates, dict),
        "fresh negative-control contract is malformed",
    )
    full_canary = controls["full_canary"]
    require(isinstance(full_canary, dict), "fresh full canary is malformed")
    zero7 = [float(0.0).hex()] * 7
    require(
        full_canary["s_squared"]
        == [float(value).hex() for value in (0, 0, 0, 0, 2, 2, 2)]
        and full_canary["s_cubed"] == zero7,
        "fresh full-canary powers drifted",
    )
    require(
        full_canary["linear_inverse_residual_inf"] == float(2.0).hex()
        and full_canary["quadratic_inverse_residual_inf"] == float(0.0).hex(),
        "fresh inverse canary residuals drifted",
    )
    require(
        control_ratios["linear_to_quadratic_inverse_residual"] is None
        and control_ratios["quadratic_inverse_residual_is_exact_zero"] is True,
        "fresh inverse residual-ratio semantics drifted",
    )
    require(
        controls["theta_zero_divisor_detected"] is True,
        "fresh theta zero-divisor canary failed",
    )
    power_sums = controls["power_sums_eps1_eps2"]
    require(
        isinstance(power_sums, dict)
        and all(power_sums[str(degree)] == zero7 for degree in range(3, 6)),
        "fresh one-factor cascade samples drifted",
    )
    nilpotent_flow = controls["nilpotent_only_flow"]
    require(
        isinstance(nilpotent_flow, dict),
        "fresh nilpotent-only flow canary is malformed",
    )
    require(
        nilpotent_flow["scalar_part_t0"] == float(1.0).hex()
        and nilpotent_flow["scalar_part_t16"] == float(1.0).hex()
        and nilpotent_flow["unit_step_increment_norm_t0_t1"] == float(1.0).hex()
        and nilpotent_flow["unit_step_increment_norm_t1_t2"] == float(1.0).hex(),
        "fresh nilpotent-only flow was incorrectly accepted as contracting",
    )
    required_canary_gates = {
        "s_squared_exact_and_s_cubed_zero",
        "quadratic_inverse_canary_exact_le_1e-15",
        "linear_inverse_negative_control_gt_0_1",
        "linear_inverse_is_1e6_worse_than_quadratic",
        "theta_zero_divisor_canary",
        "power_sum_samples_zero_for_degrees_3_through_5",
        "omitted_mixed_orders_are_rejected_gt_1e-3",
        "omitted_mixed_orders_are_1e6_worse",
        "nilpotent_only_flow_does_not_contract",
    }
    require(
        all(gates.get(name) is True for name in required_canary_gates),
        "fresh mandatory canary gate failed",
    )

    technical_canary_claims = (
        "With $s=e_1+e_2+t$, the exact coordinates are $s^2=[0,0,0,0,2,2,2]$ and $s^3=0$.",
        "The incorrect linear inverse has residual 2 and exceeds its absolute rejection threshold; "
        "the quadratic inverse has exact zero residual, so no finite residual ratio is reported.",
        "`theta` is detected as nonzero and square-zero.",
        "A nilpotent-only evolution keeps scalar part 1 and equal unit-step increments, so it is not "
        "accepted as contracting.",
        "Executable cascade samples vanish for degrees 3 through 5; Lean proves the result for every "
        "degree at least 3.",
    )
    for claim in technical_canary_claims:
        require(
            claim in normalized_technical,
            f"Technical canary claim is not evidence-bound: {claim}",
        )

    input_data = payload["input"]
    require(
        isinstance(input_data, dict), "fresh executable input contract is malformed"
    )
    n = input_data["n"]
    require(
        isinstance(n, int) and not isinstance(n, bool),
        "fresh executable size is malformed",
    )
    require(n == 64, "fresh executable size drifted from the public fixed protocol")
    base_match = re.fullmatch(
        r"tridiagonal\(lower=(-?\d+),diagonal=(-?\d+),upper=(-?\d+)\)",
        input_data["base_operator"],
    )
    require(base_match is not None, "fresh executable base operator is noncanonical")
    assert base_match is not None
    lower, diagonal, upper = base_match.groups()
    require(
        (lower, diagonal, upper) == ("-1", "3", "-1"),
        "fresh executable base operator drifted from the public fixed protocol",
    )
    require(
        input_data["rhs"] == "b[i]=1+(i+1)/(n+1), i=0..n-1",
        "fresh executable RHS contract is noncanonical",
    )
    perturbations = input_data["edge_perturbations"]
    require(
        isinstance(perturbations, list) and len(perturbations) == 3,
        "fresh edge contract is malformed",
    )
    zero_based_edges = [item["zero_based_edge"] for item in perturbations]
    one_based_nodes = [item["one_based_nodes"] for item in perturbations]
    coordinates = [item["coordinate"] for item in perturbations]
    require(
        all(
            isinstance(edge, int) and not isinstance(edge, bool)
            for edge in zero_based_edges
        ),
        "fresh zero-based edge contract is malformed",
    )
    require(
        all(
            isinstance(nodes, list)
            and len(nodes) == 2
            and all(
                isinstance(node, int) and not isinstance(node, bool) for node in nodes
            )
            for nodes in one_based_nodes
        ),
        "fresh one-based node contract is malformed",
    )
    require(
        coordinates == ["eps1", "eps2", "theta"]
        and zero_based_edges == [31, 32, 33]
        and one_based_nodes == [[32, 33], [33, 34], [34, 35]],
        "fresh perturbations drifted from the public fixed adjacent-edge protocol",
    )
    require(
        input_data["omega"] == float(0.25).hex(),
        "fresh Richardson parameter drifted from the public fixed protocol",
    )
    require(
        input_data["finite_difference_h"]
        == [float(2.0 ** (-k)).hex() for k in range(4, 11)],
        "fresh finite-difference schedule drifted from the public fixed protocol",
    )

    technical_route_claims = (
        "The direct path performs "
        f"{english_count(current_counters['direct']['rhs_solves'])} packed algebra-valued Thomas solve.",
        "The comparison path performs "
        f"{english_count(current_counters['tangent']['factorizations'])} real factorization and "
        f"{english_count(current_counters['tangent']['rhs_solves'])} right-hand-side solves.",
    )
    for claim in technical_route_claims:
        require(
            claim in normalized_technical,
            f"Technical route claim is not executable-bound: {claim}",
        )

    node_pairs = ", ".join(f"({nodes[0]},{nodes[1]})" for nodes in one_based_nodes)
    technical_protocol_rows = (
        f"| Sites | {n} |",
        "| Base operator | "
        f"`tridiagonal(lower={lower}, diagonal={diagonal}, upper={upper})` |",
        f"| Load | `b[i] = 1 + (i+1)/{n + 1}`, zero-based `i` |",
        f"| Edge perturbations | zero-based edges {', '.join(map(str, zero_based_edges))} |",
        f"| One-based node pairs | {node_pairs} |",
        "| Richardson parameter | `omega = 1/4` |",
        "| Finite-difference steps | `2^-4` through `2^-10` |",
    )
    for row in technical_protocol_rows:
        require(
            row in technical_lines,
            f"Technical protocol row is not executable-bound: {row}",
        )

    current_signature = payload_observation_signature(payload)
    captured_signature = artifact_observation_signature(observation)
    for key, captured in captured_signature.items():
        current = current_signature[key]
        if isinstance(captured, list):
            current_values = expect_string_list(
                current, f"current observation vector is malformed: {key}"
            )
            captured_values = expect_string_list(
                captured, f"captured observation vector is malformed: {key}"
            )
            require(
                len(current_values) == len(captured_values),
                f"observation vector length drifted: {key}",
            )
            require(
                all(
                    math.isclose(
                        float.fromhex(now),
                        float.fromhex(old),
                        rel_tol=1e-12,
                        abs_tol=1e-30,
                    )
                    for now, old in zip(current_values, captured_values, strict=True)
                ),
                f"observation vector drifted beyond platform tolerance: {key}",
            )
        elif isinstance(captured, int):
            require(current == captured, f"discrete observation drifted: {key}")
        else:
            current_value = expect_string(
                current, f"current observation is malformed: {key}"
            )
            captured_value = expect_string(
                captured, f"captured observation is malformed: {key}"
            )
            require(
                math.isclose(
                    float.fromhex(current_value),
                    float.fromhex(captured_value),
                    rel_tol=1e-12,
                    abs_tol=1e-30,
                ),
                f"observation drifted beyond platform tolerance: {key}",
            )

    provenance = payload["provenance"]
    same_runtime = all(
        provenance[field] == expected for field, expected in CAPTURED_RUNTIME.items()
    )
    if same_runtime:
        require(
            payload_observation_signature(payload)
            == artifact_observation_signature(observation),
            "same-runtime numerical observation drifted",
        )
        require(
            payload["canonical_payload_sha256_before_digest_field"]
            == source["captured_canonical_payload_sha256"],
            "same-runtime canonical payload digest drifted",
        )


def binary64_from_bits(encoded: object) -> float:
    if not isinstance(encoded, str) or re.fullmatch(r"[0-9a-f]{16}", encoded) is None:
        raise DocumentationError("star artifact contains malformed binary64 bits")
    return struct.unpack(">d", bytes.fromhex(encoded))[0]


def validate_star_observation_artifact(
    technical: str,
    provenance_note: str,
    readme: str,
) -> None:
    raw = STAR_OBSERVATION.read_bytes()
    require(
        hashlib.sha256(raw).hexdigest() == STAR_OBSERVATION_SHA256,
        "star observation artifact identity drifted",
    )
    payload = json.loads(raw)
    require(isinstance(payload, dict), "star observation artifact is not an object")
    try:
        from benchmarks.star.validate_star_artifact import validate_payload_semantics

        validate_payload_semantics(payload, verify_bootstrap=True)
    except Exception as error:
        raise DocumentationError(
            f"star observation semantic replay failed: {error}"
        ) from error

    require(
        payload.get("mode") == "full",
        "documentation is not bound to a full star artifact",
    )
    require(
        payload.get("all_passed") is True, "star artifact acceptance gates did not pass"
    )
    provenance = payload.get("provenance")
    require(isinstance(provenance, dict), "star artifact provenance is malformed")
    require(
        provenance.get("git_commit_at_execution") == STAR_SOURCE_COMMIT,
        "star source commit drifted",
    )
    require(
        provenance.get("git_tree_at_execution") == STAR_SOURCE_TREE,
        "star source tree drifted",
    )
    require(
        provenance.get("git_dirty_at_execution") is False,
        "star source execution was dirty",
    )

    runs = payload.get("correctness_runs")
    require(isinstance(runs, list) and len(runs) == 8, "star correctness sweep drifted")
    require(
        [run.get("n") for run in runs] == list(range(4, 12)), "star n sweep drifted"
    )
    n11 = runs[-1]
    require(isinstance(n11, dict), "star n=11 record is malformed")
    require(n11.get("dense_coordinate_count") == 4_194_304, "star dense count drifted")
    require(
        n11.get("occupation_coordinate_count") == 364, "star occupation count drifted"
    )
    require(n11.get("radial_class_count") == 78, "star radial count drifted")

    algorithms = n11.get("algorithms")
    require(isinstance(algorithms, dict), "star n=11 algorithm record is malformed")
    require(
        set(algorithms) == {"dense", "occupation", "rank", "closed"},
        "star algorithm set drifted",
    )
    expected_internal = {
        "dense": 4_194_304,
        "occupation": 364,
        "rank": 78,
        "closed": 78,
    }
    for name, count in expected_internal.items():
        record = algorithms[name]
        require(isinstance(record, dict), f"star {name} record is malformed")
        require(
            record.get("internal_coordinate_count") == count,
            f"star {name} internal count drifted",
        )
        require(
            record.get("coordinate_count") == 364, f"star {name} output count drifted"
        )

    max_residual = max(
        binary64_from_bits(
            record["independent_recurrence_scaled_residual_binary64_bits"]
        )
        for run in runs
        for record in run["algorithms"].values()
    )
    max_exact_relative = max(
        binary64_from_bits(record["exact_fraction_relative_inf_binary64_bits"])
        for run in runs
        for record in run["algorithms"].values()
    )
    max_pairwise_absolute = max(
        binary64_from_bits(pair["absolute_inf_binary64_bits"])
        for run in runs
        for pair in run["pairwise_agreement"].values()
    )
    max_pairwise_relative = max(
        binary64_from_bits(pair["relative_to_exact_inf_binary64_bits"])
        for run in runs
        for pair in run["pairwise_agreement"].values()
    )
    minimum_named = min(
        binary64_from_bits(run["minimum_named_channel_absolute_value_binary64_bits"])
        for run in runs
    )

    summaries = payload.get("timing_summaries")
    samples = payload.get("raw_timing_samples")
    require(
        isinstance(summaries, list) and len(summaries) == 8,
        "star timing summary sweep drifted",
    )
    require(
        isinstance(samples, list) and len(samples) == 960,
        "star raw timing population drifted",
    )
    summary = summaries[-1]
    require(
        isinstance(summary, dict) and summary.get("n") == 11,
        "star n=11 timing summary is missing",
    )
    medians = {
        name: binary64_from_bits(bits)
        for name, bits in summary[
            "median_nanoseconds_per_evaluation_binary64_bits"
        ].items()
    }
    ratios = summary["directional_time_ratios"]
    dense_occupation = ratios["dense_over_occupation"]
    strict = ratios["fastest_other_symmetry_aware_over_occupation"]
    dense_occupation_point = binary64_from_bits(
        dense_occupation["point_estimate_binary64_bits"]
    )
    dense_occupation_lower = binary64_from_bits(
        dense_occupation["one_sided_lower_95_binary64_bits"]
    )
    dense_rank = ratios["dense_over_rank"]
    dense_rank_point = binary64_from_bits(dense_rank["point_estimate_binary64_bits"])
    dense_rank_lower = binary64_from_bits(
        dense_rank["one_sided_lower_95_binary64_bits"]
    )
    strict_point = binary64_from_bits(strict["point_estimate_binary64_bits"])
    strict_lower = binary64_from_bits(strict["one_sided_lower_95_binary64_bits"])
    faster_factor = 1.0 / strict_point
    gate = summary["runtime_10000_claim_gate"]
    require(
        gate.get("authorized") is False, "star strongest-baseline gate was promoted"
    )
    require(
        gate.get("selected_comparator_algorithm") == "rank",
        "star strongest comparator drifted",
    )
    require(
        summary.get("fastest_symmetry_aware_same_output_algorithm") == "rank",
        "star fastest same-output path drifted",
    )

    controls = payload.get("negative_controls")
    require(
        isinstance(controls, dict) and len(controls) == 8,
        "star negative-control set drifted",
    )
    require(
        all(control.get("passed") is True for control in controls.values()),
        "star negative control failed",
    )
    fraction = payload.get("fraction_oracle")
    require(isinstance(fraction, dict), "star Fraction oracle is malformed")
    require(fraction.get("range") == [0, 5], "star exact-oracle range drifted")
    require(
        fraction.get("all_exact_checks_passed") is True, "star exact-oracle gate failed"
    )

    section_match = re.search(
        r"(?m)^## Exchangeable-star executable protocol\n(.*?)(?=^## Provenance contract\n)",
        technical,
        flags=re.DOTALL,
    )
    require(section_match is not None, "Technical star section is missing")
    assert section_match is not None
    section = re.sub(r"<!--.*?-->", "", section_match.group(1), flags=re.DOTALL)

    def paragraph_with_prefix(text: str, prefix: str, label: str) -> str:
        paragraphs = [" ".join(item.split()) for item in re.split(r"\n\s*\n", text)]
        matches = [item for item in paragraphs if item.startswith(prefix)]
        require(len(matches) == 1, f"{label} paragraph is missing or duplicated")
        return matches[0]

    def table_with_header(text: str, header: str, label: str) -> list[list[str]]:
        lines = text.splitlines()
        indices = [index for index, line in enumerate(lines) if line == header]
        require(len(indices) == 1, f"{label} table is missing or duplicated")
        start = indices[0]
        table_lines: list[str] = []
        for line in lines[start:]:
            if not line.startswith("|"):
                break
            table_lines.append(line)
        return parse_markdown_table("\n".join(table_lines))

    output_rows = table_with_header(
        section,
        "| Path | Internal state at `n = 11` | Output coefficients |",
        "Technical star state",
    )
    expected_output_rows = [
        ["Path", "Internal state at `n = 11`", "Output coefficients"],
        ["---", "---:", "---:"],
        [
            "Dense word recurrence",
            f"{expected_internal['dense']:,}",
            f"{algorithms['dense']['coordinate_count']:,}",
        ],
        [
            "Generic occupation recurrence",
            f"{expected_internal['occupation']:,}",
            f"{algorithms['occupation']['coordinate_count']:,}",
        ],
        [
            "Operator-specific rank-aware recurrence",
            f"{expected_internal['rank']:,}",
            f"{algorithms['rank']['coordinate_count']:,}",
        ],
        [
            "Direct finite closed-form challenger",
            f"{expected_internal['closed']:,}",
            f"{algorithms['closed']['coordinate_count']:,}",
        ],
    ]
    require(output_rows == expected_output_rows, "Technical star state table drifted")

    minimum_named_text = f"{minimum_named:.15e}".replace("e-0", "e-").replace(
        "e+0", "e+"
    )
    fraction_range = fraction["range"]
    accuracy_expected = (
        "The Python `Fraction` oracle independently evaluates both a finite tensor-algebra "
        "geometric inverse and the full physical coefficient equations with exact Gaussian "
        f"elimination over `n = {fraction_range[0]}..{fraction_range[1]}`. Its `n = 3` table is "
        "compared with the Lean rational oracle. Across the binary64 sweep `n = 4..11`, the "
        f"worst independent recurrence residual is `{max_residual}`; worst pairwise absolute "
        f"and relative disagreements are `{max_pairwise_absolute}` and "
        f"`{max_pairwise_relative}`; worst relative error against the exact oracle is "
        f"`{max_exact_relative}`; and the smallest named channel magnitude is "
        f"`{minimum_named_text}`."
    )
    require(
        paragraph_with_prefix(
            section, "The Python `Fraction` oracle", "Technical star accuracy"
        )
        == accuracy_expected,
        "Technical star accuracy paragraph drifted",
    )

    protocol = payload["timing_protocol"]
    compiler_match = re.search(
        r"Apple clang version ([0-9]+)", provenance["cpp_compiler_version"]
    )
    require(compiler_match is not None, "star compiler version is malformed")
    assert compiler_match is not None
    documented_flags = " ".join(provenance["compile_argv"][1:7])
    warmup_count_words = {5: "five"}
    warmup_count = protocol["warmup_batches_per_algorithm"]
    require(
        warmup_count in warmup_count_words,
        "star warm-up count has no canonical wording",
    )
    timing_protocol_expected = (
        f"The full artifact contains {protocol['cycles']} cyclically interleaved measurements "
        "for each of four algorithms at every `n = 4..11`: "
        f"{len(samples)} uniquely keyed raw samples. Adaptive batches target "
        f"{protocol['adaptive_batch_target_ns'] // 1_000_000} ms, after "
        f"{warmup_count_words[warmup_count]} warm-up batches per algorithm. Ratios are "
        "medians of paired per-cycle ratios; the one-sided lower 95 percent bound is the fifth "
        f"percentile of {protocol['bootstrap_resamples']:,} deterministic bootstrap medians. "
        f"Compilation uses Apple Clang {compiler_match.group(1)} with `{documented_flags}` on "
        f"the recorded {provenance['cpu_model']} host."
    )
    require(
        paragraph_with_prefix(
            section, "The full artifact contains", "Technical star timing protocol"
        )
        == timing_protocol_expected,
        "Technical star timing protocol paragraph drifted",
    )

    timing_rows = table_with_header(
        section,
        "| Path | Median nanoseconds per evaluation |",
        "Technical star timing",
    )
    expected_timing_rows = [
        ["Path", "Median nanoseconds per evaluation"],
        ["---", "---:"],
        ["Dense", f"{medians['dense']:,.2f}"],
        ["Occupation", f"{medians['occupation']:,.4f}"],
        ["Rank-aware", f"{medians['rank']:,.4f}"],
        ["Closed challenger", f"{medians['closed']:,.4f}"],
    ]
    require(timing_rows == expected_timing_rows, "Technical star timing table drifted")

    ratio_expected = (
        f"The paired dense/occupation ratio has point estimate `{dense_occupation_point}` and "
        f"one-sided lower 95 percent bound `{dense_occupation_lower}`. This is a comparison "
        "with the dense evaluator, not with the strongest structured baseline. The artifact "
        "selects the rank-aware evaluator as the fastest other symmetry-aware same-output "
        f"path. Its ratio over occupation has point estimate `{strict_point}` and lower bound "
        f"`{strict_lower}`; therefore the strict 10000-fold gate against that comparator is "
        "false. Timing is observational and is never a correctness or CI threshold."
    )
    require(
        paragraph_with_prefix(
            section, "The paired dense/occupation ratio", "Technical star ratio"
        )
        == ratio_expected,
        "Technical star timing paragraph drifted",
    )

    source_count_words = {10: "ten"}
    source_count = len(provenance["source_sha256"])
    require(
        source_count in source_count_words, "star source count has no canonical wording"
    )
    source_expected = (
        f"The full artifact has SHA-256 `{STAR_OBSERVATION_SHA256}`. It records source commit "
        f"`{STAR_SOURCE_COMMIT}`, tree `{STAR_SOURCE_TREE}`, hashes for all "
        f"{source_count_words[source_count]} versioned sources, compiler/CPU/OS descriptors, "
        "and the temporary binary hash. Source commit ancestry, tree, schema, and both "
        "replayed and current source hashes are validated; host, compiler, timer, and "
        "temporary-binary descriptors are recorded observations, not remote attestation."
    )
    require(
        paragraph_with_prefix(
            section, "The full artifact has SHA-256", "Technical star provenance"
        )
        == source_expected,
        "Technical star provenance paragraph drifted",
    )

    # Detailed certificates are validated in the Technical Note above; the
    # README retains the scale, timing, and comparator claims checked below.
    normalized_readme_prose = " ".join(re.sub(r"(?m)^>\s?", "", readme).split())

    structured_comparison = (
        "At `n = 11`, the radial recurrence was about "
        f"{faster_factor:.1f} times faster than the occupation "
        f"recurrence and about {medians['closed'] / medians['rank']:.2f} times faster "
        "than the direct finite challenger. The dense comparison measures the benefit "
        "of avoiding literal tensor enumeration; the structured comparisons measure "
        "the additional benefit of this recurrence among the implemented alternatives. "
        "These are host-specific measurements for the named output. The predeclared "
        "10,000-fold gate for occupation against the fastest other structured path "
        "was not met."
    )
    require(
        paragraph_with_prefix(
            readme, "At `n = 11`, the radial recurrence", "README structured comparator"
        )
        == structured_comparison,
        "README structured timing comparator drifted",
    )

    scale_header = (
        "| Sites $n$ | Direct tensor words | One binary64 value per word | "
        "Invariant output coefficients | Sufficient radial values | Direct/radial ratio |"
    )
    scale_rows = table_with_header(readme, scale_header, "README scale")
    scale_cases = (
        (11, "32 MiB"),
        (14, "2 GiB"),
        (17, "128 GiB"),
        (20, "8 TiB"),
        (32, "128 EiB"),
    )
    expected_scale_rows = [
        [
            "Sites $n$",
            "Direct tensor words",
            "One binary64 value per word",
            "Invariant output coefficients",
            "Sufficient radial values",
            "Direct/radial ratio",
        ],
        ["---:", "---:", "---:", "---:", "---:", "---:"],
    ]
    for n, storage in scale_cases:
        dense = 4**n
        occupation = math.comb(n + 3, 3)
        radial = math.comb(n + 2, 2)
        expected_scale_rows.append(
            [
                str(n),
                f"{dense:,}",
                storage,
                f"{occupation:,}",
                f"{radial:,}",
                f">{dense // radial:,}×",
            ]
        )
    require(scale_rows == expected_scale_rows, "README scale table drifted")

    impact_hero = (
        "For a precisely defined response problem with 17 exchangeable sites, the literal "
        "hyper-dual tensor contains **17,179,869,184 response words**. RNT-LIGHT proves "
        "that the complete permutation-invariant output is determined by **171 radial "
        "coefficient values**, from which **all 1,140 occupation-coordinate output "
        "coefficients** are reconstructed. That is an exact coordinate ratio above "
        "**100,000,000:1**."
    )
    require(
        impact_hero in normalized_readme_prose,
        "README hundred-million coordinate claim drifted",
    )

    headline_timing = (
        "The executable consequence is visible in the recorded Apple M5 Max experiment. "
        "At `n = 11`, the repository's 78-value rank-aware recurrence materialized the "
        "same 364-coefficient output as its 4,194,304-word dense recurrence. Across "
        "paired runs, the measured ratio between those two named implementations was "
        "**245,844.61×**; the one-sided 95% lower bound was **245,391.44×**."
    )
    require(
        headline_timing in normalized_readme_prose,
        "README headline timing comparator drifted",
    )

    symmetry_contract = (
        "Once the operator is proved equivariant, the load and observable invariant, "
        "and the equilibrium unique, words in the same orbit carry the same coefficient"
    )
    require(
        symmetry_contract in normalized_readme_prose,
        "README symmetry contract drifted",
    )

    application_header = (
        "| Application frontier | Candidate repeated structure | Candidate observable | "
        "Bridge required for promotion |"
    )
    application_rows = table_with_header(
        readme, application_header, "README application frontier"
    )
    expected_application_rows = [
        [
            "Application frontier",
            "Candidate repeated structure",
            "Candidate observable",
            "Bridge required for promotion",
        ],
        ["---", "---", "---", "---"],
        [
            "Communications and sensing",
            "antenna elements, channels, sensor branches",
            "aggregate and mixed response to paired component perturbations",
            "prove equivariance of the array or channel operator and invariance of the aggregate observable",
        ],
        [
            "Power, thermal, and data-center infrastructure",
            "replicated feeds, cooling branches, hub-and-spoke networks",
            "service, compliance, and reliability response",
            "prove branch exchangeability and closure of the chosen service or compliance observable",
        ],
        [
            "Electronic and mechanical design",
            "circuit motifs, cells, modular load paths",
            "mixed tolerance and load sensitivity",
            "prove that the motif action preserves the device equations and tolerance observable",
        ],
        [
            "Digital twins and robust control",
            "repeated parameterized subsystems",
            "first and pairwise response tables for a quantity of interest",
            "prove a subsystem permutation action and a quotient-compatible update and observation map",
        ],
    ]
    require(
        application_rows == expected_application_rows,
        "README application bridge contract drifted",
    )

    impact_rows = table_with_header(
        readme,
        "| Path | Internal values | Materialized outputs | Median per evaluation |",
        "README impact timing",
    )
    expected_impact_rows = [
        ["Path", "Internal values", "Materialized outputs", "Median per evaluation"],
        ["---", "---:", "---:", "---:"],
        ["Dense word recurrence", "4,194,304", "364", "127.299 ms"],
        ["Occupation recurrence", "364", "364", "2.227 µs"],
        ["Radial recurrence", "78", "364", "518.498 ns"],
        ["Direct finite challenger", "78", "364", "578.483 ns"],
    ]
    require(impact_rows == expected_impact_rows, "README impact timing table drifted")

    impact_ratio_expected = (
        f"The versioned artifact contains {len(samples)} raw timing samples over `n = 4..11`: "
        f"four algorithms, eight sizes, and {protocol['cycles']} interleaved cycles per size. "
        "At `n = 11`, the paired dense/radial ratio had point estimate "
        f"`{dense_rank_point}` and a one-sided 95% lower bound of `{dense_rank_lower}`."
    )
    require(
        paragraph_with_prefix(
            readme, "The versioned artifact contains", "README impact ratio"
        )
        == impact_ratio_expected,
        "README impact ratio drifted",
    )

    provenance_match = re.search(
        r"(?m)^## Executable star-response result\n(.*?)(?=^## Evidence and promotion boundary\n)",
        provenance_note,
        flags=re.DOTALL,
    )
    require(provenance_match is not None, "Provenance star section is missing")
    assert provenance_match is not None
    provenance_section = re.sub(
        r"<!--.*?-->", "", provenance_match.group(1), flags=re.DOTALL
    )
    provenance_count_expected = (
        f"At `n = 11`, every evaluator materializes the same ordered "
        f"{algorithms['dense']['coordinate_count']}-coefficient output within the binary64 "
        "acceptance contract. The dense recurrence uses "
        f"{expected_internal['dense']:,} internal word coordinates; the generic occupation "
        f"recurrence uses {expected_internal['occupation']}; the operator-specific rank-aware "
        f"and closed challengers use {expected_internal['rank']} internal radial states before "
        "materializing the same output. The 78-state observation is executable evidence, not "
        "a theorem of minimality."
    )
    require(
        paragraph_with_prefix(
            provenance_section, "At `n = 11`", "Provenance star count"
        )
        == provenance_count_expected,
        "Provenance star count paragraph drifted",
    )
    provenance_timing_expected = (
        f"On the recorded {provenance['cpu_model']} run, the generic occupation evaluator's "
        f"paired dense/occupation time ratio has point estimate `{dense_occupation_point}` and "
        f"one-sided 95 percent lower bound `{dense_occupation_lower}`. This comparison is only "
        "against the dense recurrence. The fastest other symmetry-aware same-output baseline "
        f"was the 78-state rank-aware evaluator; it was about {faster_factor:.1f} times faster "
        "than the generic occupation path. Consequently the strict 10000-fold claim against "
        "the strongest valid structured baseline is explicitly rejected for this system. "
        "Timing remains a host-specific observation and is not a CI acceptance threshold."
    )
    require(
        paragraph_with_prefix(
            provenance_section, "On the recorded", "Provenance star timing"
        )
        == provenance_timing_expected,
        "Provenance star timing paragraph drifted",
    )

    require(
        math.isclose(medians["dense"], 127_299_458.25), "star dense timing pin drifted"
    )
    require(
        math.isclose(medians["occupation"], 2_227.071762084961),
        "star occupation timing pin drifted",
    )
    require(
        math.isclose(medians["rank"], 518.4983415603638), "star rank timing pin drifted"
    )
    require(
        math.isclose(medians["closed"], 578.4827480316162),
        "star closed timing pin drifted",
    )


def validate_response_example(readme: str) -> None:
    """Bind the introductory interaction table to the physical rational solve."""
    from benchmarks.star.star_fraction_oracle import (
        exact_physical_coefficients,
        word_from_masks,
    )

    visible = without_html_comments(readme)
    section = re.search(
        r"(?m)^## Why mixed responses matter\n(.*?)(?=^## )",
        visible,
        flags=re.DOTALL,
    )
    require(section is not None, "README response example is missing")
    assert section is not None
    coefficients, residual = exact_physical_coefficients(3)
    require(residual == 0, "README physical example has a nonzero exact residual")
    examples = (
        ("Base center compliance", 0, 0),
        ("One edge or one ground channel", 1, 0),
        ("Edge and ground on the same branch", 1, 1),
        ("Edge and ground on different branches", 1, 2),
    )
    expected = [["Three-branch response", "Exact coefficient"], ["---", "---:"]]
    for label, x_mask, y_mask in examples:
        value = coefficients[word_from_masks(x_mask, y_mask, 3)]
        expected.append([label, f"`{value}`"])
    require(
        parse_markdown_table(section.group(1)) == expected,
        "README three-branch response table drifted from the physical oracle",
    )
    require(
        all(
            coefficients[word_from_masks(1 << leaf, 0, 3)]
            == coefficients[word_from_masks(0, 1 << leaf, 3)]
            == coefficients[word_from_masks(1, 0, 3)]
            for leaf in range(3)
        ),
        "README equal first-response interpretation disagrees with the physical oracle",
    )
    require(
        "The square-free family omits repeated differentiation in one parameter and is "
        "not an exact nonlinear prediction for arbitrary finite parameter changes."
        in " ".join(visible.split()),
        "README square-free response scope drifted",
    )


def validate_required_content(readme: str) -> None:
    validate_response_example(readme)
    require(HERO in readme, "README hero is missing")
    require("G-GNG+GNGNG" in readme, "README omits the quadratic inverse term")
    require(
        "response order 1" in readme and "RNT weight 2" in readme,
        "grading boundary missing",
    )
    for token in (
        "propext",
        "Classical.choice",
        "Quot.sound",
        "no project-defined axioms",
    ):
        require(token in readme, f"README trust boundary omits {token}")
    require(
        BADGE_IMAGE in readme and BADGE_TARGET in readme,
        "README badge does not name the real workflow",
    )
    require(WORKFLOW.exists(), "CI workflow referenced by README is absent")
    workflow = WORKFLOW.read_text(encoding="utf-8")
    require(
        ".venv/bin/python scripts/reproduce.py --require-clean" in workflow,
        "CI does not run the clean release gate through its pinned Python environment",
    )
    require(
        "RNT.Legacy" not in readme and "RNT.V2.Compatibility" not in readme,
        "README advertises a retired legacy import",
    )

    technical = TECHNICAL.read_text(encoding="utf-8")
    guard_count = len(axiom_guard_dependencies())
    require(
        f"checks {guard_count} central endpoints" in technical,
        "Technical axiom-guard count is stale",
    )
    for token in (
        "Full multiplication table",
        "Machine-checked radial center-compliance reduction",
        "invariantStarCompliance_eq_radialLift",
        "occupationConvolution_starZ_radial_finite",
        "lifted matrix or equilibrium to 78 dimensions",
        "[propext, Classical.choice, Quot.sound]",
        "6.3143934526074864e-15",
        "Richardson operation counters",
        "Static-analysis release law",
        "an unavailable analyzer is a failed layer, not a skipped layer",
        "Pyright `1.1.411`",
        "actionlint `1.7.12` with ShellCheck `0.11.0`",
        "Artifact map",
    ):
        require(token in technical, f"Technical Validation Note omits {token}")
    validate_technical_structure(technical)
    validate_observation_artifact(technical, readme)
    validate_star_observation_artifact(
        technical,
        PROVENANCE_NOTE.read_text(encoding="utf-8"),
        readme,
    )

    normalized_documents = {
        "README": " ".join(readme.split()),
        "Technical Note": " ".join(technical.split()),
    }
    public_boundary_contracts = {
        "README": (
            "**Research program and project direction:**",
            "checks every promoted repository claim against its declared local evidence "
            "class. Historical, novelty, patent, freedom-to-operate, and external-review "
            "questions remain explicitly open",
            "This release completes the star-response construction within the wider RNT "
            "program. Lattice, action, cascade, and synthesis extensions retain their own "
            "research questions and proof requirements.",
            "This is a bounded search result, not proof of global absence.",
            "The scoped review has not established worldwide novelty, priority, "
            "patentability, or freedom to operate.",
            "The research history and immutable evidence snapshots are recorded",
        ),
    }
    for label, contracts in public_boundary_contracts.items():
        for contract in contracts:
            require(
                contract in normalized_documents[label],
                f"{label} public boundary drifted",
            )

    semantic_boundary_contracts = {
        "README": (
            "The radial values are a sufficient representation of center-compliance "
            "coefficients, with no claim of minimality or reduction of the full equilibrium "
            "to that dimension. Further applications require a proof for their actual "
            "operator, load, and observable.",
            "Its augmentation ideal $m$ satisfies $m^2\\ne0$ and $m^3=0$. If $G$ is a "
            "two-sided inverse of $H_0$, and every entry of the matrix $N$ lies in $m$, "
            "Lean proves the exact, noncommutative matrix identity",
            "$$ \\boxed{(H_0+N)^{-1}=G-GNG+GNGNG}. $$",
            "The algebra records a value, three first responses, and three pairwise mixed "
            "responses in one finite carrier. It has no dedicated diagonal-output coordinate "
            "and makes no diagonal-Hessian or higher-response guarantee.",
            "Thus $\\theta$ has response order 1 and independently RNT weight 2. Assigning it "
            "an operator interpretation requires an additional, explicit bridge.",
            "Its ordinary degree-three object remains two-dimensional. Only the explicitly "
            "selected quotient",
            "`ResponseTensorPower n` is Mathlib's genuine tensor power over $\\mathbb C$, and "
            "Lean proves its dimension is $7^n$. It is a compositional carrier, not a "
            "compressed representation or an efficiency theorem.",
            "Its seven-channel center is the exact four-site rational oracle. The categorical "
            "carrier is explicitly constant; the response state flow is the nontrivial object.",
        ),
        "Technical Note": (
            "For the named exchangeable edge/ground-perturbed star with unit center load, Lean "
            "now proves the exact observable-level chain $$ 4^n\\longrightarrow\\binom{n+3}{3}"
            "\\longrightarrow\\binom{n+2}{2}. $$",
            "These are exact coordinate-count theorems for the named observable. They do not "
            "reduce the full lifted matrix or equilibrium to 78 dimensions, do not prove that "
            "78 is minimal, and do not imply an all-`n` wall-time or memory law.",
            "For a two-sided base inverse $G$ and an entrywise $m$-valued matrix $N$, Lean "
            "proves both sides of $$ (H_0+N)^{-1}=G-GNG+GNGNG. $$",
            "The response-order layers have dimensions $1+3+3$. The independent RNT-weight "
            "pieces have dimensions $(1,2,2,2)$. In particular, `theta` is in the first response "
            "layer but has RNT weight two. The zero-differential weight complex has ordinary "
            "degree-three dimension two. `ChosenH3` is the separate one-dimensional quotient",
            "The theorem does not assume matrix commutativity. `Jet2` supplies typed value, "
            "first-differential, and symmetric second-differential data. The seven-coordinate "
            "`evalJet2` output records only the three selected pairwise mixed channels, plus "
            "optional first-differential mixed-seed terms; it makes no diagonal-output or "
            "higher-response claim.",
            "`ResponseTensorPower n` is Mathlib's actual tensor power and has complex dimension "
            "$7^n$. This is a carrier statement only.",
            "The real response state has seven channels at four sites. Its affine half-step is "
            "fixed at the oracle, differs from the identity away from the oracle, has an exact "
            "iterate formula, divides squared coefficient-state distance by four, and converges. "
            "That squared distance is not the chain's physical energy. "
            "`exactResponseCarrierSystem` attaches a constant native carrier to the nontrivial "
            "state flow; it does not define a state-varying categorical observable.",
        ),
    }
    for label, contracts in semantic_boundary_contracts.items():
        for contract in contracts:
            require(
                contract in normalized_documents[label],
                f"{label} semantic boundary drifted",
            )

    frontier = FRONTIER.read_text(encoding="utf-8")
    for token in (
        "PDE",
        "Optimization",
        "Graph",
        "Quantum",
        "Lattice",
        "Action",
        "Cascade",
        "Synthesis",
    ):
        require(token in frontier, f"Research Program omits {token}")
    require(
        "Required bridge" in frontier and "Promotion criterion" in frontier,
        "Research Program contract is incomplete",
    )
    validate_research_table(frontier)


def run_stats_check() -> None:
    subprocess.run(
        [sys.executable, "scripts/generate_stats.py", "--check"],
        cwd=ROOT,
        check=True,
    )


def validate_document_links(skip_external: bool) -> set[str]:
    links = validate_local_links((README, TECHNICAL, PROVENANCE_NOTE, FRONTIER))
    prior_art_links = validate_local_links((PRIOR_ART,))
    all_links = links | prior_art_links
    if not skip_external:
        for link in sorted(all_links):
            probe_url(link)
    return all_links


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skip-external",
        action="store_true",
        help="skip live external-link probes; local links remain mandatory",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        readme = README.read_text(encoding="utf-8")
        ordered_sections(readme)
        validate_claim_ledger(readme)
        validate_public_language()
        validate_required_content(readme)
        validate_prior_art()
        compile_readme_example(readme)
        validate_reproduction_entrypoint(readme)
        all_links = validate_document_links(args.skip_external)
        run_stats_check()
    except (DocumentationError, OSError, subprocess.CalledProcessError) as error:
        print(f"documentation check failed: {error}", file=sys.stderr)
        return 1
    print(f"Documentation checks: PASS ({len(all_links)} external links)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
