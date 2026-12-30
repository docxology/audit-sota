"""Check the retained captures, corrected register and documented validation modes."""

import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def _text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def _run(*args: str) -> str:
    run = subprocess.run(
        [sys.executable, "-I", "-B", *args], cwd=ROOT, capture_output=True, text=True, timeout=60
    )
    assert run.returncode == 0, run.stdout[-1000:] + run.stderr[-1000:]
    return run.stdout


def test_manuscript_publication_and_citation_policy() -> None:
    publication = yaml.safe_load(_text("docs/manuscript/config.yaml"))["publication"]
    assert publication["visibility"] == "public"
    assert publication["publication"] == "allowed"
    guidance = _text("docs/manuscript/README.md")
    assert "## Publication" in guidance.splitlines()
    assert "allows publication of the manuscript." in guidance
    assert "Third-party materials remain subject to their own licenses and permissions." in guidance
    assert "Obtain any required permission or omit the material." in guidance
    assert "/output/manuscript/" in _text(".gitignore").splitlines()
    for path in ("README.md", "AGENTS.md"):
        assert "docs/manuscript/README.md#publication" in _text(path)
    assert yaml.safe_load(_text("CITATION.cff"))["message"] == (
        "Cite this audit record only with the repository owner's approval."
    )
    assert (
        tomllib.loads(_text("pyproject.toml"))["project"]["description"]
        == json.loads(_text("codemeta.json"))["description"]
    )
    for name in (
        "AGENTS.md",
        "README.md",
        "METHODOLOGY.md",
        "docs/README.md",
        "docs/guides/getting-started.md",
        "docs/manuscript/README.md",
        "docs/manuscript/00_abstract.md",
        "docs/manuscript/04_discussion.md",
        "CITATION.cff",
        "pyproject.toml",
        "codemeta.json",
    ):
        text = _text(name).lower()
        assert not re.search(
            r"private (?:cogsecskills |audit |repository)|repository is private|/private/audit-sota", text
        ), name


@pytest.mark.parametrize("repository", ["RNT-LIGHT", "continuable-intelligence-mathematical-results"])
def test_protection_response_preserves_the_complete_capture(repository: str) -> None:
    directory = ROOT / "red-team/live/all-repos"
    raw = (directory / f"{repository}.protection.raw").read_bytes()
    assert (
        hashlib.sha256(raw).hexdigest() == "59ae595c1dc1e6d3b7c3e0e0af080bef64c5ff43e7d1b5d5fbd702ad519223f0"
    )
    body = (directory / f"{repository}.protection.json").read_bytes()
    assert body.removesuffix(b"\n") + b"gh: Not Found (HTTP 404)\n" == raw
    response = json.loads(body)
    assert response["message"] == "Not Found" and response["status"] == "404"


def test_dataset_default_count_matches_documentation() -> None:
    output = _run("checks/validate_dataset.py")
    count = len(re.findall(r"^\[PASS\]", output, re.M))
    assert count == 45
    assert f"checks passed: {count}   failures: 0   file exceptions: 0" in output
    for name in ("README.md", "METHODOLOGY.md"):
        text = _text(name)
        assert re.search(rf"validate_dataset\.py`\s+(?:\(|has ){count}\b", text)
        assert "--deep --source" in text and "54 total" in text
        assert "54 checks pass" not in text


def test_guide_register_matches_census_and_generator() -> None:
    _run("scripts/consolidate_findings.py", "--check")
    register = json.loads(_text("findings.json"))
    summary = register["meta"]["guide_claims"]
    census = json.loads(_text("red-team/live/guide_claims_canonical.json"))
    assert {key: summary[key] for key in census} == census
    assert summary["independent_audit_claim"] == summary["detailed_footnote"] + summary["generic_only"] == 195
    assert summary["detailed_footnote"] == 45 and summary["generic_only"] == 150
    assert len(set(summary["absent_ids"])) == summary["absent"] == 7
    assert "lieb-thirring-sum-three" not in summary["absent_ids"]
    assert set(summary["affected_ids"]) == {
        "OS-19",
        "RM-11",
        "RM-15",
        "SAT1-08",
        "SAT1-10",
        "SAT1-11",
        "SAT2-02",
        "SAT2-17",
        "SE-02",
    }
    entries = {f["id"]: f for f in register["findings"]}
    markdown = _text("FINDINGS.md")
    assert "**195/202**" in markdown and "`lieb-thirring-sum-three` contains the phrase" in markdown
    for name in summary["absent_ids"]:
        assert name in entries["SE-02"]["detail"] and f"`{name}`" in markdown
    for iid in summary["affected_ids"]:
        row = entries[iid]
        assert summary["evidence"] in row["evidence"]
        text = json.dumps(row)
        assert not re.search(
            r"194/202|149/202|8/202|194 phrase|149 generic|8 (?:guide-audit|exceptions)", text
        )
    assert "lieb-thirring-sum-three" not in entries["SE-02"]["detail"]


def test_original_register_can_be_recovered_byte_for_byte() -> None:
    ledger = json.loads(_text("red-team/guide-register-edits.json"))
    register = json.loads(_text("findings.json"))
    guide = register["meta"].pop("guide_claims")
    assert sorted(ledger["changes"]) == guide["affected_ids"]
    rows = {f["id"]: f for f in register["findings"]}
    markdown = _text("FINDINGS.md")
    start = markdown.index("## Guide claim correction")
    markdown = markdown[:start] + markdown[markdown.index("## Findings by severity") :]
    for iid, change in ledger["changes"].items():
        row = rows[iid]
        assert row["source"] == change["source"]
        assert {key: row[key] for key in change["after"]} == change["after"]
        row.update(change["before"])
        title = row["title"].replace("|", "/")[:220]
        evidence = "; ".join(row["evidence"][:2]).replace("|", "/")[:180]
        previous = f"| {iid} | {row['source']} | {row['confidence']} | {title} | {evidence} |"
        (current,) = [line for line in markdown.splitlines() if line.startswith(f"| {iid} |")]
        markdown = markdown.replace(current, previous)
    original_json = json.dumps(register, ensure_ascii=False, indent=1) + "\n"
    assert hashlib.sha256(original_json.encode()).hexdigest() == ledger["original_sha256"]["findings.json"]
    assert hashlib.sha256(markdown.encode()).hexdigest() == ledger["original_sha256"]["FINDINGS.md"]
