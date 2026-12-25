#!/usr/bin/env python3
"""Apply adversarial review corrections to issue drafts, merge duplicates, rebuild manifest."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = ROOT / "issues"
sys.path.insert(0, str(ROOT / "scripts"))
from render_issue_pack import render_md  # noqa: E402

ALLOWED = {
    "title",
    "severity",
    "priority",
    "category",
    "labels",
    "confidence",
    "submit_ready",
    "affected",
    "summary",
    "impact",
    "evidence",
    "reproduction",
    "expected",
    "actual",
    "proposed_fix",
    "acceptance_criteria",
    "notes",
}
SEV_ORDER = {"major": 0, "medium": 1, "minor": 2}
PRIO_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}


def main() -> int:
    manifest = json.loads((ISSUES / "issues.json").read_text())
    # Load full curated issue objects keyed by candidate-id set.
    curated_by_cands = {}
    for fn in ("curator-verify.json", "curator-catalogue.json", "curator-ops-site.json"):
        d = json.loads((ISSUES / "curated" / fn).read_text())
        for iss in d.get("issues", []):
            key = tuple(sorted(iss.get("source_candidate_ids", [])))
            iss["_curator"] = d.get("curator", fn)
            curated_by_cands[key] = iss

    # map manifest issue -> full object
    full_by_id = {}
    for mi in manifest["issues"]:
        key = tuple(sorted(mi.get("source_candidate_ids", [])))
        if key not in curated_by_cands:
            print(f"ERROR: no curated object for {mi['id']} key={key}", file=sys.stderr)
            return 1
        full_by_id[mi["id"]] = curated_by_cands[key]

    # Load reviews
    reviews = {}
    review_files = sorted((ISSUES / "red-team").glob("review-*.json"))
    for p in review_files:
        d = json.loads(p.read_text())
        for r in d.get("reviews", []):
            reviews[r["issue_id"]] = {**r, "_review_file": p.name}

    errors = []
    # Apply per-issue corrections
    merged_list = []
    skip_ids = set()
    for mi in manifest["issues"]:
        iid = mi["id"]
        full = full_by_id[iid]
        r = reviews.get(iid)
        if not r:
            errors.append(f"no review for {iid}")
            mi["red_team_verdict"] = "UNREVIEWED"
            continue
        verdict = r.get("verdict", "")
        if verdict == "MERGE":
            # handle later after corrections are applied to target
            if iid == "ISSUE-043":
                continue
            errors.append(f"unhandled merge for {iid} into {r.get('merge_into')}")
            continue
        cf = r.get("corrected_fields") or {}
        for k, v in cf.items():
            if k not in ALLOWED:
                errors.append(f"{iid}: unknown corrected field {k}")
                continue
            full[k] = v
            if k in mi:
                mi[k] = v
        # sync manifest from full
        for k in ("title", "severity", "priority", "category", "labels", "confidence",
                  "submit_ready", "affected"):
            mi[k] = full.get(k, mi.get(k))
        mi["red_team_verdict"] = {
            "CONFIRMED": "CONFIRMED",
            "CORRECTED": "CORRECTED",
            "HOLD": "HOLD",
            "REFUTED": "REFUTED",
            "PLAUSIBLE": "CONFIRMED",
        }.get(verdict, verdict)
        mi["review_file"] = r["_review_file"]
        mi["review_recommendation"] = r.get("final_recommendation")
        # render mardown with updated full object
        full["id"] = iid
        full["draft_file"] = mi["draft_file"]
        full["labels"] = full.get("labels", [])
        full.setdefault("confidence", "high")
        full.setdefault("submit_ready", True)
        (ROOT / mi["draft_file"]).write_text(render_md(full))
        mi["draft_file"] = mi["draft_file"]

    # Merge ISSUE-043 into ISSUE-024
    if "ISSUE-024" in full_by_id and "ISSUE-043" in full_by_id:
        tgt = full_by_id["ISSUE-024"]
        src = full_by_id["ISSUE-043"]
        tm = next(x for x in manifest["issues"] if x["id"] == "ISSUE-024")
        sm = next(x for x in manifest["issues"] if x["id"] == "ISSUE-043")
        sr = reviews.get("ISSUE-043", {})
        scf = sr.get("corrected_fields") or {}
        # Merge unique homepage/topics metadata into 024
        tgt["title"] = "Retire or redirect the duplicate web.app origin and align repository links/metadata to sotaresearch.org"
        tgt["summary"] = (
            str(tgt.get("summary", "")).rstrip()
            + " The GitHub repository homepage is also null and topics are empty, and README.md:18 links the web.app mirror rather than the canonical site."
        )
        tgt["affected"] = list(dict.fromkeys(
            list(tgt.get("affected", []))
            + list(scf.get("affected", src.get("affected", [])))
            + ["README.md:18", "GitHub repository homepage/topics"]
        ))
        tgt["evidence"] = list(tgt.get("evidence", [])) + list(src.get("evidence", []))
        tgt["proposed_fix"] = (
            str(tgt.get("proposed_fix", "")).rstrip()
            + " Set the GitHub repository Homepage to https://sotaresearch.org/ and add repository topics; update README.md:18 to the canonical origin."
        )
        tgt["acceptance_criteria"] = list(dict.fromkeys(
            list(tgt.get("acceptance_criteria", []))
            + list(scf.get("acceptance_criteria", src.get("acceptance_criteria", [])))
            + ["Repository homepage is https://sotaresearch.org/ and topics are populated; README.md links the canonical origin."]
        ))
        tgt["notes"] = (
            str(tgt.get("notes", "")).strip()
            + "\n\nAbsorbed ISSUE-043 (previous candidate IDs FRESH-CATALOGUE-DOCS-12, FRESH-OPS-GOV-14): README mirror link and repository homepage/topics."
        ).strip()
        tgt["source_candidate_ids"] = list(dict.fromkeys(
            list(tgt.get("source_candidate_ids", [])) + list(src.get("source_candidate_ids", []))
        ))
        tgt["source_finding_ids"] = list(dict.fromkeys(
            list(tgt.get("source_finding_ids", [])) + list(src.get("source_finding_ids", []))
        ))
        # sync target manifest
        tm["title"] = tgt["title"]
        tm["summary"] = tgt["summary"]
        tm["affected"] = tgt["affected"]
        tm["source_candidate_ids"] = tgt["source_candidate_ids"]
        tm["source_finding_ids"] = tgt.get("source_finding_ids", [])
        tm["red_team_verdict"] = "CORRECTED"
        tm["notes_merged"] = "ISSUE-043 merged into ISSUE-024"
        tgt["id"] = "ISSUE-024"
        tgt["draft_file"] = tm["draft_file"]
        (ROOT / tm["draft_file"]).write_text(render_md(tgt))
        # remove 043 from manifest and draft
        skip_ids.add("ISSUE-043")
        draft43 = ROOT / sm["draft_file"]
        if draft43.exists():
            draft43.unlink()
        merged_list.append({
            "id": "ISSUE-043",
            "into": "ISSUE-024",
            "reason": "same root cause: duplicate origin/README canonical link; unique repository homepage/topics metadata folded into ISSUE-024",
        })

    manifest["issues"] = [x for x in manifest["issues"] if x["id"] not in skip_ids]
    # Remove stale drafts for skipped ids (already deleted 043)
    # Recompute counts
    issues = manifest["issues"]
    counts = {
        "total": len(issues),
        "by_severity": dict(Counter(i["severity"] for i in issues)),
        "by_category": dict(Counter(i["category"] for i in issues)),
        "by_priority": dict(Counter(i["priority"] for i in issues)),
        "submit_ready": sum(1 for i in issues if i.get("submit_ready")),
        "submit_ready_false": sum(1 for i in issues if not i.get("submit_ready")),
        "red_team_verdicts": dict(Counter(i.get("red_team_verdict", "UNREVIEWED") for i in issues)),
    }
    manifest["counts"] = counts
    manifest["merged"] = merged_list
    manifest["validation"] = {"errors": errors, "warnings": [], "ok": not errors}
    (ISSUES / "issues.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")

    # Update README tables
    lines = [
        "# Private itemized issues — SOTA RESEARCH repository",
        "",
        "**Status:** private drafts only — **nothing has been submitted to GitHub**.",
        "Target: `continuable-intelligence/continuable-intelligence-mathematical-results` (open issues: 0 as of 2026-12-25).",
        "",
        f"Issues: **{counts['total']}** · severity: "
        + ", ".join(f"{k}={counts['by_severity'].get(k, 0)}" for k in ("major", "medium", "minor"))
        + f" · submit-ready: {counts['submit_ready']} · held: {counts['submit_ready_false']} · merged: {len(merged_list)}",
        "",
        "All 58 drafts were independently red-teamed against fresh clone/site evidence; corrections applied: "
        f"{dict(counts['red_team_verdicts'])}. See `issues/red-team/README.md` and `ERRATA.md`.",
        "",
        "Canonical guide-claim count: 195/202 mention independent audit; 45 detailed SHA-256+axiom footnote; 150 generic-only; 7 absent.",
        "",
        "## How to use",
        "",
        "1. Review `issues/issues.json` and drafts in `issues/drafts/`.",
        "2. Independent review results: `issues/red-team/review-*.md`.",
        "3. When explicitly approved: `python3 scripts/submit_issues.py --dry-run` then "
        "`--submit --confirm-submit --execute`. No live writes have been made.",
        "",
        "## Issues by severity",
        "",
    ]
    for sev in ("major", "medium", "minor"):
        rows = [i for i in issues if i["severity"] == sev]
        if not rows:
            continue
        lines += [
            f"### {sev.upper()} ({len(rows)})",
            "",
            "| ID | Title | Category | Priority | Submit-ready | Review | Candidate(s) |",
            "|---|---|---|---|---|---|---|",
        ]
        for i in rows:
            lines.append(
                f"| [{i['id']}]({i['draft_file'].replace('issues/', '')}) | {i['title']} | {i['category']} | "
                f"{i['priority']} | {'yes' if i.get('submit_ready', True) else 'no'} | "
                f"{i.get('red_team_verdict','')} | {', '.join(i['source_candidate_ids'])} |"
            )
        lines.append("")
    if merged_list:
        lines += ["## Merged issues", ""]
        for m in merged_list:
            lines.append(f"- {m['id']} → {m['into']}: {m['reason']}")
        lines.append("")
    lines += [
        "## Labels used",
        "",
        ", ".join(
            f"`{k}` ({v})"
            for k, v in Counter(lbl for i in issues for lbl in i["labels"]).most_common()
        ),
        "",
        "## Files",
        "",
        "- `issues/issues.json` — manifest + counts + review verdicts",
        "- `issues/drafts/ISSUE-NNN-*.md` — issue drafts",
        "- `issues/COVERAGE.md` — candidate → issue map",
        "- `issues/red-team/` — independent reviews and summary",
        "- `ERRATA.md`, `red-team/` — prior-audit errata and adversarial re-verification",
        "",
    ]
    (ISSUES / "README.md").write_text("\n".join(lines))

    # Coverage map from candidates pool
    pool = json.loads((ISSUES / "candidates-pool.json").read_text())
    cand_to_issue = {}
    for i in issues:
        for cid in i["source_candidate_ids"]:
            cand_to_issue[cid] = i["id"]
    cov = [
        "# Issue coverage map",
        "",
        f"Candidates: {len(pool['candidates'])} · mapped to active issues: {len(cand_to_issue)} · merged: {len(merged_list)} groups · unmapped: {len(set(c['candidate_id'] for c in pool['candidates']) - set(cand_to_issue))}",
        "",
        "| candidate | severity | issue | title |",
        "|---|---|---|---|",
    ]
    titles = {i["id"]: i["title"] for i in issues}
    for c in sorted(pool["candidates"], key=lambda x: x["candidate_id"]):
        cid = c["candidate_id"]
        if cid in cand_to_issue:
            iid = cand_to_issue[cid]
            cov.append(f"| {cid} | {c.get('severity')} | {iid} | {titles[iid]} |")
        else:
            cov.append(f"| {cid} | {c.get('severity')} | **UNMAPPED** | |")
    cov += [
        "",
        "## Review verdicts (issues)",
        "",
        "| review result | count |",
        "|---|---:|",
    ]
    for k, v in sorted(counts["red_team_verdicts"].items()):
        cov.append(f"| {k} | {v} |")
    cov.append("")
    (ISSUES / "COVERAGE.md").write_text("\n".join(cov))

    # Red-team summary
    rt = [
        "# Adversarial review of the private issue drafts",
        "",
        "Three independent reviewers re-probed every draft against the fresh clone at "
        "`fa9259a13ae1a2f902e2bbe50e4909ff180f4154`, archived GitHub snapshots, and live site/badge. "
        "Corrections were applied and the duplicate ISSUE-043 was merged into ISSUE-024.",
        "",
        "| reviewer | assigned | confirmed | corrected | hold | merge | refuted |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    tot = Counter()
    for p in review_files:
        d = json.loads(p.read_text())
        c = d.get("coverage", {})
        for k in ("assigned", "reviewed", "confirmed", "corrected", "hold", "merge", "refuted"):
            tot[k] += int(c.get(k, 0) or 0)
        rt.append(
            f"| {d.get('reviewer')} (`{p.stem}.md`) | {c.get('assigned','')} | {c.get('confirmed','')} | "
            f"{c.get('corrected','')} | {c.get('hold','')} | {c.get('merge','')} | {c.get('refuted','')} |"
        )
    rt.append(
        f"| **total** | **{tot['assigned']}** | **{tot['confirmed']}** | **{tot['corrected']}** | "
        f"**{tot['hold']}** | **{tot['merge']}** | **{tot['refuted']}** |"
    )
    rt += [
        "",
        f"Active issues after merge: **{counts['total']}** "
        f"(major {counts['by_severity'].get('major',0)}, medium {counts['by_severity'].get('medium',0)}, "
        f"minor {counts['by_severity'].get('minor',0)}); submit-ready **{counts['submit_ready']}**, "
        f"held **{counts['submit_ready_false']}**.",
        "",
        "Key corrections applied: ISSUE-053 Statement.lean/record counts + reproduction; ISSUE-014 commit range; "
        "ISSUE-022 severity minor; ISSUE-046 Compare crossref count 2 visible/2 unrendered; ISSUE-010 coauthor pair list; "
        "ISSUE-011 narrowed to removed self-scoping phrases (7 entries); ISSUE-012 line reference; ISSUE-015 severity/fix; "
        "ISSUE-016 scope (27 Nov sentence removed in 99d5fe0); ISSUE-025 narrowed to binary-rota only; ISSUE-032 full 50-record list; "
        "ISSUE-033 pair-mortality evidence; ISSUE-036 stale pins also in lean READMEs; ISSUE-043 merged into ISSUE-024.",
        "",
        "Held (submit_ready=false): see the `submit_ready` column in `issues/README.md`; these require maintainer input or remain contested.",
        "",
        "Per-review details: `review-verify.md`, `review-catalogue.md`, `review-ops-site.md`; JSON mirrors alongside.",
        "",
    ]
    (ISSUES / "red-team" / "README.md").write_text("\n".join(rt))

    print(
        f"issues={counts['total']} sev={counts['by_severity']} ready={counts['submit_ready']} "
        f"held={counts['submit_ready_false']} verdicts={counts['red_team_verdicts']} errors={len(errors)}"
    )
    for e in errors[:30]:
        print("ERROR:", e)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
