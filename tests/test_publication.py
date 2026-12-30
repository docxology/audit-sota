"""Check planned versions and the eight immutable records of upstream links."""

from collections import Counter
from datetime import date
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import tomllib

import yaml


ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results"
REVISION = "d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
RECORDS = {
    "issues/drafts/ISSUE-079-align-the-formal-status-and-lean-link-of-the-explicit-rank-f.md": (
        "22fbf41d30d4c593f6a39401e879b0a4971544c3fe4fb5d751120f6efc0ff5dc"
    ),
    "issues/drafts/ISSUE-131-common-compact-support-headline-link-omits-every-measure-theorem.md": (
        "34b0436d2f34164efaff3d727f766972b3a2fc5e6a1b9ca137020df294534ea9"
    ),
    "issues/drafts/ISSUE-142-chebyshev-center-location-existence-prior-links-missing.md": (
        "77a25fc590d4300a6b779d0251cb5e5b9bb24493823acc2899fefb07b30bb8d1"
    ),
    "issues/drafts/ISSUE-144-copositive-hierarchy-theorem-1c-r-zero-missing-from-main.md": (
        "f2c45dc7c0dcc967fe07e785de84e8fc2265d5fae4404f21fc6cb9e0f0549ce6"
    ),
    "issues/drafts/ISSUE-145-chromatic-memory-positional-link-conditional-path.md": (
        "8a148ecf4403e4f773b027e05aa0d78df5fa3841334cd90b32ca881426be0262"
    ),
    "issues/drafts/ISSUE-150-positive-realization-order-omits-fathi-prior-paper.md": (
        "c08bcb8a48f176db7b0238d64221abb1f8867687ab87457021bd26691d6fc931"
    ),
    "issues/drafts/ISSUE-152-real-complex-output-feedback-summary-drops-existential.md": (
        "ca6d6c91ac16c10cd5a841d1bff02d122594f61af0a9f02e21e2d3768e9e074a"
    ),
    "red-team/candidates/new-audit-pdf-remaining.md": (
        "3cbd0b7664b249c596d9fb33a9901f8aa6ece70afdfee20be1011f8725d5820a"
    ),
}


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def test_development_metadata_and_release_history() -> None:
    version = tomllib.loads(read("pyproject.toml"))["project"]["version"]
    assert re.fullmatch(r"[0-9]{4}\.[0-9]{2}\.[0-9]{2}(?:\.[1-9][0-9]*)?", version)
    date.fromisoformat(version[:10].replace(".", "-"))
    citation = yaml.safe_load(read("CITATION.cff"))
    manuscript = yaml.safe_load(read("docs/manuscript/config.yaml"))
    code = json.loads(read("codemeta.json"))
    assert citation["version"] == code["version"] == manuscript["paper"]["version"] == version
    assert not {"doi", "date-released"}.intersection(citation)
    assert manuscript["publication"]["release_status"] == "unreleased"
    assert "doi" not in manuscript["publication"]
    old = next(ref for ref in citation["references"] if ref["version"] == "1.0.0")
    assert str(old["date-released"]) == "2026-12-26"
    headings = re.findall(r"^## .+$", read("CHANGELOG.md"), re.MULTILINE)
    assert headings[:2] == ["## [Unreleased]", f"## [{version}] (planned)"]
    assert "## [1.0.0] - 2026-12-26" in headings


def test_quoted_upstream_links() -> None:
    """Match every preserved quote to a link in the maintained guide, offline."""
    profile = yaml.safe_load(read("compliance_profile.yaml"))
    assert sorted(profile["links"]["exclude"]) == sorted(RECORDS)
    guide = read("docs/verification.md")
    expected = Counter()
    inline_examples = 0
    for path, digest in RECORDS.items():
        artifact = ROOT / path
        assert not artifact.is_symlink()
        assert hashlib.sha256(artifact.read_bytes()).hexdigest() == digest
        assert REVISION in read(path)
        assert f"](../{path})" in guide
        for line in read(path).splitlines():
            if "](" not in line:
                continue
            # Every target occurs on a line that names the source README.
            source = re.search(r"`([^`]*?README\.md):\d+", line)
            assert source
            directory = PurePosixPath(source.group(1)).parent
            visible = re.sub(r"`[^`]*`", "", line)
            inline_examples += line.count("](") - visible.count("](")
            for target in re.findall(r"\]\(([^ )]+)", visible):
                destination, marker, fragment = target.partition("#")
                assert not (artifact.parent / destination).exists()
                kind = "tree" if destination.endswith("/") else "blob"
                external = directory / destination
                assert not external.is_absolute() and ".." not in external.parts
                link = f"{UPSTREAM}/{kind}/{REVISION}/{external}{marker}{fragment}"
                expected[link] += 1
    assert sum(expected.values()) == 14
    assert inline_examples == 5
    links = re.findall(r"\]\((https://github\.com/[^)]+)\)", guide)
    assert Counter(link for link in links if link.startswith(UPSTREAM + "/")) == expected
