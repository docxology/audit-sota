#!/usr/bin/env python3
"""Validate the identity-free scientific provenance and evidence ledger."""

from __future__ import annotations

import argparse
import datetime as datetime_module
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import unicodedata
from collections.abc import Sequence
from typing import cast


ROOT = pathlib.Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "artifacts" / "provenance-manifest-v2.json"
README = ROOT / "README.md"
PUBLIC_SURFACE = ROOT / "RNTTest" / "PublicSurface.lean"
AXIOM_REPORT = ROOT / "RNTTest" / "V2" / "Axioms.lean"
PRIOR_ART = ROOT / "docs" / "PRIOR_ART.md"
ATTRIBUTION_PREFIX = "**Research program and project direction:** "
EXPECTED_ATTRIBUTION_SHA256 = (
    "669e5ec20d3f25f65f73dc4e95c9812119b97091ace0f16ba5b445f7373132c4"
)
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
GIT_OBJECT = re.compile(r"[0-9a-f]{40}\Z")
WORKSTREAM_ID = re.compile(r"W[0-9]{2}\Z")
CLAIM_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
ASCII_WORD = re.compile(r"[A-Za-z][A-Za-z0-9]*")
FORBIDDEN_TOKEN_SHA256 = {
    "df22016bdd63f389599331f364bc5064b1874b5cdd6c19ba52f4fab766274f2e",
    "927f368c571eef4c1d359b2e3bf8f30c4ffa46f0606d1d94260a98815a29dbf1",
    "57de4cf40144bdf7d00010f2f5557a7d642c2b9705309bfade167dd313e2ca93",
    "4774470895080da1c438d7581cfdecd7914eac211a9c28189637711e5f0d00c2",
    "62ab802896aed6ae354bde5022317ae99838b898685173218ef388ada9fdbf02",
}
LOCAL_STATE_TOKEN_SHA256 = (
    "57de4cf40144bdf7d00010f2f5557a7d642c2b9705309bfade167dd313e2ca93"
)
LOCAL_STATE_IGNORE_RULE = (
    "." + "".join(chr(code) for code in (99, 111, 100, 101, 120)) + "/"
)
RETIRED_PERSONA_SHA256 = {
    "c23c23a7c71feb7e0bd8f3b0d1eb5603df23a831bb6a4ec36a407f571e02df43",
    "e20b40d1b6352b7f49b7fbaf2280e2064159898936ffc84518729cc1e951ca54",
    "719b4802f549f1ceca2768b103f1bb4bf88455551fe550e513587186bbb09e30",
    "b311f2cca1a6ee941f509ef9b2f678a1fa6d36ff3d559c88bb1410b9b3cbf095",
    "e0491fdb2ee723f73f5861403bc8d35e7dce70d2fb89f178d83c3e73d500b475",
    "92d74bb8bddbbb9c8b50ba880f92f070bd5fe84e95fe68ee1e4e8a8c4440302b",
    "5e494e695571ede182fb62299373678158c752fb8d3c04104a46b7de139dab5e",
    "b886fb7f1c248a67445b1d0e920dfd35daf397bbdeec585c5f78966b99d84182",
}
WORKFLOW_CONTEXT_SHA256 = {
    "b81f37a043a6f767e7c94d105f4bd31282f3ecc20680bb9d09bd93461cf4c863",
    "c5a62ce3fa7f6d86af0009389ccd815277691ea64da0c5c98e302bb13dd59248",
    "db113508c7cb409c8ea42675eaebcb927da21e928d2aad2bb81f05d6d9b64d40",
    "e3c1703abf8a6b3df04dd30e184fe02bb6724f46830b544562ff083169371068",
    "168196d133817ed25c3fe0bf9a5254309ab899daa622e81d3ead0daf0eb33def",
    "d4f0bc5a29de06b510f9aa428f1eedba926012b591fef7a518e776a7c9bd1824",
    "4b168d88dc872a7753c2bc35b36a2d4249487af55baf78f247f38cae2fe962da",
    "9719e847cc13504b9e0417184f713db1580c23d05ffce326107cc6f6b6783b27",
    "ed82e79b1df27dee2cf15c11c4e04aef870b677d2951adde50098de65a141230",
    "17f29b073143d8cd97b5bbe492bdeffec1c5fee55cc1fe2112c8b9335f8b6121",
    "c7ff6dcd94d7161eff5da0585684a8d16fb00090c0f38336d31950819e2f2003",
}
RETIRED_IDENTIFIER_SHA256 = {
    "428153eddca9f1ec177a086782ecd0b81a8e1a1c20418c7623bfee24a936dfe1",
    "3c7aefad9ec5972684095c640f10b38d1284e23a8761fd702bb314172a27aa93",
    "04816860dd46f47aa9462c0845e35dea1656cfb0523ef29f64525808008b6336",
    "9068ea28f3d970c3e1a1e8f9c7818ff58547f0bc62f9b7f61fba4356dcc7f58d",
    "2edca1d6bd0fc616bf300c9011293a9f24f5be3146e36fa476218377287da6a8",
    "7e4ba79f0820a8b105176cb08e3a66b6c17c2cec15ab681f0f0c4e4d5af09f4c",
    "3bc935b8bdd883945d9aae19407256faa2b2e45ed11c9c5ec6b9cf2e29e85480",
    "10b3a797b06319a7da5b2ff3a1fd0f9adbec82a3c493cc5e1ac6cd63c5201a0f",
    "26cf6f1437a5008988d558bac110c5739bfe1201a8e0130394a4dfdd898438a3",
    "72adb3e5afa9f8d74118542a3ccc737be015741900d19a26ad562fc4e9756d8b",
    "6b4e630180b2e69290d2a3f3651b8c7ce7f1cf37330c0af0a329fd6a425f438a",
    "1a4cf4c2ba263a153313de03e40f488ebcdf2906a6fd1a0dc74086c57bfcd5b2",
    "c058449f5bebf941e86b054f34d71f82b3ea74769b12295a823894373343df38",
    "ebf8e79a6f3c6fe39331342daec91131658f62881a03c5f1c0ca795ea16237aa",
    "59bd97863b00b07615892a3eb2d9519531dfc59e0ccd945b5559f09b1a22ee4c",
    "8eaf3b4461dffc61552d70d9a6e3be51b18af4fdd79e940e80a9792178bfa3ac",
    "03248195788bd449a881f9c3b06dbc86abe57245767ba1a42eacdede1d605a4e",
    "12cb09e617edaf4776dd2344ece6f26ac1b19b63a2bedbd14ae4094c744a7aec",
    "8093a81521ac2ae30842ef8cba41f2718a7dbf9a5d3959717fdc8d0901f5cdf2",
    "8a80b1885daf95cd218df1f3a9c6ab6c5dba343680140b2c22f7ee8b115ebe46",
    "e48e3df350ff1ec0053e41056afcaedafa0ba30bdf3c1131c894b1566f808cf7",
    "96b15eb786c2301862ef1755ffe70e63dd6272227fe42b27e9f0032eb767956c",
    "58525bf77bb001337f93b58522f542d1abf6af0ad3ef41242a6ca17633661278",
    "f48858af454380a3e541da3579398d648c5c2cab20de79dbfaa518ca627a7ae0",
    "a3ea1c5cb01139ef56053e989364cb5cdea8199923d835c400b936a33a646b49",
    "967708b9c3c41e57c3fb1039fc97e43fc2f1d4deedb445fb8d92cb8f346da53b",
}
CONFUSABLE_TRANSLATION = str.maketrans(
    {
        0x0410: "A",
        0x0412: "B",
        0x0415: "E",
        0x041A: "K",
        0x041C: "M",
        0x041D: "H",
        0x041E: "O",
        0x0420: "P",
        0x0421: "C",
        0x0422: "T",
        0x0425: "X",
        0x0430: "a",
        0x0435: "e",
        0x043E: "o",
        0x0440: "p",
        0x0441: "c",
        0x0445: "x",
        0x0456: "i",
        0x0391: "A",
        0x0392: "B",
        0x0395: "E",
        0x0397: "H",
        0x0399: "I",
        0x039A: "K",
        0x039C: "M",
        0x039D: "N",
        0x039F: "O",
        0x03A1: "P",
        0x03A4: "T",
        0x03A5: "Y",
        0x03A7: "X",
        0x03B1: "a",
        0x03B2: "b",
        0x03B5: "e",
        0x03B9: "i",
        0x03BA: "k",
        0x03BC: "m",
        0x03BD: "n",
        0x03BF: "o",
        0x03C1: "p",
        0x03C4: "t",
        0x03C5: "y",
        0x03C7: "x",
    }
)
TOP_LEVEL_KEYS = {
    "schema",
    "generated_at",
    "repository",
    "original_program",
    "methodology",
    "workstreams",
    "research_events",
    "claims",
    "external_review",
}
ALLOWED_STATUSES = {
    "Machine-checked",
    "Executable validation",
    "Research frontier",
}
EXPECTED_WORKSTREAM_ROLES = {
    "W01": "repository provenance and claim history",
    "W02": "formal algebra and invariant-theory verification",
    "W03": "physical model and theorem construction",
    "W04": "independent executable and exact-oracle implementation",
    "W05": "numerical and statistical validation",
    "W06": "prior-art and claim-scope review",
    "W07": "release integrity and reproducibility",
}
EXPECTED_EVENT_IDS = {
    "permutation-reconstruction-2026",
    "star-compliance-certification-2026",
    "star-executable-validation-2026",
    "star-radial-certification-2026",
    "public-evidence-integration-2026",
}
EXPECTED_WORKSTREAM_RECORD_SHA256 = {
    "W01": "f5cb3f27120155e15486a7a825d4776446bc0cb0eb5fd3cde02f5f71352178c5",
    "W02": "9d3202c325993890b2768cd8fe548654b8b225660dfa3450f80840ea12238787",
    "W03": "f282db63dd4e3105f38a1be908cd7125009209e8258d21737e5f0060e1518ff9",
    "W04": "44ec126df4e32c41ac8a98334a2060ea4af40549c009920a684b0bffedc36769",
    "W05": "d382a8202bdfe9f50cc5f689412ad1331660c8834410834eeb4635a0d5ac7561",
    "W06": "b0fa64ba959f75d5941de129a3f56e3ad72dd249baaa058a87c60e5cc97ae4d4",
    "W07": "ce8fae81453988cfbe06c19a932f1936e35647bcae1890621499b4335931786a",
}
EXPECTED_EVENT_RECORD_SHA256 = {
    "permutation-reconstruction-2026": "04495f28608a01fc30051113efaa0a066c082cd39f7a140c572c9f94fd7b3aac",
    "star-compliance-certification-2026": "21b2dc3d43963a3fbf9f27ff5b401f3de881394036d87788c3e1bddfb75a1198",
    "star-executable-validation-2026": "86d90998b16a0fbd7d487993b7bb62438fba61d09db334c377e706ff676dfbb8",
    "star-radial-certification-2026": "8629d8e74db738f3e4eb2d606ce827c1a153d257adf60ee083aa867e2d0e10e0",
    "public-evidence-integration-2026": "bc2bd1302925f7f0acc1570700e1f3863feb701b94b33bc962074cf493cdc9bc",
}
EXPECTED_CLAIM_STATUSES = {
    "canonical-rnt-facade": "Executable validation",
    "permutation-occupation-algebra": "Machine-checked",
    "equivariant-star-compliance": "Machine-checked",
    "star-radial-center-compliance": "Machine-checked",
    "star-response-executable": "Executable validation",
    "release-evidence-contract": "Executable validation",
    "operator-specific-novelty": "Research frontier",
    "runtime-10000x": "Research frontier",
}
EXPECTED_CLAIM_CONTENT = {
    "canonical-rnt-facade": (
        "The canonical import RNT exposes the verified public surface without a legacy compatibility layer.",
        "lake build check_all",
        "This checks the canonical import and public declaration surface; it is not a mathematical novelty claim.",
    ),
    "permutation-occupation-algebra": (
        "For the B4 response carrier, Lean verifies the tensor dimension, permutation-invariant occupation coordinates, transported multiplication, and binary-sector complement pairing.",
        "lake build check_all",
        "The theorem concerns the declared B4 carrier and its permutation invariants; it does not establish a universal compression theorem.",
    ),
    "equivariant-star-compliance": (
        "Lean verifies the named star equilibrium, permutation equivariance, uniqueness, and dense-to-occupation center-compliance equality for every finite leaf count.",
        "lake build check_all",
        "The theorem is specific to the named exchangeable star and center-compliance observable.",
    ),
    "star-radial-center-compliance": (
        "For the named star observable, Lean verifies factorization through active and mixed counts, the exact three-level coordinate ledger, and unbounded coordinate-count ratios.",
        "lake build check_all",
        "This is an observable-specific sufficient-coordinate theorem, not full-operator reduction, minimality, or an all-n timing law.",
    ),
    "star-response-executable": (
        "Four separately coded evaluators agree under the versioned binary64 contract, exact rational oracles cover small cases, and the artifact retains both positive and negative comparator results.",
        ".venv/bin/python benchmarks/star/validate_star_artifact.py artifacts/star-response-benchmark-v1.json",
        "Timing is a host-specific observation against named implementations and is not a universal performance theorem.",
    ),
    "release-evidence-contract": (
        "The public evidence is checked by a fail-closed multi-language release gate with warnings as errors, strict schemas, mutation tests, source inventory, and identity-free provenance.",
        ".venv/bin/python scripts/reproduce.py --require-clean",
        "The gate proves repository-local consistency and replayability, not external attestation or scientific priority.",
    ),
    "operator-specific-novelty": (
        "Whether the exact operator-specific conjunction is new remains open pending the declared database, patent, and external specialist reviews.",
        ".venv/bin/python scripts/check_docs.py --skip-external",
        "The scoped search is evidence of work performed, not proof that no earlier result exists.",
    ),
    "runtime-10000x": (
        "A 10000-fold advantage over the fastest valid symmetry-aware same-output baseline on another nontrivial operator family remains an open empirical question.",
        ".venv/bin/python benchmarks/star/validate_star_artifact.py artifacts/star-response-benchmark-v1.json",
        "The named star result does not authorize this threshold against the fastest structured same-output baseline.",
    ),
}
EXPECTED_MACHINE_BINDINGS = {
    "permutation-occupation-algebra": {
        (
            "RNT.cellResponseTensorPower_finrank",
            "RNT.V2.cellResponseTensorPower_finrank",
            "RNT/V2/Algebra/CellTensor.lean",
        ),
        (
            "RNT.occupationCoordinateEquiv",
            "RNT.V2.occupationCoordinateEquiv",
            "RNT/V2/Algebra/Occupation.lean",
        ),
        (
            "RNT.occupationOrbitBasis_mul",
            "RNT.V2.occupationOrbitBasis_mul",
            "RNT/V2/Algebra/Occupation.lean",
        ),
        (
            "RNT.binarySector_complement_pairing",
            "RNT.V2.binarySector_complement_pairing",
            "RNT/V2/Algebra/BinarySector.lean",
        ),
    },
    "equivariant-star-compliance": {
        (
            "RNT.starBaseMatrix_posDef",
            "RNT.V2.starBaseMatrix_posDef",
            "RNT/V2/Physics/StarCompliance.lean",
        ),
        (
            "RNT.starSolve_spec",
            "RNT.V2.starSolve_spec",
            "RNT/V2/Physics/StarCompliance.lean",
        ),
        (
            "RNT.StarResponse.liftedStarMatrix_solution_unique",
            "RNT.V2.StarResponse.liftedStarMatrix_solution_unique",
            "RNT/V2/Physics/StarMatrix.lean",
        ),
        (
            "RNT.StarResponse.liftedStarApply_equivariant",
            "RNT.V2.StarResponse.liftedStarApply_equivariant",
            "RNT/V2/Physics/StarEquivariance.lean",
        ),
        (
            "RNT.StarResponse.liftedStarLoad_fixed",
            "RNT.V2.StarResponse.liftedStarLoad_fixed",
            "RNT/V2/Physics/StarEquivariance.lean",
        ),
        (
            "RNT.StarResponse.liftedStarSolution_fixed",
            "RNT.V2.StarResponse.liftedStarSolution_fixed",
            "RNT/V2/Physics/StarEquivariance.lean",
        ),
        (
            "RNT.StarResponse.denseStarCompliance_eq_starCompliance",
            "RNT.V2.StarResponse.denseStarCompliance_eq_starCompliance",
            "RNT/V2/Physics/StarDenseCompliance.lean",
        ),
        (
            "RNT.StarResponse.invariantStarCompliance_eq_starOccupationEvaluator",
            "RNT.V2.StarResponse.invariantStarCompliance_eq_starOccupationEvaluator",
            "RNT/V2/Physics/StarRadialBridge.lean",
        ),
    },
    "star-radial-center-compliance": {
        (
            "RNT.StarResponse.invariantStarCompliance_eq_radialLift",
            "RNT.V2.StarResponse.invariantStarCompliance_eq_radialLift",
            "RNT/V2/Physics/StarRadialQuotient.lean",
        ),
        (
            "RNT.StarResponse.occupationConvolution_starZ_radial_finite",
            "RNT.V2.StarResponse.occupationConvolution_starZ_radial_finite",
            "RNT/V2/Physics/StarRadialQuotient.lean",
        ),
        (
            "RNT.StarResponse.starResponse_carrier_dimensions",
            "RNT.V2.StarResponse.starResponse_carrier_dimensions",
            "RNT/V2/Physics/StarRadialQuotient.lean",
        ),
        (
            "RNT.StarResponse.starResponse_carrier_dimensions_eleven",
            "RNT.V2.StarResponse.starResponse_carrier_dimensions_eleven",
            "RNT/V2/Physics/StarRadialQuotient.lean",
        ),
        (
            "RNT.dense_to_occupation_coordinate_ratio_unbounded",
            "RNT.V2.dense_to_occupation_coordinate_ratio_unbounded",
            "RNT/V2/Algebra/DimensionGrowth.lean",
        ),
        (
            "RNT.dense_to_radial_coordinate_ratio_unbounded",
            "RNT.V2.dense_to_radial_coordinate_ratio_unbounded",
            "RNT/V2/Algebra/DimensionGrowth.lean",
        ),
        (
            "RNT.occupation_to_radial_coordinate_ratio_unbounded",
            "RNT.V2.occupation_to_radial_coordinate_ratio_unbounded",
            "RNT/V2/Algebra/DimensionGrowth.lean",
        ),
    },
}
EXPECTED_DEFINITION_KERNELS = {"RNT.V2.occupationCoordinateEquiv"}
EXPECTED_EVIDENCE_PATHS = {
    "canonical-rnt-facade": {
        "RNT.lean",
        "RNTTest/PublicSurface.lean",
        "RNTTest/V2/Axioms.lean",
    },
    "permutation-occupation-algebra": {
        "RNT/V2/Algebra/BinarySector.lean",
        "RNT/V2/Algebra/CellTensor.lean",
        "RNT/V2/Algebra/Occupation.lean",
        "RNTTest/PublicSurface.lean",
        "RNTTest/V2/Axioms.lean",
    },
    "equivariant-star-compliance": {
        "RNT/V2/Physics/StarCompliance.lean",
        "RNT/V2/Physics/StarDenseCompliance.lean",
        "RNT/V2/Physics/StarEquivariance.lean",
        "RNT/V2/Physics/StarLifted.lean",
        "RNT/V2/Physics/StarMatrix.lean",
        "RNT/V2/Physics/StarOccupationRecurrence.lean",
        "RNT/V2/Physics/StarRadialBridge.lean",
        "RNTTest/PublicSurface.lean",
        "RNTTest/V2/Axioms.lean",
    },
    "star-radial-center-compliance": {
        "RNT/V2/Algebra/DimensionGrowth.lean",
        "RNT/V2/Physics/StarRadialBridge.lean",
        "RNT/V2/Physics/StarRadialFibers.lean",
        "RNT/V2/Physics/StarRadialQuotient.lean",
        "RNTTest/PublicSurface.lean",
        "RNTTest/V2/Axioms.lean",
    },
    "star-response-executable": {
        "artifacts/star-response-benchmark-v1.json",
        "benchmarks/schema/star-response-benchmark-v1.schema.json",
        "benchmarks/star/run_star_benchmark.py",
        "benchmarks/star/star_benchmark.cpp",
        "benchmarks/star/star_fraction_oracle.py",
        "benchmarks/star/validate_star_artifact.py",
        "tests/reference/test_star_artifact.py",
        "tests/reference/test_star_response.py",
    },
    "release-evidence-contract": {
        ".github/workflows/lean.yml",
        ".gitignore",
        "LICENSE",
        "README.md",
        "docs/PRIOR_ART.md",
        "docs/PROVENANCE.md",
        "docs/RESEARCH_PROGRAM.md",
        "docs/TECHNICAL_VALIDATION.md",
        "lake-manifest.json",
        "lakefile.lean",
        "lean-toolchain",
        "pyrightconfig.json",
        "requirements-lint.txt",
        "ruff.toml",
        "scripts/bootstrap_lint_tools.py",
        "scripts/check_docs.py",
        "scripts/check_lean_surface.py",
        "scripts/check_provenance.py",
        "scripts/check_static_analysis.py",
        "scripts/generate_stats.py",
        "scripts/reproduce.py",
        "tests/reference/test_docs_claims.py",
        "tests/reference/test_provenance.py",
        "tests/reference/test_release_integrity.py",
        "tests/reference/test_static_analysis.py",
    },
    "operator-specific-novelty": {"docs/PRIOR_ART.md"},
    "runtime-10000x": {
        "README.md",
        "artifacts/star-response-benchmark-v1.json",
        "docs/TECHNICAL_VALIDATION.md",
    },
}


class ProvenanceError(ValueError):
    """Raised when the provenance contract is violated."""


def require(condition: bool, message: str) -> None:
    """Raise a typed validation error when a condition is false."""
    if not condition:
        raise ProvenanceError(message)


def reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Build an object while rejecting duplicate JSON member names."""
    result: dict[str, object] = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def reject_nonfinite(value: str) -> object:
    """Reject non-finite JSON extensions."""
    raise ProvenanceError(f"non-finite JSON number: {value}")


def read_json(path: pathlib.Path) -> dict[str, object]:
    """Read strict UTF-8 JSON with a top-level object."""
    try:
        raw = path.read_bytes()
        require(raw.decode("utf-8").encode("utf-8") == raw, "non-canonical UTF-8")
        value: object = json.loads(
            raw,
            object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_nonfinite,
        )
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ProvenanceError(f"cannot read provenance manifest: {error}") from error
    require(isinstance(value, dict), "provenance manifest is not an object")
    return cast(dict[str, object], value)


def as_dict(value: object, label: str) -> dict[str, object]:
    """Narrow an arbitrary JSON value to an object."""
    require(isinstance(value, dict), f"{label} is not an object")
    return cast(dict[str, object], value)


def as_list(value: object, label: str) -> list[object]:
    """Narrow an arbitrary JSON value to an array."""
    require(isinstance(value, list), f"{label} is not an array")
    return cast(list[object], value)


def as_string(value: object, label: str) -> str:
    """Narrow an arbitrary JSON value to a nonempty string."""
    require(isinstance(value, str) and bool(value.strip()), f"{label} is not text")
    return cast(str, value)


def string_list(value: object, label: str) -> list[str]:
    """Narrow an arbitrary JSON value to a list of nonempty strings."""
    items = as_list(value, label)
    result = [as_string(item, f"{label} item") for item in items]
    require(len(result) == len(set(result)), f"{label} contains duplicates")
    return result


def expect_keys(value: dict[str, object], expected: set[str], label: str) -> None:
    """Require an exact object-key contract."""
    require(set(value) == expected, f"{label} key set drift")


def parse_instant(value: str, label: str) -> datetime_module.datetime:
    """Parse a timezone-aware ISO 8601 instant."""
    try:
        instant = datetime_module.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as error:
        raise ProvenanceError(f"{label} is not an ISO 8601 instant") from error
    require(instant.tzinfo is not None, f"{label} lacks timezone")
    return instant


def parse_date(value: str, label: str) -> datetime_module.date:
    """Parse an ISO calendar date."""
    try:
        return datetime_module.date.fromisoformat(value)
    except ValueError as error:
        raise ProvenanceError(f"{label} is not an ISO date") from error


def sha256(path: pathlib.Path) -> str:
    """Return the SHA-256 digest of one file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_value_sha256(value: object) -> str:
    """Hash one JSON value under the manifest's canonical serialization."""
    payload = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def repository_text_files(root: pathlib.Path = ROOT) -> dict[str, str]:
    """Read all existing, non-ignored UTF-8 files visible to Git."""
    completed = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    result: dict[str, str] = {}
    for relative in completed.stdout.decode("utf-8").split("\0"):
        if not relative:
            continue
        path = root / relative
        if not path.is_file():
            continue
        raw = path.read_bytes()
        if b"\0" in raw:
            continue
        try:
            result[relative] = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
    return result


def without_lean_comments_and_strings(source: str) -> str:
    """Blank Lean comments and string bodies while preserving line starts."""
    result: list[str] = []
    index = 0
    block_depth = 0
    line_comment = False
    in_string = False
    escaped = False
    while index < len(source):
        if block_depth:
            if source.startswith("/-", index):
                block_depth += 1
                result.extend((" ", " "))
                index += 2
            elif source.startswith("-/", index):
                block_depth -= 1
                result.extend((" ", " "))
                index += 2
            else:
                result.append("\n" if source[index] == "\n" else " ")
                index += 1
        elif line_comment:
            if source[index] == "\n":
                line_comment = False
                result.append("\n")
            else:
                result.append(" ")
            index += 1
        elif in_string:
            character = source[index]
            result.append("\n" if character == "\n" else " ")
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == '"':
                in_string = False
            index += 1
        elif source.startswith("--", index):
            line_comment = True
            result.extend((" ", " "))
            index += 2
        elif source.startswith("/-", index):
            block_depth = 1
            result.extend((" ", " "))
            index += 2
        elif source[index] == '"':
            in_string = True
            result.append(" ")
            index += 1
        else:
            result.append(source[index])
            index += 1
    return "".join(result)


def without_lean_syntax_quotations(source: str) -> str:
    """Blank balanced Lean syntax quotations such as `(command| ...)."""
    result = list(source)
    closing_for = {"(": ")", "[": "]", "{": "}"}
    index = 0
    while index + 1 < len(source):
        opener = source[index + 1] if source[index] == "`" else ""
        if opener not in closing_for:
            index += 1
            continue
        stack = [closing_for[opener]]
        result[index] = " "
        result[index + 1] = " "
        index += 2
        while index < len(source) and stack:
            character = source[index]
            if character in closing_for:
                stack.append(closing_for[character])
            elif character == stack[-1]:
                stack.pop()
            if character != "\n":
                result[index] = " "
            index += 1
    return "".join(result)


def lean_code_surface(source: str) -> str:
    """Return source text with non-code lexical regions blanked."""
    return without_lean_syntax_quotations(without_lean_comments_and_strings(source))


def source_declares_kernel_symbol(source: str, kernel: str) -> bool:
    """Check that one digest-bound source declares the exact kernel symbol."""
    source_path = (ROOT / source).resolve()
    root = ROOT.resolve()
    require(
        source_path.is_relative_to(root) and source_path.is_file(),
        f"missing theorem source: {source}",
    )
    kernel_parts = kernel.split(".")
    expected_namespace = tuple(kernel_parts[:-1])
    leaf = kernel_parts[-1]
    declaration_kinds = (
        "def|abbrev" if kernel in EXPECTED_DEFINITION_KERNELS else "theorem|lemma"
    )
    declaration = re.compile(
        rf"^(?:@\[[^\n]*\]\s*)?(?:noncomputable\s+)?"
        rf"(?:{declaration_kinds})\s+{re.escape(leaf)}(?=[\s({{:]|$)"
    )
    declaration_only = re.compile(
        rf"^(?:@\[[^\n]*\]\s*)?(?:noncomputable\s+)?(?:{declaration_kinds})\s*$"
    )
    source_text = lean_code_surface(source_path.read_text(encoding="utf-8"))
    blocks: list[tuple[str, int]] = []
    namespace_parts: list[str] = []
    namespace_command = re.compile(
        r"namespace\s+([A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*)\Z"
    )
    section_command = re.compile(
        r"(?:noncomputable\s+)?section(?:\s+[A-Za-z_][A-Za-z0-9_']*)?\Z"
    )
    end_command = re.compile(
        r"end(?:\s+[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*)?\Z"
    )
    pending_declaration = False
    for line in source_text.splitlines():
        stripped = line.strip()
        namespace_match = namespace_command.fullmatch(stripped)
        if namespace_match is not None:
            added = namespace_match.group(1).split(".")
            namespace_parts.extend(added)
            blocks.append(("namespace", len(added)))
            continue
        if section_command.fullmatch(stripped) is not None:
            blocks.append(("section", 0))
            continue
        if end_command.fullmatch(stripped) is not None:
            if blocks:
                kind, count = blocks.pop()
                if kind == "namespace":
                    del namespace_parts[-count:]
            continue
        if pending_declaration:
            pending_declaration = False
            if (
                re.match(rf"^{re.escape(leaf)}(?=[\s({{:]|$)", stripped) is not None
                and tuple(namespace_parts) == expected_namespace
            ):
                return True
        if (
            declaration.search(line) is not None
            and tuple(namespace_parts) == expected_namespace
        ):
            return True
        pending_declaration = declaration_only.fullmatch(stripped) is not None
    return False


def normalized_language_words(fragment: str) -> list[str]:
    """Normalize common identifier and confusable variants into ASCII words."""
    normalized = unicodedata.normalize("NFKC", fragment)
    visible = "".join(
        character for character in normalized if unicodedata.category(character) != "Cf"
    ).translate(CONFUSABLE_TRANSLATION)
    camel_split = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", visible)
    camel_split = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", camel_split)
    camel_split = re.sub(
        r"(?<=[A-Za-z])(?=[0-9])|(?<=[0-9])(?=[A-Za-z])", " ", camel_split
    )
    return ASCII_WORD.findall(camel_split.casefold())


def language_digests(words: list[str]) -> tuple[set[str], set[str]]:
    """Hash individual words and short adjacent normalized compounds."""
    singles = {hashlib.sha256(word.encode("utf-8")).hexdigest() for word in words}
    compounds: set[str] = set()
    for width in range(2, min(8, len(words)) + 1):
        for start in range(len(words) - width + 1):
            normalized = "-".join(words[start : start + width])
            compounds.add(hashlib.sha256(normalized.encode("utf-8")).hexdigest())
    return singles, compounds


def validate_public_language(files: dict[str, str] | None = None) -> str:
    """Enforce neutral language and one public personal attribution."""
    texts = repository_text_files() if files is None else files
    require(
        texts.get(".gitignore", "").splitlines().count(LOCAL_STATE_IGNORE_RULE) == 1,
        "local assistant state must have exactly one explicit ignore rule",
    )
    readme = texts.get("README.md", "")
    lines = [
        (index, line)
        for index, line in enumerate(readme.splitlines(), start=1)
        if line.startswith(ATTRIBUTION_PREFIX)
    ]
    require(len(lines) == 1, "README must contain exactly one attribution line")
    line_number, line = lines[0]
    require(line_number <= 15, "README attribution is not near the beginning")
    require(line.endswith("."), "README attribution line lacks final punctuation")
    originator = line[len(ATTRIBUTION_PREFIX) : -1].strip()
    normalized_originator = unicodedata.normalize("NFKC", originator).casefold()
    require(
        hashlib.sha256(normalized_originator.encode("utf-8")).hexdigest()
        == EXPECTED_ATTRIBUTION_SHA256,
        "README attribution identity drift",
    )
    originator_parts = ASCII_WORD.findall(normalized_originator)
    require(len(originator_parts) >= 2, "README attribution lacks a full name")
    for path, text in texts.items():
        scan_text = unicodedata.normalize("NFKC", text)
        if path == "README.md":
            scan_text = scan_text.replace(line, "", 1)
        all_words = normalized_language_words(scan_text)
        for token in all_words:
            require(
                not any(part in token for part in originator_parts),
                f"personal attribution must occur once and only in README: {path}",
            )
        name_prefixes = [part[:4] for part in originator_parts]
        require(
            not all(
                any(word.startswith(prefix) for word in all_words)
                for prefix in name_prefixes
            ),
            f"partial personal attribution outside README: {path}",
        )
        for fragment in (path, *scan_text.splitlines()):
            words = normalized_language_words(fragment)
            singles, pairs = language_digests(words)
            forbidden_hits = (singles | pairs) & FORBIDDEN_TOKEN_SHA256
            allowed_local_state_rule = (
                path == ".gitignore"
                and fragment.strip() == LOCAL_STATE_IGNORE_RULE
                and forbidden_hits == {LOCAL_STATE_TOKEN_SHA256}
            )
            require(
                not forbidden_hits or allowed_local_state_rule,
                f"retired public-language token in {path}",
            )
            require(
                not (singles | pairs) & RETIRED_IDENTIFIER_SHA256,
                f"retired workflow identifier in {path}",
            )
            require(
                not (
                    (singles | pairs) & RETIRED_PERSONA_SHA256
                    and singles & WORKFLOW_CONTEXT_SHA256
                ),
                f"retired workflow identity in {path}",
            )
        context_words = normalized_language_words(scan_text)
        for start in range(len(context_words)):
            window = context_words[start : start + 8]
            singles, compounds = language_digests(window)
            require(
                not (
                    (singles | compounds) & RETIRED_PERSONA_SHA256
                    and singles & WORKFLOW_CONTEXT_SHA256
                ),
                f"retired workflow identity in {path}",
            )
    return originator


def mathlib_revision() -> str:
    """Read the pinned Mathlib revision from Lake's manifest."""
    manifest = read_json(ROOT / "lake-manifest.json")
    packages = as_list(manifest.get("packages"), "lake packages")
    for raw_package in packages:
        package = as_dict(raw_package, "lake package")
        if package.get("name") == "mathlib":
            return as_string(package.get("rev"), "Mathlib revision")
    raise ProvenanceError("Mathlib revision missing from lake-manifest.json")


def validate_repository(data: dict[str, object]) -> None:
    """Validate the pinned public build environment."""
    repository = as_dict(data.get("repository"), "repository")
    expect_keys(
        repository,
        {"name", "canonical_import", "lean_toolchain", "mathlib_revision"},
        "repository",
    )
    require(repository["name"] == "RNT-LIGHT", "repository name drift")
    require(repository["canonical_import"] == "RNT", "canonical import drift")
    toolchain = (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip()
    require(repository["lean_toolchain"] == toolchain, "Lean toolchain drift")
    require(repository["mathlib_revision"] == mathlib_revision(), "Mathlib drift")


def validate_original_program(data: dict[str, object]) -> None:
    """Validate the bounded original-program coordinate."""
    original = as_dict(data.get("original_program"), "original program")
    expect_keys(
        original,
        {
            "repository",
            "earliest_snapshot",
            "snapshot_tree",
            "source_blobs",
            "recorded_at",
            "originator_reference",
            "authorship_binding",
            "provenance_ceiling",
        },
        "original program",
    )
    require(original["repository"] == "RNT", "original repository drift")
    require(
        original["earliest_snapshot"] == "b1cf28675be5fc5720d90f0d14b7c3799d32791c",
        "original root drift",
    )
    require(
        original["snapshot_tree"] == "fdb15a2ca7046fe4532db31698d8734a31311f38",
        "original tree drift",
    )
    require(
        GIT_OBJECT.fullmatch(as_string(original["earliest_snapshot"], "root"))
        is not None,
        "original root format drift",
    )
    require(
        GIT_OBJECT.fullmatch(as_string(original["snapshot_tree"], "tree")) is not None,
        "original tree format drift",
    )
    blobs = as_dict(original.get("source_blobs"), "original source blobs")
    expect_keys(blobs, {"RNT.txt", "RNT.lean"}, "original source blobs")
    expected_blobs = {
        "RNT.txt": "dceb660c34a21010312283ef4fece22955dc2823",
        "RNT.lean": "c2023df8d57bcfda697bba120ef2605ad9cd3fed",
    }
    require(blobs == expected_blobs, "original source blob drift")
    require(
        original["recorded_at"] == "2025-05-21T14:51:10-07:00",
        "original timestamp drift",
    )
    parse_instant(as_string(original["recorded_at"], "recorded_at"), "recorded_at")
    require(
        original["originator_reference"] == "README.md#rnt-light",
        "originator reference drift",
    )
    require(
        original["authorship_binding"]
        == "The optional deep-history replay compares the sole README attribution with the recorded Git author and committer.",
        "authorship binding drift",
    )
    require(
        original["provenance_ceiling"]
        == "Earliest examined repository snapshot; not proof of public disclosure, priority, or novelty.",
        "original provenance ceiling drift",
    )


def validate_methodology(data: dict[str, object]) -> None:
    """Validate the non-personal methodology ceiling."""
    methodology = as_dict(data.get("methodology"), "methodology")
    expect_keys(
        methodology,
        {"process", "decision_authority", "record_ceiling"},
        "methodology",
    )
    require(
        methodology["process"] == "human-directed, AI-assisted mathematical research",
        "methodology process drift",
    )
    require(
        methodology["decision_authority"] == "human research lead",
        "decision authority drift",
    )
    require(
        methodology["record_ceiling"]
        == "Repository-local methodology record; not personal identity evidence, institutional independence, or external attestation.",
        "methodology record ceiling drift",
    )


def validate_workstreams(
    data: dict[str, object], generated_date: datetime_module.date
) -> set[str]:
    """Validate anonymous, falsifiable verification workstreams."""
    raw_workstreams = as_list(data.get("workstreams"), "workstreams")
    workstreams = [as_dict(item, "workstream") for item in raw_workstreams]
    ids = [as_string(item.get("id"), "workstream id") for item in workstreams]
    require(len(ids) == len(set(ids)), "duplicate workstream id")
    require(set(ids) == set(EXPECTED_WORKSTREAM_ROLES), "workstream set drift")
    for workstream in workstreams:
        expect_keys(
            workstream,
            {
                "id",
                "role",
                "brief",
                "started_at",
                "hypothesis",
                "falsifier",
                "result",
            },
            "workstream",
        )
        workstream_id = as_string(workstream["id"], "workstream id")
        require(
            WORKSTREAM_ID.fullmatch(workstream_id) is not None, "named workstream id"
        )
        require(
            workstream["role"] == EXPECTED_WORKSTREAM_ROLES[workstream_id],
            f"workstream role drift: {workstream_id}",
        )
        for key in ("brief", "hypothesis", "falsifier", "result"):
            as_string(workstream[key], f"workstream {workstream_id} {key}")
        started = parse_date(
            as_string(workstream["started_at"], "workstream date"),
            "workstream date",
        )
        require(started <= generated_date, "workstream date is in the future")
        require(
            canonical_value_sha256(workstream)
            == EXPECTED_WORKSTREAM_RECORD_SHA256[workstream_id],
            f"workstream record drift: {workstream_id}",
        )
    return set(ids)


def validate_events(
    data: dict[str, object],
    workstream_ids: set[str],
    claim_ids: set[str],
    generated_date: datetime_module.date,
) -> None:
    """Validate typed links among workstreams and promoted claims."""
    raw_events = as_list(data.get("research_events"), "research events")
    events = [as_dict(item, "research event") for item in raw_events]
    ids = [as_string(item.get("id"), "research event id") for item in events]
    require(len(ids) == len(set(ids)), "duplicate research event id")
    require(set(ids) == EXPECTED_EVENT_IDS, "research event set drift")
    for event in events:
        expect_keys(
            event,
            {"id", "kind", "date", "workstream_ids", "claim_ids", "result"},
            "research event",
        )
        event_id = as_string(event["id"], "event id")
        require(
            CLAIM_ID.fullmatch(event_id) is not None, "research event id format drift"
        )
        as_string(event["kind"], f"event {event_id} kind")
        event_date = parse_date(as_string(event["date"], "event date"), "event date")
        require(
            event_date <= generated_date, f"event date is in the future: {event_id}"
        )
        event_workstreams = set(
            string_list(event["workstream_ids"], f"event {event_id} workstreams")
        )
        event_claims = set(string_list(event["claim_ids"], f"event {event_id} claims"))
        require(
            event_workstreams <= workstream_ids, f"unknown workstream in {event_id}"
        )
        require(event_claims <= claim_ids, f"unknown claim in {event_id}")
        require(bool(event_workstreams), f"event {event_id} has no workstream")
        require(bool(event_claims), f"event {event_id} has no claim")
        as_string(event["result"], f"event {event_id} result")
        require(
            canonical_value_sha256(event) == EXPECTED_EVENT_RECORD_SHA256[event_id],
            f"research event record drift: {event_id}",
        )


def validate_binding(
    value: object,
    public_surface: str,
    axiom_report: str,
    evidence_paths: set[str],
) -> tuple[str, str, str]:
    """Validate one public/kernel/source theorem binding."""
    binding = as_dict(value, "theorem binding")
    expect_keys(binding, {"public", "kernel", "source"}, "theorem binding")
    public = as_string(binding["public"], "public theorem name")
    kernel = as_string(binding["kernel"], "kernel theorem name")
    source = as_string(binding["source"], "theorem source")
    qualified = re.compile(r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)+\Z")
    require(qualified.fullmatch(public) is not None, "bad public theorem name")
    require(qualified.fullmatch(kernel) is not None, "bad kernel theorem name")
    require(
        re.search(rf"(?m)^#check {re.escape(public)}$", public_surface) is not None,
        f"missing public theorem anchor: {public}",
    )
    require(
        re.search(
            rf"(?m)^#guard_msgs in #print axioms {re.escape(kernel)}$",
            axiom_report,
        )
        is not None,
        f"missing axiom theorem anchor: {kernel}",
    )
    require(source in evidence_paths, f"theorem source lacks digest binding: {source}")
    require(
        source_declares_kernel_symbol(source, kernel),
        f"theorem declaration not found in source: {kernel} -> {source}",
    )
    return public, kernel, source


def validate_evidence(claim_id: str, value: object) -> set[str]:
    """Validate claim evidence paths and live SHA-256 bindings."""
    items = [
        as_dict(item, "claim evidence") for item in as_list(value, "claim evidence")
    ]
    paths: list[str] = []
    for item in items:
        expect_keys(item, {"path", "sha256"}, "claim evidence")
        relative = as_string(item["path"], "evidence path")
        digest = as_string(item["sha256"], "evidence digest")
        pure = pathlib.PurePosixPath(relative)
        require(
            not pure.is_absolute() and ".." not in pure.parts, "unsafe evidence path"
        )
        path = ROOT / pure
        require(
            path.is_file() and not path.is_symlink(),
            f"missing or non-regular evidence file: {relative}",
        )
        require(
            path.resolve().is_relative_to(ROOT.resolve()),
            f"evidence path escapes repository: {relative}",
        )
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "--", relative],
            cwd=ROOT,
            check=False,
            capture_output=True,
        )
        require(tracked.returncode == 0, f"untracked evidence file: {relative}")
        require(
            SHA256.fullmatch(digest) is not None, f"bad evidence digest: {relative}"
        )
        require(sha256(path) == digest, f"evidence digest drift: {relative}")
        paths.append(relative)
    require(len(paths) == len(set(paths)), f"duplicate evidence path: {claim_id}")
    return set(paths)


def validate_claims(data: dict[str, object]) -> set[str]:
    """Validate the exact claim-to-theorem/artifact ledger."""
    raw_claims = as_list(data.get("claims"), "claims")
    claims = [as_dict(item, "claim") for item in raw_claims]
    ids = [as_string(item.get("id"), "claim id") for item in claims]
    require(len(ids) == len(set(ids)), "duplicate claim id")
    require(set(ids) == set(EXPECTED_CLAIM_STATUSES), "claim set drift")
    public_surface = lean_code_surface(PUBLIC_SURFACE.read_text(encoding="utf-8"))
    axiom_report = lean_code_surface(AXIOM_REPORT.read_text(encoding="utf-8"))
    for claim in claims:
        expect_keys(
            claim,
            {
                "id",
                "status",
                "claim",
                "theorem_anchors",
                "axiom_guards",
                "evidence",
                "validation_command",
                "ceiling",
            },
            "claim",
        )
        claim_id = as_string(claim["id"], "claim id")
        require(CLAIM_ID.fullmatch(claim_id) is not None, "claim id format drift")
        status = as_string(claim["status"], f"claim {claim_id} status")
        require(status in ALLOWED_STATUSES, f"unknown claim status: {claim_id}")
        require(
            status == EXPECTED_CLAIM_STATUSES[claim_id],
            f"claim status drift: {claim_id}",
        )
        content = (
            as_string(claim["claim"], f"claim {claim_id} statement"),
            as_string(claim["validation_command"], f"claim {claim_id} command"),
            as_string(claim["ceiling"], f"claim {claim_id} ceiling"),
        )
        require(
            content == EXPECTED_CLAIM_CONTENT[claim_id], f"claim text drift: {claim_id}"
        )
        evidence_paths = validate_evidence(claim_id, claim["evidence"])
        require(
            evidence_paths == EXPECTED_EVIDENCE_PATHS[claim_id],
            f"evidence path set drift: {claim_id}",
        )
        bindings = {
            validate_binding(item, public_surface, axiom_report, evidence_paths)
            for item in as_list(
                claim["theorem_anchors"], f"claim {claim_id} theorem anchors"
            )
        }
        expected_bindings = EXPECTED_MACHINE_BINDINGS.get(claim_id, set())
        require(bindings == expected_bindings, f"theorem binding drift: {claim_id}")
        axiom_guards = set(
            string_list(claim["axiom_guards"], f"claim {claim_id} axiom guards")
        )
        require(
            axiom_guards == {kernel for _public, kernel, _source in expected_bindings},
            f"axiom guard drift: {claim_id}",
        )
        if status == "Research frontier":
            require(not bindings, f"frontier claim has theorem anchors: {claim_id}")
    return set(ids)


def validate_external_review(
    data: dict[str, object], generated_date: datetime_module.date
) -> None:
    """Keep novelty and legal conclusions behind explicit open gates."""
    review = as_dict(data.get("external_review"), "external review")
    expect_keys(
        review, {"status", "required", "promotion_rule", "scope"}, "external review"
    )
    require(review["status"] == "open", "external review gate was closed")
    required = set(string_list(review["required"], "external review requirements"))
    require(
        required
        == {
            "scoped backward and forward citation search",
            "subscription database and patent search",
            "independent invariant-theory review",
            "independent automatic-differentiation review",
        },
        "external review requirement drift",
    )
    promotion = as_string(review["promotion_rule"], "external promotion rule")
    require(
        promotion
        == "No novelty, priority, patentability, or freedom-to-operate claim while any required item remains open.",
        "external promotion rule drift",
    )
    scope = as_dict(review["scope"], "external review scope")
    expect_keys(
        scope,
        {"searched_through", "source", "source_sha256", "result", "claim_ceiling"},
        "external review scope",
    )
    search_date = parse_date(
        as_string(scope["searched_through"], "search date"), "search date"
    )
    require(search_date <= generated_date, "prior-art search date is in the future")
    require(search_date.isoformat() == "2026-09-02", "prior-art search date drift")
    require(scope["source"] == "docs/PRIOR_ART.md", "prior-art source drift")
    digest = as_string(scope["source_sha256"], "prior-art digest")
    require(SHA256.fullmatch(digest) is not None, "prior-art digest format drift")
    require(sha256(PRIOR_ART) == digest, "prior-art scope digest drift")
    require(
        scope["result"] == "scoped_no_full_conjunction_identified",
        "prior-art result drift",
    )
    require(
        scope["claim_ceiling"]
        == "The documented search did not identify the full named-star, center-observable, Lean, and executable conjunction; absence, priority, patentability, and freedom to operate are not established.",
        "prior-art claim ceiling drift",
    )


def git_output(repository: pathlib.Path, arguments: Sequence[str]) -> str:
    """Run one read-only Git query."""
    return subprocess.run(
        ["git", *arguments],
        cwd=repository,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def validate_original_history(
    repository: pathlib.Path, data: dict[str, object], originator: str
) -> None:
    """Optionally replay the original repository identity and object bindings."""
    require((repository / ".git").exists(), "original RNT path is not a Git repository")
    original = as_dict(data["original_program"], "original program")
    commit = as_string(original["earliest_snapshot"], "original root")
    roots = git_output(
        repository, ["rev-list", "--max-parents=0", "--all"]
    ).splitlines()
    require(roots == [commit], "original repository root drift")
    require(
        git_output(repository, ["show", "-s", "--format=%T", commit])
        == original["snapshot_tree"],
        "original repository tree drift",
    )
    require(
        git_output(repository, ["show", "-s", "--format=%aI", commit])
        == original["recorded_at"],
        "original repository timestamp drift",
    )
    require(
        git_output(repository, ["show", "-s", "--format=%an", commit]) == originator,
        "original repository author does not match README attribution",
    )
    require(
        git_output(repository, ["show", "-s", "--format=%cn", commit]) == originator,
        "original repository committer does not match README attribution",
    )
    blobs = as_dict(original["source_blobs"], "original source blobs")
    for relative, expected in blobs.items():
        require(
            git_output(repository, ["rev-parse", f"{commit}:{relative}"]) == expected,
            f"original source blob drift: {relative}",
        )


def validate(
    manifest_path: pathlib.Path = DEFAULT_MANIFEST,
    original_rnt: pathlib.Path | None = None,
    public_files: dict[str, str] | None = None,
) -> None:
    """Validate the complete public provenance contract."""
    require(manifest_path.is_file(), "missing provenance manifest")
    require(README.is_file(), "missing README")
    require(PUBLIC_SURFACE.is_file(), "missing public theorem surface")
    require(AXIOM_REPORT.is_file(), "missing axiom report")
    originator = validate_public_language(public_files)
    data = read_json(manifest_path)
    expect_keys(data, TOP_LEVEL_KEYS, "provenance manifest")
    require(data["schema"] == "rnt-light.provenance.v2", "provenance schema drift")
    generated = parse_instant(
        as_string(data["generated_at"], "generated_at"), "generated_at"
    )
    require(
        generated <= datetime_module.datetime.now(datetime_module.timezone.utc),
        "provenance timestamp is in the future",
    )
    validate_repository(data)
    validate_original_program(data)
    validate_methodology(data)
    claim_ids = validate_claims(data)
    workstream_ids = validate_workstreams(data, generated.date())
    validate_events(data, workstream_ids, claim_ids, generated.date())
    validate_external_review(data, generated.date())
    if original_rnt is not None:
        validate_original_history(original_rnt.resolve(), data, originator)


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=pathlib.Path,
        default=DEFAULT_MANIFEST,
        help="identity-free provenance manifest",
    )
    parser.add_argument(
        "--original-rnt",
        type=pathlib.Path,
        default=None,
        help="optional original RNT checkout for deep-history replay",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        validate(args.manifest.resolve(), args.original_rnt)
    except (ProvenanceError, OSError, subprocess.CalledProcessError) as error:
        print(f"Provenance audit failed: {error}", file=sys.stderr)
        return 1
    print(
        "Provenance audit passed: 7 anonymous workstreams, "
        "8 falsifiable claims, external novelty gate open."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
