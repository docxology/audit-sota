#!/usr/bin/env python3
"""Prepare or submit the private itemized issue drafts to GitHub.

DEFAULT IS DRY-RUN. No GitHub write happens unless BOTH --submit and
--confirm-submit are passed after operator approval. Reads issues/issues.json
and issues/drafts/*.md; strips YAML front matter; skips titles already present
in the target repository; respects submit_ready unless --include-held.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = ROOT / "issues"
DEFAULT_REPO = "continuable-intelligence/continuable-intelligence-mathematical-results"


def strip_front_matter(md: str) -> str:
    if md.startswith("---\n"):
        m = re.match(r"^---\n.*?\n---\n", md, re.S)
        if m:
            return md[m.end():].lstrip("\n")
    return md


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--only", help="comma-separated issue IDs, e.g. ISSUE-001,ISSUE-005")
    ap.add_argument("--include-held", action="store_true", help="include submit_ready=false issues")
    ap.add_argument("--dry-run", action="store_true", default=True)
    ap.add_argument("--submit", action="store_true")
    ap.add_argument("--confirm-submit", action="store_true")
    ap.add_argument("--execute", action="store_true", help="actually run gh issue create (with --submit)")
    args = ap.parse_args()

    manifest = json.loads((ISSUES / "issues.json").read_text())
    issues = manifest["issues"]
    only = {x.strip() for x in args.only.split(",")} if args.only else None
    selected = []
    for i in issues:
        if only and i["id"] not in only:
            continue
        if not i.get("submit_ready", True) and not args.include_held:
            continue
        selected.append(i)
    print(f"target: {args.repo}")
    print(f"selected: {len(selected)} of {len(issues)} issues (held excluded: {not args.include_held})")
    for i in selected:
        print(f"  {i['id']} [{i['severity']}] {i['title']}")
    if not args.submit:
        print("\nDRY-RUN only. No GitHub writes. Re-run with --submit --confirm-submit --execute after approval.")
        return 0
    if not args.confirm_submit:
        print("Refusing: --submit requires --confirm-submit after explicit operator approval.", file=sys.stderr)
        return 2

    # Check gh auth and existing titles (avoid duplicates).
    try:
        auth = run(["gh", "auth", "status"]).stdout
    except Exception as exc:
        print(f"gh auth check failed: {exc}", file=sys.stderr)
        return 2
    existing_titles: set[str] = set()
    try:
        proc = run(
            [
                "gh",
                "issue",
                "list",
                "--repo",
                args.repo,
                "--state",
                "all",
                "--limit",
                "1000",
                "--json",
                "title",
            ],
            check=False,
        )
        if proc.returncode == 0:
            existing_titles = {x["title"] for x in json.loads(proc.stdout or "[]")}
        else:
            print("WARN: could not list existing issues; aborting to avoid duplicates", file=sys.stderr)
            return 2
    except Exception as exc:
        print(f"existing issue lookup failed: {exc}", file=sys.stderr)
        return 2

    results = []
    for i in selected:
        if i["title"] in existing_titles:
            print(f"SKIP duplicate title: {i['id']} {i['title']}")
            results.append({**i, "result": "skipped-duplicate"})
            continue
        draft = ROOT / i["draft_file"]
        if not draft.exists():
            print(f"MISSING draft: {draft}", file=sys.stderr)
            results.append({**i, "result": "missing-draft"})
            continue
        body = strip_front_matter(draft.read_text())
        labels = [l for l in i.get("labels", []) if l]
        cmd = ["gh", "issue", "create", "--repo", args.repo, "--title", i["title"]]
        for lbl in labels:
            cmd += ["--label", lbl]
        if not args.execute:
            print(f"WOULD RUN: gh issue create --repo {args.repo} --title {i['title']!r} ({len(labels)} labels, body {len(body)} chars)")
            results.append({**i, "result": "would-create"})
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as tf:
            tf.write(body)
            body_path = Path(tf.name)
        try:
            cmd += ["--body-file", str(body_path)]
            proc = run(cmd, check=False)
            if proc.returncode == 0:
                url = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ""
                print(f"CREATED {i['id']}: {url}")
                results.append({**i, "result": "created", "url": url})
            else:
                print(f"FAILED {i['id']}: {proc.stderr[:300]}", file=sys.stderr)
                results.append({**i, "result": "failed", "error": proc.stderr[:300]})
        finally:
            body_path.unlink(missing_ok=True)

    out = ISSUES / "submission-result.json"
    out.write_text(json.dumps({"repo": args.repo, "results": results}, ensure_ascii=False, indent=1) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
