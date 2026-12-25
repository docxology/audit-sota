#!/usr/bin/env python3
"""Render curated issue JSON into private GitHub issue drafts + manifest.

Inputs:
  issues/candidates-pool.json
  issues/curated/curator-verify.json
  issues/curated/curator-catalogue.json
  issues/curated/curator-ops-site.json

Outputs:
  issues/drafts/ISSUE-NNN-<slug>.md
  issues/issues.json
  issues/README.md
  issues/COVERAGE.md
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = ROOT / "issues"
CURATED = ISSUES / "curated"
DRAFTS = ISSUES / "drafts"

CURATOR_FILES = [
    "curator-verify.json",
    "curator-catalogue.json",
    "curator-ops-site.json",
]
SEV_ORDER = {"major": 0, "medium": 1, "minor": 2}
PRIO_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}


def slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60].rstrip("-")


def yaml_list(items: list) -> str:
    return "[" + ", ".join(json.dumps(str(x), ensure_ascii=False) for x in items) + "]"


def render_md(issue: dict) -> str:
    fm = [
        "---",
        f"id: {issue['id']}",
        f"title: {json.dumps(issue['title'], ensure_ascii=False)}",
        f"severity: {issue['severity']}",
        f"priority: {issue['priority']}",
        f"category: {issue['category']}",
        f"labels: {yaml_list(issue.get('labels', []))}",
        f"confidence: {issue.get('confidence', 'high')}",
        f"submit_ready: {str(bool(issue.get('submit_ready', True))).lower()}",
        f"affected: {yaml_list(issue.get('affected', []))}",
        f"source_finding_ids: {yaml_list(issue.get('source_finding_ids', []))}",
        f"source_candidate_ids: {yaml_list(issue.get('source_candidate_ids', []))}",
        "---",
        "",
        "## Summary",
        "",
        str(issue.get("summary", "")).strip(),
        "",
        "## Impact",
        "",
        str(issue.get("impact", "")).strip(),
        "",
        "## Evidence",
        "",
    ]
    ev = issue.get("evidence", [])
    if isinstance(ev, list):
        for e in ev:
            if isinstance(e, dict):
                ref = str(e.get("ref", "")).strip()
                obs = str(e.get("observed", "")).strip()
                fm.append(f"- `{ref}` — {obs}")
            else:
                fm.append(f"- {e}")
    else:
        fm.append(str(ev))
    fm += [
        "",
        "## Reproduction",
        "",
        str(issue.get("reproduction", "")).strip(),
        "",
        "## Expected vs actual",
        "",
        "| | |",
        "|---|---|",
        f"| **Expected** | {str(issue.get('expected', '')).strip()} |",
        f"| **Actual** | {str(issue.get('actual', '')).strip()} |",
        "",
        "## Proposed fix",
        "",
        str(issue.get("proposed_fix", "")).strip(),
        "",
        "## Acceptance criteria",
        "",
    ]
    for c in issue.get("acceptance_criteria", []) or []:
        fm.append(f"- [ ] {str(c).strip()}")
    notes = str(issue.get("notes", "")).strip()
    if notes:
        fm += ["", "## Notes / uncertainty", "", notes]
    fm.append("")
    return "\n".join(fm)


def main() -> int:
    pool = json.loads((ISSUES / "candidates-pool.json").read_text())
    cand_by_id = {c["candidate_id"]: c for c in pool["candidates"]}
    all_cand_ids = set(cand_by_id)
    CURATED.mkdir(parents=True, exist_ok=True)
    DRAFTS.mkdir(parents=True, exist_ok=True)

    errors: list[str] = []
    warnings: list[str] = []
    issues: list[dict] = []
    dropped: list[dict] = []
    assigned_seen: dict[str, str] = {}
    temp_counter = 0

    for fn in CURATOR_FILES:
        p = CURATED / fn
        if not p.exists():
            errors.append(f"missing {p}")
            continue
        d = json.loads(p.read_text())
        curator = d.get("curator", fn)
        assigned = d.get("assigned_candidate_ids") or []
        for cid in assigned:
            if cid in assigned_seen:
                errors.append(f"candidate {cid} assigned to both {assigned_seen[cid]} and {curator}")
            assigned_seen[cid] = curator
            if cid not in cand_by_id:
                errors.append(f"{curator}: unknown assigned candidate {cid}")
        covered: set[str] = set()
        for iss in d.get("issues", []):
            temp_counter += 1
            cids = iss.get("source_candidate_ids") or []
            covered.update(cids)
            # augment source finding ids from candidates
            sf = list(dict.fromkeys(iss.get("source_finding_ids") or []))
            for cid in cids:
                c = cand_by_id.get(cid)
                if c:
                    sf += c.get("source_finding_ids") or []
            iss["source_finding_ids"] = list(dict.fromkeys(sf))
            iss["_curator"] = curator
            iss["_temp_id"] = iss.get("temp_id") or f"{curator}-{temp_counter}"
            for req in (
                "title",
                "severity",
                "category",
                "labels",
                "affected",
                "summary",
                "evidence",
                "reproduction",
                "expected",
                "actual",
                "proposed_fix",
                "acceptance_criteria",
            ):
                if req not in iss or iss[req] in (None, "", []):
                    errors.append(f"{curator}:{iss['_temp_id']}: missing/empty {req}")
            if iss.get("severity") not in SEV_ORDER:
                errors.append(f"{curator}:{iss['_temp_id']}: invalid severity {iss.get('severity')}")
            issues.append(iss)
        for item in d.get("dropped", []) or []:
            cid = item.get("candidate_id")
            covered.add(cid)
            dropped.append({**item, "_curator": curator})
        # merged entries may reference candidates covered by their issue
        for item in d.get("merged", []) or []:
            for cid in item.get("candidate_ids", []) or []:
                covered.add(cid)
                if cid not in cand_by_id:
                    errors.append(f"{curator}: merged unknown candidate {cid}")
        missing = sorted(set(assigned) - covered)
        if missing:
            errors.append(f"{curator}: assigned candidates not covered by issues/dropped/merged: {missing}")

    unassigned = sorted(all_cand_ids - set(assigned_seen))
    if unassigned:
        errors.append(f"candidates not assigned to any curator: {unassigned}")

    # de-dupe candidate IDs appearing in multiple final issues
    seen_issue_cand: dict[str, str] = {}
    for iss in issues:
        for cid in iss.get("source_candidate_ids", []) or []:
            if cid in seen_issue_cand:
                errors.append(
                    f"candidate {cid} appears in two issues: {seen_issue_cand[cid]} and {iss['_temp_id']}"
                )
            seen_issue_cand[cid] = iss["_temp_id"]
            if cid in {x.get("candidate_id") for x in dropped}:
                errors.append(f"candidate {cid} both in issue {iss['_temp_id']} and dropped")

    issues.sort(
        key=lambda x: (
            SEV_ORDER.get(x.get("severity"), 9),
            PRIO_ORDER.get(x.get("priority", "P2"), 9),
            x.get("category", ""),
            x["_temp_id"],
        )
    )
    # final IDs & slugs
    used_slugs: set[str] = set()
    final_issues = []
    for i, iss in enumerate(issues, start=1):
        iid = f"ISSUE-{i:03d}"
        slug = slugify(iss["title"]) or f"issue-{i}"
        base = slug
        n = 2
        while slug in used_slugs:
            slug = f"{base}-{n}"
            n += 1
        used_slugs.add(slug)
        iss["id"] = iid
        iss["slug"] = slug
        iss["priority"] = iss.get("priority") or (
            "P0" if iss["severity"] == "major" else "P1" if iss["severity"] == "medium" else "P2"
        )
        iss["draft_file"] = f"issues/drafts/{iid}-{slug}.md"
        iss["labels"] = [str(x) for x in iss.get("labels", [])]
        iss["affected"] = [str(x) for x in iss.get("affected", [])]
        iss["source_candidate_ids"] = [str(x) for x in iss.get("source_candidate_ids", [])]
        iss["acceptance_criteria"] = [str(x) for x in iss.get("acceptance_criteria", [])]
        iss.setdefault("confidence", "high")
        iss.setdefault("submit_ready", True)
        final_issues.append(iss)

    # remove old drafts and write new
    for old in DRAFTS.glob("ISSUE-*.md"):
        old.unlink()
    for iss in final_issues:
        (ROOT / iss["draft_file"]).write_text(render_md(iss))

    counts = {
        "total": len(final_issues),
        "by_severity": dict(Counter(i["severity"] for i in final_issues)),
        "by_category": dict(Counter(i["category"] for i in final_issues)),
        "by_priority": dict(Counter(i["priority"] for i in final_issues)),
        "submit_ready": sum(1 for i in final_issues if i.get("submit_ready")),
        "submit_ready_false": sum(1 for i in final_issues if not i.get("submit_ready")),
        "dropped": len(dropped),
    }
    manifest = {
        "target_repo": "continuable-intelligence/continuable-intelligence-mathematical-results",
        "status": "private-drafts",
        "generated_at": "2026-12-25",
        "counts": counts,
        "issues": [
            {
                "id": i["id"],
                "title": i["title"],
                "severity": i["severity"],
                "priority": i["priority"],
                "category": i["category"],
                "labels": i["labels"],
                "confidence": i.get("confidence", "high"),
                "submit_ready": bool(i.get("submit_ready", True)),
                "affected": i["affected"],
                "source_finding_ids": i.get("source_finding_ids", []),
                "source_candidate_ids": i["source_candidate_ids"],
                "draft_file": i["draft_file"],
                "red_team_verdict": "PENDING",
            }
            for i in final_issues
        ],
        "dropped": dropped,
        "validation": {
            "errors": errors,
            "warnings": warnings,
            "ok": not errors,
        },
    }
    (ISSUES / "issues.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")

    # README
    lines = [
        "# Private itemized issues — SOTA RESEARCH repository",
        "",
        "**Status:** private drafts only — **nothing has been submitted to GitHub**.",
        "Target: `continuable-intelligence/continuable-intelligence-mathematical-results` (open issues: 0 as of 2026-12-25).",
        "",
        f"Issues: **{counts['total']}** · severity: "
        + ", ".join(f"{k}={counts['by_severity'].get(k, 0)}" for k in ("major", "medium", "minor"))
        + f" · submit-ready: {counts['submit_ready']} · held: {counts['submit_ready_false']} · dropped: {counts['dropped']}",
        "",
        "Generated from fresh red-team/fresh-audit evidence at pinned commit "
        "`fa9259a13ae1a2f902e2bbe50e4909ff180f4154` and live site/badge checks (2026-12-25 UTC).",
        "Canonical guide-claim count: 195/202 mention independent audit; 45 carry the detailed SHA-256+axiom footnote; 150 generic-only; 7 absent.",
        "",
        "## How to use",
        "",
        "1. Review `issues/issues.json` and the drafts in `issues/drafts/`.",
        "2. Adversarial review results live in `issues/red-team/`.",
        "3. When explicitly approved, use `python3 scripts/submit_issues.py --dry-run` to preview and "
        "`python3 scripts/submit_issues.py --repo continuable-intelligence/continuable-intelligence-mathematical-results --submit --confirm-submit` to create issues.",
        "4. No credentials are embedded; `gh auth` for the submitting account is required.",
        "",
        "## Issues by severity",
        "",
    ]
    for sev in ("major", "medium", "minor"):
        rows = [i for i in final_issues if i["severity"] == sev]
        if not rows:
            continue
        lines += [
            f"### {sev.upper()} ({len(rows)})",
            "",
            "| ID | Title | Category | Priority | Submit-ready | Candidate(s) |",
            "|---|---|---|---|---|---|",
        ]
        for i in rows:
            lines.append(
                f"| [{i['id']}]({i['draft_file'].replace('issues/', '')}) | {i['title']} | {i['category']} | "
                f"{i['priority']} | {'yes' if i.get('submit_ready', True) else 'no'} | "
                f"{', '.join(i['source_candidate_ids'])} |"
            )
        lines.append("")
    lines += [
        "## Labels used",
        "",
        ", ".join(f"`{k}` ({v})" for k, v in Counter(lbl for i in final_issues for lbl in i["labels"]).most_common()),
        "",
        "## Files",
        "",
        "- `issues/issues.json` — machine manifest + validation status",
        "- `issues/drafts/ISSUE-NNN-*.md` — per-issue drafts",
        "- `issues/COVERAGE.md` — candidate → issue mapping and dropped items",
        "- `issues/red-team/` — independent review of these drafts",
        "- `issues/ISSUE_SCHEMA.md`, `issues/CURATOR_SCHEMA.md` — schemas and editorial rules",
        "",
    ]
    (ISSUES / "README.md").write_text("\n".join(lines))

    # coverage map
    cand_to_issue = {}
    for iss in final_issues:
        for cid in iss["source_candidate_ids"]:
            cand_to_issue[cid] = iss["id"]
    dropped_map = {d.get("candidate_id"): d for d in dropped}
    cov_lines = [
        "# Issue coverage map",
        "",
        f"Candidates in pool: **{len(cand_by_id)}** · mapped to issues: "
        f"**{len(cand_to_issue)}** · dropped: **{len(dropped_map)}** · "
        f"unmapped: **{len(set(cand_by_id) - set(cand_to_issue) - set(dropped_map))}**",
        "",
        "| candidate | severity | issue | title |",
        "|---|---|---|---|",
    ]
    for cid in sorted(cand_by_id):
        c = cand_by_id[cid]
        if cid in cand_to_issue:
            iid = cand_to_issue[cid]
            title = next(i["title"] for i in final_issues if i["id"] == iid)
            cov_lines.append(f"| {cid} | {c.get('severity')} | {iid} | {title} |")
        elif cid in dropped_map:
            cov_lines.append(f"| {cid} | {c.get('severity')} | dropped | {dropped_map[cid].get('reason','')} |")
        else:
            cov_lines.append(f"| {cid} | {c.get('severity')} | **UNMAPPED** | |")
    cov_lines += [
        "",
        "## Red-team corrections of prior audit",
        "",
        "All errors found in the prior `audit-sota` findings are tracked in `ERRATA.md` and `red-team/CORRECTIONS.json`; "
        "issue drafts use corrected figures (e.g., 195/45/150/7 guide split; 12 built/197 reused/1 cancelled).",
        "",
        "## Validation",
        "",
        f"- errors: {len(errors)}",
        f"- warnings: {len(warnings)}",
        "",
    ]
    (ISSUES / "COVERAGE.md").write_text("\n".join(cov_lines))

    print(
        f"issues={len(final_issues)} major={counts['by_severity'].get('major',0)} "
        f"medium={counts['by_severity'].get('medium',0)} minor={counts['by_severity'].get('minor',0)} "
        f"dropped={len(dropped)} errors={len(errors)} warnings={len(warnings)}"
    )
    for e in errors[:40]:
        print("ERROR:", e)
    for w in warnings[:20]:
        print("WARN:", w)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
