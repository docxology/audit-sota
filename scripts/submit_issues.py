#!/usr/bin/env python3
"""Prepare or submit the private itemized issue drafts to GitHub.

DEFAULT IS DRY-RUN. No GitHub write happens unless BOTH --submit and
--confirm-submit (plus --execute) are passed after operator approval.
Reads issues/issues.json and issues/drafts/*.md; strips YAML front matter;
skips titles already present in the target repository; respects submit_ready
unless --include-held.

Use --preflight for read-only validation of selected drafts plus GitHub auth,
existing issue titles, and repository label availability. Missing labels are
skipped unless --create-labels is passed on --submit --execute.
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
LABELS_FILE = ISSUES / "labels.json"
DEFAULT_REPO = "continuable-intelligence/continuable-intelligence-mathematical-results"

REQUIRED_SECTIONS = [
    "## Summary",
    "## Impact",
    "## Evidence",
    "## Reproduction",
    "## Expected vs actual",
    "## Proposed fix",
    "## Acceptance criteria",
]
FORBIDDEN_BODY_PATTERNS = [
    (re.compile(r"/Volumes/"), "local /Volumes path"),
    (re.compile(r"/Users/"), "local /Users path"),
    (re.compile(r"\baudit-sota\b"), "private audit-sota reference"),
    (re.compile(r"\bLocal/tmp\b"), "local temp path"),
    (re.compile(r"\bred-team/"), "private red-team path"),
    (re.compile(r"\bsources/"), "private snapshot path"),
    (re.compile(r"\bISSUE-\d{3}\b"), "internal ISSUE-NNN reference"),
    (re.compile(r"\bFRESH-[A-Z0-9-]+"), "internal candidate ID"),
]


def strip_front_matter(md: str) -> str:
    if md.startswith("---\n"):
        m = re.match(r"^---\n.*?\n---\n", md, re.S)
        if m:
            return md[m.end():].lstrip("\n")
    return md


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def load_label_defs() -> dict[str, dict[str, str]]:
    if not LABELS_FILE.exists():
        return {}
    data = json.loads(LABELS_FILE.read_text())
    return data.get("labels", {})


def validate_draft(issue: dict) -> list[str]:
    """Return submission-readiness errors for one draft (empty list = ready)."""
    errors: list[str] = []
    draft = ROOT / issue["draft_file"]
    if not draft.exists():
        return [f"{issue['id']}: missing draft {draft}"]
    md = draft.read_text()
    fm = re.match(r"^---\n.*?\n---\n", md, re.S)
    if not fm:
        errors.append(f"{issue['id']}: missing YAML front matter")
    body = strip_front_matter(md)
    if not body.strip():
        errors.append(f"{issue['id']}: empty issue body")
    for heading in REQUIRED_SECTIONS:
        if heading not in body:
            errors.append(f"{issue['id']}: missing section {heading}")
    for pattern, label in FORBIDDEN_BODY_PATTERNS:
        match = pattern.search(body)
        if match:
            errors.append(f"{issue['id']}: body contains {label}: {match.group(0)!r}")
    return errors


def get_github_state(repo: str) -> tuple[set[str], set[str]]:
    """Read-only GitHub state: existing issue titles and label names."""
    try:
        run(["gh", "auth", "status"])
    except Exception as exc:
        raise RuntimeError(f"gh auth check failed: {exc}") from exc
    proc = run(
        [
            "gh",
            "issue",
            "list",
            "--repo",
            repo,
            "--state",
            "all",
            "--limit",
            "1000",
            "--json",
            "title",
        ],
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"could not list existing issues: {proc.stderr.strip()[:300]}")
    existing_titles = {x["title"] for x in json.loads(proc.stdout or "[]")}

    proc = run(
        ["gh", "label", "list", "--repo", repo, "--limit", "1000", "--json", "name"],
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"could not list repository labels: {proc.stderr.strip()[:300]}")
    existing_labels = {x["name"] for x in json.loads(proc.stdout or "[]")}
    return existing_titles, existing_labels


def ensure_labels(repo: str, missing: list[str], label_defs: dict[str, dict[str, str]], execute: bool) -> bool:
    for name in missing:
        defn = label_defs.get(name)
        if not defn:
            print(f"ERROR: missing label definition for {name!r} in {LABELS_FILE}", file=sys.stderr)
            return False
        cmd = [
            "gh",
            "label",
            "create",
            name,
            "--repo",
            repo,
            "--color",
            defn.get("color", "ededed"),
        ]
        if defn.get("description"):
            cmd += ["--description", defn["description"]]
        if not execute:
            print(f"WOULD CREATE LABEL: {name} ({defn.get('color', 'ededed')})")
            continue
        proc = run(cmd, check=False)
        if proc.returncode != 0:
            print(f"FAILED LABEL {name}: {proc.stderr.strip()[:300]}", file=sys.stderr)
            return False
        print(f"CREATED LABEL {name}")
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--only", help="comma-separated issue IDs, e.g. ISSUE-001,ISSUE-005")
    ap.add_argument("--severity", choices=["critical", "major", "medium", "minor"], help="filter by severity")
    ap.add_argument("--include-held", action="store_true", help="include submit_ready=false issues")
    ap.add_argument("--dry-run", action="store_true", default=True)
    ap.add_argument("--preflight", action="store_true", help="read-only GitHub and draft preflight")
    ap.add_argument("--submit", action="store_true")
    ap.add_argument("--confirm-submit", action="store_true")
    ap.add_argument("--execute", action="store_true", help="actually run gh writes (with --submit)")
    ap.add_argument("--create-labels", action="store_true", help="create missing labels from issues/labels.json on --execute")
    args = ap.parse_args()

    manifest = json.loads((ISSUES / "issues.json").read_text())
    issues = manifest["issues"]
    only = {x.strip() for x in args.only.split(",")} if args.only else None
    selected = []
    for i in issues:
        if (i.get("target_repo") or DEFAULT_REPO) != args.repo:
            continue
        if only and i["id"] not in only:
            continue
        if args.severity and i.get("severity") != args.severity:
            continue
        if not i.get("submit_ready", True) and not args.include_held:
            continue
        selected.append(i)

    print(f"target: {args.repo}")
    print(f"selected: {len(selected)} of {len(issues)} issues (held excluded: {not args.include_held})")
    for i in selected:
        print(f"  {i['id']} [{i['severity']}] {i['title']}")

    if not selected:
        print("ERROR: no issues selected", file=sys.stderr)
        return 2

    local_errors: list[str] = []
    for i in selected:
        local_errors.extend(validate_draft(i))
    if local_errors:
        for err in local_errors:
            print(f"WARN: {err}" if not (args.preflight or args.submit) else f"ERROR: {err}", file=sys.stderr)
        if args.preflight or args.submit:
            print(f"local validation failed with {len(local_errors)} error(s)", file=sys.stderr)
            return 2

    if args.preflight:
        try:
            existing_titles, existing_labels = get_github_state(args.repo)
        except RuntimeError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        label_defs = load_label_defs()
        required_labels = sorted({lbl for i in selected for lbl in i.get("labels", []) if lbl})
        missing_labels = [lbl for lbl in required_labels if lbl not in existing_labels]
        undefined = [lbl for lbl in missing_labels if lbl not in label_defs]
        duplicate_titles = [i["id"] for i in selected if i["title"] in existing_titles]
        print(f"\nPreflight (read-only): existing issues={len(existing_titles)}, existing labels={len(existing_labels)}")
        print(f"Required labels: {', '.join(required_labels) or '(none)'}")
        if missing_labels:
            if args.create_labels:
                print(f"Labels to create on execute: {', '.join(missing_labels)}")
                if undefined:
                    print(f"ERROR: missing label definitions: {', '.join(undefined)}", file=sys.stderr)
                    return 2
            else:
                print(f"Missing labels (will be skipped; pass --create-labels to create): {', '.join(missing_labels)}")
        else:
            print("All required labels already exist.")
        if duplicate_titles:
            print(f"NOTE: titles already present (will be skipped): {', '.join(duplicate_titles)}")
        print(f"PREFLIGHT OK: {len(selected)} issue(s) ready; no GitHub writes made.")
        return 0

    if not args.submit:
        print("\nDRY-RUN only. No GitHub writes. Re-run with --submit --confirm-submit --execute after approval.")
        return 0
    if not args.confirm_submit:
        print("Refusing: --submit requires --confirm-submit after explicit operator approval.", file=sys.stderr)
        return 2

    try:
        existing_titles, existing_labels = get_github_state(args.repo)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    label_defs = load_label_defs()
    required_labels = sorted({lbl for i in selected for lbl in i.get("labels", []) if lbl})
    missing_labels = [lbl for lbl in required_labels if lbl not in existing_labels]
    if missing_labels:
        if args.create_labels:
            print(f"labels missing on target: {', '.join(missing_labels)}")
            if not ensure_labels(args.repo, missing_labels, label_defs, execute=args.execute):
                return 2
            if args.execute:
                existing_labels.update(missing_labels)
        else:
            print(f"labels missing on target (skipping): {', '.join(missing_labels)}")

    results = []
    for i in selected:
        if i["title"] in existing_titles:
            print(f"SKIP duplicate title: {i['id']} {i['title']}")
            results.append({**i, "result": "skipped-duplicate"})
            continue
        draft = ROOT / i["draft_file"]
        body = strip_front_matter(draft.read_text())
        labels = [label for label in i.get("labels", []) if label and label in existing_labels]
        if not args.execute:
            print(f"WOULD RUN: gh api --method POST repos/{args.repo}/issues --title {i['title']!r} ({len(labels)} labels, body {len(body)} chars)")
            results.append({**i, "result": "would-create"})
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
            json.dump({"title": i["title"], "body": body, "labels": labels}, tf, ensure_ascii=False)
            payload_path = Path(tf.name)
        try:
            cmd = [
                "gh", "api", "--method", "POST",
                f"repos/{args.repo}/issues", "--input", str(payload_path),
            ]
            proc = run(cmd, check=False)
            if proc.returncode != 0 and labels and ("label" in (proc.stderr + proc.stdout).lower()):
                # Public repositories may allow issue creation by readers but not
                # label assignment; retry without labels rather than lose the issue.
                print(f"NOTE {i['id']}: label assignment failed; retrying without labels")
                payload_path.write_text(
                    json.dumps({"title": i["title"], "body": body, "labels": []}, ensure_ascii=False)
                )
                proc = run(cmd, check=False)
            created = {}
            if proc.returncode == 0 and proc.stdout.strip():
                try:
                    created = json.loads(proc.stdout)
                except json.JSONDecodeError:
                    created = {}
            url = created.get("html_url") or created.get("url") or ""
            number = created.get("number")
            if proc.returncode == 0 and url:
                print(f"CREATED {i['id']} #{number}: {url}")
                results.append({**i, "result": "created", "url": url, "number": number, "repo": args.repo})
            else:
                err = (proc.stderr or proc.stdout or "empty API response").strip()
                status = "rate_limited" if "secondary rate limit" in err.lower() else "failed"
                print(f"{status.upper()} {i['id']}: {err[:300]}", file=sys.stderr)
                results.append({**i, "result": status, "error": err[:500], "repo": args.repo})
        finally:
            payload_path.unlink(missing_ok=True)

    out = ISSUES / "submission-result.json"
    existing_results = []
    if out.exists():
        try:
            existing_data = json.loads(out.read_text())
            existing_results = existing_data.get("results", [])
            old_repo = existing_data.get("repo", args.repo)
            for r in existing_results:
                r.setdefault("repo", old_repo)
        except Exception:
            existing_results = []
    by_key = {(r.get("id"), r.get("repo", args.repo)): r for r in existing_results}
    for r in results:
        key = (r.get("id"), r.get("repo", args.repo))
        old = by_key.get(key)
        if (
            r.get("result") in {"skipped-duplicate", "failed", "rate_limited"}
            and old
            and old.get("result") == "created"
            and old.get("url")
        ):
            continue
        by_key[key] = r
    merged = sorted(
        by_key.values(),
        key=lambda r: (r.get("repo", ""), str(r.get("id", ""))),
    )
    out.write_text(
        json.dumps(
            {
                "repo": args.repo,
                "repos": sorted({r.get("repo", args.repo) for r in merged}),
                "results": merged,
            },
            ensure_ascii=False,
            indent=1,
        )
        + "\n"
    )
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
