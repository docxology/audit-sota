#!/usr/bin/env python3
"""Attach verified live submission URLs from issues/submission-result.json to issues.json."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = ROOT / "issues"


def main() -> int:
    manifest = json.loads((ISSUES / "issues.json").read_text())
    result_path = ISSUES / "submission-result.json"
    if not result_path.exists():
        raise SystemExit("missing issues/submission-result.json")
    sub = json.loads(result_path.read_text())
    by_id = {}
    for r in sub.get("results", []):
        if r.get("result") == "created" and r.get("url"):
            by_id[(r["id"], r.get("repo", ""))] = r
    submitted = 0
    for issue in manifest["issues"]:
        repo = issue.get("target_repo", "continuable-intelligence/continuable-intelligence-mathematical-results")
        rec = by_id.get((issue["id"], repo))
        if rec:
            issue["submission_url"] = rec["url"]
            issue["submission_repo"] = repo
            issue["submission_result"] = "created"
            submitted += 1
    manifest["status"] = "partially-submitted" if submitted else manifest.get("status", "private-drafts")
    manifest["submission"] = {
        "submitted_at": "2026-12-26",
        "result_file": "issues/submission-result.json",
        "total_submitted": submitted,
        "by_repo": dict(Counter(r.get("repo", "") for r in by_id.values())),
        "pull_request": "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/36",
    }
    manifest["counts"]["submitted"] = submitted
    (ISSUES / "issues.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")
    print(f"recorded submissions: {submitted} issues")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
