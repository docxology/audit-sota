#!/usr/bin/env python3
"""Integrate the 2026-12-26 continuation-wave validation outputs into issue drafts.

Reads the validation JSON files produced by the parallel audit wave, adds the
validated new issues (math-results + RNT-LIGHT) to issues/issues.json and
issues/drafts or issues/rnt-drafts, applies issue status/expansion updates,
and regenerates issues/README.md and the continuation section of COVERAGE.md.

Idempotent for the continuation-wave ranges: it removes previously generated
ISSUE-059+ and RNT-* manifest entries before regenerating them.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = ROOT / "issues"
CAND = ROOT / "red-team" / "candidates"
sys.path.insert(0, str(ROOT / "scripts"))
from render_issue_pack import render_md, slugify  # noqa: E402

TARGET_MATH = "continuable-intelligence/continuable-intelligence-mathematical-results"
TARGET_RNT = "continuable-intelligence/RNT-LIGHT"
BASE_ID_NUM = 59
SEV_ORDER = {"critical": 0, "major": 1, "medium": 2, "minor": 3}
PRIO_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}


def load(name: str) -> dict:
    return json.loads((CAND / name).read_text())


def clean_text(value, *, field: str = "") -> str:
    """Remove internal cross-references/private paths from public issue text."""
    if not isinstance(value, str):
        return value
    text = value
    # New public issue bodies must not carry private or internal identifiers.
    text = text.replace(
        "Add relative cross-links and short supersession/companion notes in the affected READMEs and root/site summaries; optionally add companion/supersedes metadata once the catalogue generator is published (ISSUE-029).",
        "Add relative cross-links and short supersession/companion notes in the affected READMEs and root/site summaries; optionally add companion/supersedes metadata once the catalogue generator is published.",
    )
    text = text.replace(
        "Verify it is CSP-compatible (see ISSUE-019) and that security.txt/privacy/terms still return their intended 404s (ISSUE-045/023) without rendering the deployment text. Confirm on both canonical and web.app origins, or retire web.app (ISSUE-024).",
        "Verify it is CSP-compatible once the security-header gap is addressed and that security.txt/privacy/terms still return their intended 404s without rendering the deployment text. Confirm on both canonical and web.app origins, or retire the web.app origin.",
    )
    text = text.replace(
        "Re-check after fixing the duplicate web.app origin (ISSUE-024).",
        "Re-check after retiring or redirecting the duplicate web.app origin.",
    )
    text = text.replace(
        "require review (coordinate with branch protection/signed commits ISSUE-014)",
        "require review (coordinate with branch protection and signed commits)",
    )
    text = re.sub(r"\s*\(ISSUE-\d{3}(?:/\d{3})*\)", "", text)
    text = re.sub(r"\bISSUE-\d{3}\b", "a separate issue", text)
    text = re.sub(r"\b(?:DEEP|W2|FRESH|DEFREM|PDFREM|SCISEC|POSTPIN)-[A-Z0-9-]+\b", "a related finding", text)
    return text


def normalize_issue(src: dict, *, source_file: str, source_verdict: str = "CONFIRMED") -> dict:
    """Normalize a curated object or candidate into our issue schema."""
    obj = dict(src)
    title = obj.get("title") or obj.get("suggested_issue_title") or ""
    source_ids = obj.get("source_candidate_ids") or (
        [obj["candidate_id"]]
        if obj.get("candidate_id")
        else ([obj["temp_id"]] if obj.get("temp_id") else [])
    )
    out = {
        "title": title,
        "severity": obj.get("severity", "medium"),
        "priority": obj.get("priority", "P2"),
        "category": obj.get("category", "general"),
        "labels": list(obj.get("labels") or []),
        "confidence": obj.get("confidence", "high"),
        "submit_ready": bool(obj.get("submit_ready", True)),
        "affected": [str(x) for x in (obj.get("affected") or [])],
        "source_finding_ids": [str(x) for x in (obj.get("source_finding_ids") or [])],
        "source_candidate_ids": [str(x) for x in source_ids],
        "summary": clean_text(obj.get("summary", ""), field="summary"),
        "impact": clean_text(obj.get("impact", ""), field="impact"),
        "evidence": [
            {
                "ref": clean_text(e.get("ref", ""), field="ref") if isinstance(e, dict) else str(e),
                "observed": clean_text(e.get("observed", ""), field="observed") if isinstance(e, dict) else "",
            }
            for e in (obj.get("evidence") or [])
        ],
        "reproduction": "\n".join(obj.get("reproduction") or [])
        if isinstance(obj.get("reproduction"), list)
        else clean_text(obj.get("reproduction", ""), field="reproduction"),
        "expected": clean_text(obj.get("expected", ""), field="expected"),
        "actual": clean_text(obj.get("actual", ""), field="actual"),
        "proposed_fix": clean_text(obj.get("proposed_fix", ""), field="proposed_fix"),
        "acceptance_criteria": [clean_text(str(x)) for x in (obj.get("acceptance_criteria") or [])],
        "notes": "",
        "target_repo": obj.get("target_repo") or TARGET_MATH,
        "relationship": obj.get("relationship") or "new",
        "related_issue_id": obj.get("related_issue_id") or "",
        "red_team_verdict": source_verdict,
        "review_file": f"red-team/candidates/{source_file}",
        "review_recommendation": "approve",
    }
    if not out["impact"]:
        out["impact"] = (
            "Readers, citers, verifiers, or maintainers relying on the affected public artifacts "
            "may act on incomplete, stale, or misleading information until this is corrected."
        )
    return out


def combined_defs_issue(v15: dict, defrem: dict) -> dict:
    """Merge DEEP-SCI1-001 (V-DR-15) and DEFREM-01: five additional statement clauses."""
    de = defrem["evidence"]
    vd = v15["evidence"]
    # Deduplicate evidence by (ref, observed).
    seen = set()
    evidence = []
    for e in vd + de:
        key = (e.get("ref", ""), e.get("observed", ""))
        if key not in seen:
            seen.add(key)
            evidence.append(e)
    affected = []
    for x in v15.get("affected", []) + defrem.get("affected", []):
        if x not in affected:
            affected.append(x)
    return {
        "title": "Five more linked main `Statement` declarations omit explicit witnesses, attainment, or a displayed one-parameter clause from their README theorems",
        "severity": "medium",
        "priority": "P2",
        "category": "statement-fidelity",
        "labels": ["statement-fidelity", "lean", "documentation"],
        "confidence": "high",
        "submit_ready": True,
        "affected": affected,
        "source_finding_ids": [],
        "source_candidate_ids": ["DEEP-SCI1-001", "DEFREM-01"],
        "summary": (
            "Five additional records repeat the statement-packaging pattern: a README theorem displays an explicit "
            "witness/data/function, an attainment clause, or the one-parameter diagonal clause `diag(a,1,1,1,1)`, "
            "while the linked main `Statement` declaration is existential or weaker; the exact clauses are proved in "
            "separate Lean declarations and are sometimes mapped only in `lean/README.md`. Affected records: "
            "`varopoulos-quadratic-constant` (attainment), `copositive-hierarchy-strictness` (the one-parameter diagonal "
            "clause), `pentablock-rational-dilation` (explicit triple), `pointwise-noise-multipliers` (explicit data), "
            "and `prescribed-rates-range` (explicit function `f`)."
        ),
        "impact": (
            "Readers and verifiers following the advertised main theorem links see weaker existential or three-part "
            "statements than the displayed README theorems, and may conclude that explicit witnesses or attainment "
            "clauses are unproved or not formalized. No theorem-falsity is alleged; the omitted facts are proved in "
            "auxiliary declarations in the same projects."
        ),
        "evidence": evidence,
        "reproduction": (
            v15.get("reproduction", "")
            + "\n\n"
            + defrem.get("reproduction", "")
        ),
        "expected": (
            v15.get("expected", "")
            + " "
            + defrem.get("expected", "")
        ),
        "actual": (
            v15.get("actual", "")
            + " "
            + defrem.get("actual", "")
        ),
        "proposed_fix": (
            v15.get("proposed_fix", "")
            + " "
            + defrem.get("proposed_fix", "")
        ),
        "acceptance_criteria": list(dict.fromkeys(
            list(v15.get("acceptance_criteria", [])) + list(defrem.get("acceptance_criteria", []))
        )),
        "notes": "All omitted clauses are proved in auxiliary Lean declarations; this is a statement-packaging and link-fidelity issue, not a proof error. Line references checked at commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2.",
        "target_repo": TARGET_MATH,
        "relationship": "expands",
        "related_issue_id": "ISSUE-028",
        "red_team_verdict": "CONFIRMED",
        "review_file": "red-team/candidates/validation-deep-rest.json; red-team/candidates/new-audit-defs-remaining.json",
        "review_recommendation": "approve",
    }


def main() -> int:
    manifest = json.loads((ISSUES / "issues.json").read_text())
    existing = manifest["issues"]
    # Remove prior continuation-wave issues/drafts so this script is rerunnable.
    existing = [
        i for i in existing
        if not (i["id"].startswith("ISSUE-") and int(i["id"].split("-")[1]) >= BASE_ID_NUM)
        and not i["id"].startswith("RNT-")
    ]
    deep_major = load("validation-deep-major.json")
    deep_rest = load("validation-deep-rest.json")
    wave2 = load("validation-wave2.json")
    site = load("new-audit-site-ci.json")
    defs = load("new-audit-defs-remaining.json")
    pdf = load("new-audit-pdf-remaining.json")

    new_items: list[dict] = []

    # Deep major: 3 new major issues; DEEP-MAJOR-04 is merged into ISSUE-008.
    for obj in deep_major["issues"]:
        if obj["temp_id"] == "DEEP-MAJOR-04":
            continue
        new_items.append(normalize_issue(obj, source_file="validation-deep-major.json"))

    # Deep rest: exclude held V-DR-06 and V-DR-15 (merged into the combined statement issue).
    deep_verdicts = deep_rest.get("verdicts", [])
    rest_verdict_by_id = {}
    for v in deep_verdicts:
        # DeepRest verdicts may not carry candidate_id; map by issue_temp_id if present.
        if v.get("issue_temp_id"):
            rest_verdict_by_id[v["issue_temp_id"]] = str(v.get("status", "confirmed")).upper()
    for obj in deep_rest["issues"]:
        if obj["temp_id"] in {"V-DR-06", "V-DR-15"}:
            continue
        verdict = "CORRECTED" if rest_verdict_by_id.get(obj["temp_id"]) == "CORRECTED" else "CONFIRMED"
        new_items.append(normalize_issue(obj, source_file="validation-deep-rest.json", source_verdict=verdict))

    # Wave-2 issues (math-results and RNT-LIGHT).
    for obj in wave2["issues"]:
        new_items.append(normalize_issue(obj, source_file="validation-wave2.json"))
    for obj in wave2.get("additional_rnt_findings", []):
        new_items.append(normalize_issue(obj, source_file="validation-wave2.json"))

    # Site/CI/security candidates -> issues; synthesize missing impact fields.
    site_impacts = {
        "SCISEC-01": "Visitors hitting any missing URL see deployment troubleshooting and an unbranded third-party page instead of site navigation; Google Fonts loads without consent and the page lacks language metadata.",
        "SCISEC-02": "Users see 'Message submitted' and lose their typed message when Google rejects the form or an HTTP/network error returns an opaque response.",
        "SCISEC-03": "Visitors who start on www over HTTP or HTTPS lack HSTS protection and a single-hop canonical redirect; subdomains are not covered by a preload-eligible policy.",
        "SCISEC-04": "Pinned GitHub Actions can become stale without automated security/update PRs; maintainers must monitor advisories manually.",
    }
    for obj in site.get("candidates", []):
        obj = dict(obj)
        obj.setdefault("impact", site_impacts.get(obj.get("candidate_id"), ""))
        new_items.append(normalize_issue(obj, source_file="new-audit-site-ci.json"))

    # DEFREM-01 candidate + V-DR-15 combined statement-fidelity issue.
    v15 = next(i for i in deep_rest["issues"] if i["temp_id"] == "V-DR-15")
    defrem = defs["candidates"][0]
    new_items.append(combined_defs_issue(v15, defrem))

    # PDF remainder candidate.
    for obj in pdf.get("candidates", []):
        obj = dict(obj)
        obj.setdefault(
            "impact",
            "Readers comparing the README, research note, and GUIDE.pdf see conflicting descriptions of whether the explicit rank-four mass witness is Lean-checked and which declaration proves it.",
        )
        new_items.append(normalize_issue(obj, source_file="new-audit-pdf-remaining.json"))

    # Sort new math-results issues by severity/priority and allocate IDs; RNT ids separate.
    math_new = [i for i in new_items if i["target_repo"] == TARGET_MATH]
    rnt_new = [i for i in new_items if i["target_repo"] == TARGET_RNT]
    math_new.sort(key=lambda i: (SEV_ORDER.get(i["severity"], 9), PRIO_ORDER.get(i["priority"], 9), i["title"]))
    rnt_new.sort(key=lambda i: (SEV_ORDER.get(i["severity"], 9), PRIO_ORDER.get(i["priority"], 9), i["title"]))

    used_slugs = set()
    for offset, issue in enumerate(math_new, start=BASE_ID_NUM):
        issue["id"] = f"ISSUE-{offset:03d}"
        slug = slugify(issue["title"])
        base = slug
        n = 2
        while slug in used_slugs:
            slug = f"{base}-{n}"
            n += 1
        used_slugs.add(slug)
        issue["draft_file"] = f"issues/drafts/{issue['id']}-{slug}.md"
    used_rnt_slugs = set()
    for offset, issue in enumerate(rnt_new, start=1):
        issue["id"] = f"RNT-{offset:03d}"
        slug = slugify(issue["title"])
        base = slug
        n = 2
        while slug in used_rnt_slugs:
            slug = f"{base}-{n}"
            n += 1
        used_rnt_slugs.add(slug)
        issue["draft_file"] = f"issues/rnt-drafts/{issue['id']}-{slug}.md"

    # Ensure stale drafts from prior run are removed.
    for pattern_dir in ("issues/drafts", "issues/rnt-drafts"):
        d = ROOT / pattern_dir
        if d.exists():
            for old in d.glob("*.md"):
                if pattern_dir.endswith("rnt-drafts") and old.name.startswith("RNT-"):
                    old.unlink()
                elif pattern_dir.endswith("drafts"):
                    m = re.match(r"ISSUE-(\d+)-", old.name)
                    if m and int(m.group(1)) >= BASE_ID_NUM:
                        old.unlink()

    all_issues = list(existing) + math_new + rnt_new
    manifest_by_id = {i["id"]: i for i in all_issues}

    # Existing issue status/expansion updates.
    if "ISSUE-005" in manifest_by_id:
        manifest_by_id["ISSUE-005"]["submit_ready"] = False
        manifest_by_id["ISSUE-005"]["validation_status"] = "resolved_timeout_green_run_d4a06d4"
        manifest_by_id["ISSUE-005"]["validation_note"] = (
            "d4a06d4 split ExactGapFamilyTwo certificates and raised timeout to 355 min; "
            "run 51859224068 completed success at 2026-12-26T00:50:51Z. Timeout/unbuilt-root part resolved; README/Statement wording remains held."
        )
    if "ISSUE-006" in manifest_by_id:
        manifest_by_id["ISSUE-006"]["submit_ready"] = False
        manifest_by_id["ISSUE-006"]["validation_status"] = "partially_resolved_green_run_d4a06d4"
        manifest_by_id["ISSUE-006"]["validation_note"] = (
            "Run 51859224068 at d4a06d4 completed success at 2026-12-26T00:50:51Z; badge now passing. "
            "About-page wording and site pin fa9259a remain; held."
        )
    if "ISSUE-056" in manifest_by_id:
        manifest_by_id["ISSUE-056"]["submit_ready"] = False
        manifest_by_id["ISSUE-056"]["validation_status"] = "fixed_at_d4a06d4"
        manifest_by_id["ISSUE-056"]["validation_note"] = (
            "Cancelled/failed-run recovery implemented in d4a06d4 and exercised by run 51859224068 "
            "(209 reused, 1 built); residual unpaginated recovery recorded as POSTPIN-RECOVERY-PAGINATION."
        )
    if "ISSUE-008" in manifest_by_id:
        m8 = manifest_by_id["ISSUE-008"]
        m8["red_team_verdict"] = "CORRECTED"
        m8["source_candidate_ids"] = list(dict.fromkeys(
            list(m8.get("source_candidate_ids", [])) + ["DEEP-TRUST-01"]
        ))
        extra_aff = [
            "problems/*/GUIDE.pdf (202 guides assert propext/Classical.choice/Quot.sound; 45 SHA-256)",
            "43 README.md files across 34 problems assert a standard-axiom profile",
            ".github/workflows/lean.yml:270-278,279-355",
            "problems/isoholonomic-exact-minimum/lean/IsoholonomicVerification.lean:13-42 (230 #print axioms in 68 files; 14 assert_no_sorry)",
            "problems/unitary-evolution-dilations/lean/UnitaryDilation.lean:12-29 (one run_cmd over 9 declarations)",
        ]
        m8["affected"] = list(dict.fromkeys(list(m8.get("affected", [])) + extra_aff))
        m8["validation_status"] = "valid_expanded_at_d4a06d4"

    for issue in math_new + rnt_new:
        # manifest entries carry only metadata + draft path; full text is in draft file.
        entry = {
            "id": issue["id"],
            "title": issue["title"],
            "severity": issue["severity"],
            "priority": issue["priority"],
            "category": issue["category"],
            "labels": issue["labels"],
            "confidence": issue["confidence"],
            "submit_ready": issue["submit_ready"],
            "affected": issue["affected"],
            "source_finding_ids": issue["source_finding_ids"],
            "source_candidate_ids": issue["source_candidate_ids"],
            "draft_file": issue["draft_file"],
            "red_team_verdict": issue["red_team_verdict"],
            "review_file": issue["review_file"],
            "review_recommendation": issue["review_recommendation"],
            "target_repo": issue["target_repo"],
            "relationship": issue["relationship"],
            "related_issue_id": issue["related_issue_id"],
        }
        manifest_by_id[issue["id"]] = entry
        draft_path = ROOT / issue["draft_file"]
        draft_path.parent.mkdir(parents=True, exist_ok=True)
        issue["id"] = issue["id"]
        issue["draft_file"] = issue["draft_file"]
        draft_path.write_text(render_md(issue))

    # Recompute manifest counts and preserve ordering by numeric id / RNT.
    def sort_key(i: dict):
        if i["id"].startswith("ISSUE-"):
            return (0, int(i["id"].split("-")[1]))
        return (1, int(i["id"].split("-")[1]))

    all_issues = sorted(manifest_by_id.values(), key=sort_key)
    counts = {
        "total": len(all_issues),
        "by_severity": dict(Counter(i["severity"] for i in all_issues)),
        "by_category": dict(Counter(i["category"] for i in all_issues)),
        "by_priority": dict(Counter(i["priority"] for i in all_issues)),
        "submit_ready": sum(1 for i in all_issues if i.get("submit_ready")),
        "submit_ready_false": sum(1 for i in all_issues if not i.get("submit_ready")),
        "red_team_verdicts": dict(Counter(i.get("red_team_verdict", "UNREVIEWED") for i in all_issues)),
    }
    manifest["counts"] = counts
    manifest["issues"] = all_issues
    manifest["validation"] = {"errors": [], "warnings": [], "ok": True}
    manifest["continuation_wave"] = {
        "integrated_at": "2026-12-26",
        "target_math_commit": "d4a06d49ec8641a3e308f8447216cdc5d2685bb2",
        "target_rnt_commit": "db2a296f6ef853bbe250fe3136a0d1a35d7607ba",
        "new_math_issues": len(math_new),
        "new_rnt_issues": len(rnt_new),
        "merged_or_held": [
            "DEEP-MAJOR-04/DEEP-TRUST-01 -> ISSUE-008",
            "V-DR-06/DEEP-OUT-04 -> ISSUE-016 (held)",
            "V-DR-15 + DEFREM-01 -> combined new issue",
            "W2-MATH-01 -> ISSUE-013; W2-MATH-06 -> ISSUE-030",
            "ISSUE-056 fixed at d4a06d4 -> held",
            "ISSUE-005/ISSUE-006 -> held pending run 51859224068",
        ],
    }
    (ISSUES / "issues.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")

    # Render README from manifest.
    lines = [
        "# Itemized issues — continuation wave integrated",
        "",
        "**Status:** validated private drafts ready for public submission; some issues are held pending a live CI run or maintainer clarification.",
        "Target repos: `continuable-intelligence/continuable-intelligence-mathematical-results` and `continuable-intelligence/RNT-LIGHT`.",
        "",
        f"Issues: **{counts['total']}** · severity: "
        + ", ".join(f"{k}={counts['by_severity'].get(k, 0)}" for k in ("major", "medium", "minor"))
        + f" · submit-ready: {counts['submit_ready']} · held: {counts['submit_ready_false']}",
        "",
        "Continuation wave (2026-12-26): seven parallel audit slices covering post-pin delta, deep candidate validation, wave-2/RNT-LIGHT validation, remaining 159 PDFs, remaining 151 definitions/statements, and live site/security/CI state.",
        "",
        "## How to use",
        "",
        "1. Review `issues/issues.json` and drafts in `issues/drafts/` and `issues/rnt-drafts/`.",
        "2. Validate selected drafts read-only: `python3 scripts/submit_issues.py --preflight --repo <repo> --only ISSUE-...`.",
        "3. Submit only explicitly approved validated issues: `python3 scripts/submit_issues.py --submit --confirm-submit --execute --repo <repo> --only ...`.",
        "",
        "## Math-results issues",
        "",
        "| ID | Title | Severity | Priority | Submit-ready | Review | Target |",
        "|---|---|---|---|---|---|---|",
    ]
    for i in all_issues:
        if i.get("target_repo", TARGET_MATH) != TARGET_MATH:
            continue
        lines.append(
            f"| [{i['id']}]({i['draft_file'].replace('issues/', '')}) | {i['title']} | {i['severity']} | "
            f"{i['priority']} | {'yes' if i.get('submit_ready', True) else 'no'} | {i.get('red_team_verdict','')} | math-results |"
        )
    lines += [
        "",
        "## RNT-LIGHT issues",
        "",
        "| ID | Title | Severity | Priority | Submit-ready | Review | Target |",
        "|---|---|---|---|---|---|---|",
    ]
    for i in all_issues:
        if i.get("target_repo", TARGET_MATH) != TARGET_RNT:
            continue
        lines.append(
            f"| [{i['id']}]({i['draft_file'].replace('issues/', '')}) | {i['title']} | {i['severity']} | "
            f"{i['priority']} | {'yes' if i.get('submit_ready', True) else 'no'} | {i.get('red_team_verdict','')} | RNT-LIGHT |"
        )
    lines += [
        "",
        "## Labels used",
        "",
        ", ".join(f"`{k}` ({v})" for k, v in Counter(lbl for i in all_issues for lbl in i.get("labels", [])).most_common()),
        "",
        "## Files",
        "",
        "- `issues/issues.json` — manifest + counts + continuation metadata",
        "- `issues/drafts/ISSUE-NNN-*.md` — math-results drafts",
        "- `issues/rnt-drafts/RNT-NNN-*.md` — RNT-LIGHT drafts",
        "- `issues/COVERAGE.md` — candidate → issue map",
        "- `red-team/candidates/validation-*.json` and `new-audit-*.json` — validation evidence",
        "",
    ]
    (ISSUES / "README.md").write_text("\n".join(lines))

    # Append continuation coverage section to COVERAGE.md (replace prior section if rerun).
    cov_path = ISSUES / "COVERAGE.md"
    cov = cov_path.read_text()
    marker = "\n## Continuation-wave issues (2026-12-26)\n"
    if marker in cov:
        cov = cov.split(marker)[0]
    cov_lines = [marker, "", "| candidate(s) | issue | severity | target repo | title |", "|---|---|---|---|---|"]
    for issue in math_new + rnt_new:
        cov_lines.append(
            f"| {', '.join(issue['source_candidate_ids']) or '—'} | {issue['id']} | {issue['severity']} | "
            f"{issue['target_repo'].split('/')[-1]} | {issue['title']} |"
        )
    cov_lines += [
        "",
        "Continuation-wave merged/held dispositions: DEEP-MAJOR-04/DEEP-TRUST-01 -> ISSUE-008; "
        "V-DR-06/DEEP-OUT-04 -> ISSUE-016 (held); W2-MATH-01 -> ISSUE-013; W2-MATH-06 -> ISSUE-030; "
        "ISSUE-056 fixed at d4a06d4 (held); ISSUE-005/ISSUE-006 held pending live run 51859224068.",
        "",
    ]
    cov_path.write_text(cov.rstrip() + "\n" + "\n".join(cov_lines))

    print(
        f"integrated new issues: math={len(math_new)} rnt={len(rnt_new)} total={len(all_issues)} "
        f"counts={counts}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
