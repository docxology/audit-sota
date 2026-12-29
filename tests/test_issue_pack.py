"""Exercise the real renderer only on owned fixtures, except its read-only index check."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = Path("scripts/render_issue_pack.py")


def _run(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-I", "-B", str(root / SCRIPT), *args],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=30,
    )


def _snapshot(directory: Path) -> dict[Path, bytes]:
    return {path.relative_to(directory): path.read_bytes() for path in directory.rglob("*") if path.is_file()}


@pytest.fixture
def pack(tmp_path: Path) -> Path:
    (tmp_path / "scripts").mkdir()
    shutil.copyfile(ROOT / SCRIPT, tmp_path / SCRIPT)
    issues = tmp_path / "issues"
    (issues / "curated").mkdir(parents=True)
    (issues / "candidates-pool.json").write_text('{"candidates": [{"candidate_id": "one"}]}')
    for name in ("verify", "catalogue", "ops-site"):
        data = {}
        if name == "verify":
            issue = {
                "title": "Example",
                "severity": "minor",
                "category": "docs",
                "labels": ["docs"],
                "affected": ["README.md"],
                "source_candidate_ids": ["one"],
                "summary": "Summary",
                "evidence": ["Evidence"],
                "reproduction": "Steps",
                "expected": "Expected",
                "actual": "Actual",
                "proposed_fix": "Fix",
                "acceptance_criteria": ["Verify"],
            }
            data = {"assigned_candidate_ids": ["one"], "issues": [issue]}
        (issues / "curated" / f"curator-{name}.json").write_text(json.dumps(data))
    return tmp_path


def test_bootstrap_once_and_preserve_later_work(pack: Path) -> None:
    result = _run(pack)
    assert result.returncode == 0, result.stderr
    directory = pack / "issues"
    manifest = directory / "issues.json"
    data = json.loads(manifest.read_text())
    (pack / data["issues"][0]["draft_file"]).write_text("Unpublished revision\n")
    data["issues"][0]["submission_url"] = "https://example.invalid/issues/1"
    manifest.write_text(json.dumps(data))
    (directory / "drafts/ISSUE-199-later.md").write_text("Later wave\n")
    before = _snapshot(directory)
    result = _run(pack)
    assert result.returncode != 0 and "refusing" in result.stderr
    assert _snapshot(directory) == before


@pytest.mark.parametrize(
    "name",
    ["issues.json", "submission-result.json", "README.md", "COVERAGE.md", "rnt-drafts/RNT-001-local.md"],
)
def test_even_a_partial_pack_blocks_bootstrap(pack: Path, name: str) -> None:
    directory = pack / "issues"
    target = directory / name
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(b"retained evidence\n")
    before = _snapshot(directory)
    assert _run(pack).returncode != 0
    assert _snapshot(directory) == before


def test_invalid_curator_input_writes_nothing(pack: Path) -> None:
    directory = pack / "issues"
    (directory / "curated/curator-verify.json").write_text("{}")
    before = _snapshot(directory)
    assert _run(pack).returncode != 0
    assert _snapshot(directory) == before


def test_symlinked_drafts_are_never_written_or_removed(pack: Path) -> None:
    directory = pack / "issues"
    outside = pack / "elsewhere"
    outside.mkdir()
    (directory / "drafts").symlink_to(outside, target_is_directory=True)
    for populated in (False, True):
        if populated:
            (outside / "ISSUE-001-unpublished.md").write_text("Owned draft\n")
        before = _snapshot(outside)
        assert _run(pack).returncode != 0
        assert _snapshot(outside) == before
        assert not (directory / "issues.json").exists()


def test_index_refresh_changes_only_derived_sections(pack: Path) -> None:
    directory = pack / "issues"
    readme = directory / "README.md"
    original = (ROOT / "issues/README.md").read_text(encoding="utf-8")
    readme.write_text(original, encoding="utf-8")
    rows = []
    for iid, folder in (("ISSUE-199", "drafts"), ("RNT-017", "rnt-drafts")):
        draft = directory / folder / f"{iid}-example.md"
        draft.parent.mkdir()
        draft.write_text("Unpublished original\n")
        rows.append(
            {
                "id": iid,
                "draft_file": draft.relative_to(pack).as_posix(),
                "title": "Bound |x|",
                "severity": "minor",
                "priority": "P3",
                "labels": ["docs"],
                "submit_ready": False,
                "red_team_verdict": "HOLD",
            }
        )
    rows[0]["submission_url"] = "https://example.invalid/issues/2"
    (directory / "issues.json").write_text(json.dumps({"issues": rows, "history": ["retained"]}))
    (directory / "submission-result.json").write_text('{"results": []}')
    before = _snapshot(directory)
    assert _run(pack, "--check-index").returncode != 0
    assert _snapshot(directory) == before
    result = _run(pack, "--index-only")
    assert result.returncode == 0, result.stderr
    after = _snapshot(directory)
    assert {key for key in before if before[key] != after[key]} == {Path("README.md")}
    assert before.keys() == after.keys()
    updated = readme.read_text(encoding="utf-8")
    assert "Issues: **2**" in updated and "recorded submission URLs: 1" in updated
    assert updated.count(r"Bound \|x\|") == 2 and "`docs` (2)" in updated
    assert original.split("\n\n", 3)[-1].split("## Math-results issues")[0] in updated
    assert updated.split("## Files")[1] == original.split("## Files")[1]
    assert _run(pack, "--check-index").returncode == 0
    assert _run(pack, "--index-only").returncode == 0
    assert _snapshot(directory) == after

    (directory / "drafts/ISSUE-200-unlisted.md").write_text("Do not drop\n")
    before = _snapshot(directory)
    assert _run(pack, "--index-only").returncode != 0
    assert _snapshot(directory) == before


def test_every_existing_draft_is_indexed_once() -> None:
    result = _run(ROOT, "--check-index")
    assert result.returncode == 0, result.stderr
    directory = ROOT / "issues"
    entries = json.loads((directory / "issues.json").read_text(encoding="utf-8"))["issues"]
    text = (directory / "README.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| \[((?:ISSUE|RNT)-\d+)\]\(([^)]+)\)", text, re.M)
    assert len(rows) == len(set(rows)) == len(entries)
    assert set(rows) == {(i["id"], i["draft_file"].removeprefix("issues/")) for i in entries}
    assert {directory / path for _, path in rows} == set(directory.glob("drafts/ISSUE-*.md")) | set(
        directory.glob("rnt-drafts/RNT-*.md")
    )
    assert f"Issues: **{len(entries)}**" in text
