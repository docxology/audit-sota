#!/usr/bin/env python3
"""Final validation gate for the audit-sota repository.

Checks:
  1. Site/GitHub snapshot hash integrity and pinned commit parity.
  2. Dataset/records/chunks/result-audits coverage (202 records, 20 chunks).
  3. All required audits, method reports, and JSON files present and parseable.
  4. CogSecSkills coverage = 100/100 methods.
  5. Consolidated findings register and root documents present without placeholders.
  6. Cross-corrections: no stale 182/202 guide-count figures.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PINNED = "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"

AUDIT_MDS = [
    "audits/site-and-entity.md",
    "audits/github-history-and-ci.md",
    "audits/lean-verification.md",
    "audits/citations-and-provenance.md",
    "audits/catalogue-integrity.md",
    "audits/cross-result-consistency.md",
    "audits/statement-faithfulness.md",
    "audits/deep-scientific-audit.md",
]

AUDIT_JSONS = [
    "data/site_entity_evidence.json",
    "data/github_history_analysis.json",
    "data/lean_static_audit.json",
    "data/citation_verification.json",
    "data/catalogue_integrity.json",
    "data/cross_result_audit.json",
    "data/statement_faithfulness.json",
    "data/deep_scientific_audit.json",
]

METHOD_MDS = [
    "method-reports/sat-01-structured-mapping.md",
    "method-reports/sat-02-hypotheses-and-critique.md",
    "method-reports/cogsec-01-narrative-and-trust.md",
    "method-reports/cogsec-02-techniques-and-resilience.md",
    "method-reports/critical-review.md",
    "method-reports/osint-integrity.md",
    "method-reports/counterintelligence.md",
    "method-reports/information-environment.md",
    "method-reports/research-methods.md",
]
METHOD_JSONS = [p.replace(".md", ".json") for p in METHOD_MDS]

ROOT_DOCS = [
    "README.md",
    "METHODOLOGY.md",
    "FINDINGS.md",
    "METHOD_MATRIX.md",
    "findings.json",
    "ERRATA.md",
    "red-team/README.md",
    "red-team/summary.json",
    "issues/README.md",
    "issues/issues.json",
    "issues/COVERAGE.md",
    "results/result-audits.md",
    "results/result-audits.json",
    "results/result-flags.json",
    "results/AUDIT_SCHEMA.md",
]

checks: list[tuple[bool, str]] = []


def check(cond: bool, msg: str) -> None:
    checks.append((bool(cond), msg))


def main() -> int:
    # 1. snapshot hashes
    site_manifest = ROOT / "sources" / "site" / "MANIFEST.json"
    if site_manifest.exists():
        sm = json.loads(site_manifest.read_text())
        ok_hash = 0
        bad_hash = []
        for ent in sm.get("files", []):
            if not ent.get("sha256"):
                continue
            p = ROOT / ent["saved_as"]
            if not p.exists():
                bad_hash.append(ent["saved_as"])
                continue
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            if h == ent["sha256"]:
                ok_hash += 1
            else:
                bad_hash.append(ent["saved_as"])
        check(not bad_hash, f"site snapshot hashes match ({ok_hash} files, bad={bad_hash})")
        check(ok_hash >= 25, f"site snapshot hashed files >= 25 ({ok_hash})")
    else:
        check(False, "sources/site/MANIFEST.json missing")

    src_manifest = ROOT / "data" / "source_manifest.json"
    if src_manifest.exists():
        sm = json.loads(src_manifest.read_text())
        check(
            sm.get("pinned_commit") == PINNED and sm.get("head_matches_pinned") is True,
            "source manifest pinned commit matches and HEAD==pinned",
        )
    cat = json.loads((ROOT / "data" / "catalogue.json").read_text())
    check(cat.get("commit") == PINNED, "catalogueData.commit == pinned")
    check(len(cat.get("records", [])) == 202, "catalogue has 202 records")

    # 2. dataset + per-result coverage
    records = json.loads((ROOT / "data" / "records.json").read_text())
    check(isinstance(records, list) and len(records) == 202, "data/records.json has 202 records")
    chunk_files = sorted((ROOT / "data" / "chunks").glob("chunk-*.json"))
    check(len(chunk_files) == 20, f"20 data chunks ({len(chunk_files)})")
    cat_ids = {r["id"] for r in cat["records"]}
    chunk_ids = []
    for cf in chunk_files:
        d = json.loads(cf.read_text())
        chunk_ids += [r["id"] for r in d["records"]]
    check(len(chunk_ids) == 202 and len(set(chunk_ids)) == 202, "data chunks cover 202 unique ids")
    check(set(chunk_ids) == cat_ids, "data chunk ids equal catalogue ids")

    rfiles = sorted((ROOT / "results" / "chunks").glob("chunk-*.json"))
    check(len(rfiles) == 20, f"20 per-result chunk JSONs ({len(rfiles)})")
    md_files = sorted((ROOT / "results" / "chunks").glob("chunk-*.md"))
    check(len(md_files) == 20, f"20 per-result chunk MDs ({len(md_files)})")
    ra = json.loads((ROOT / "results" / "result-audits.json").read_text())
    meta = ra.get("meta", {})
    check(meta.get("records") == 202, "result-audits meta records=202")
    check(meta.get("validation", {}).get("ok") is True, "result-audits validation ok")
    check(
        meta.get("stats", {}).get("records_audited") == 202
        and meta.get("stats", {}).get("missing") == 0,
        "result-audits stats 202 audited / 0 missing",
    )
    ra_ids = {r["id"] for r in ra.get("records", [])}
    check(ra_ids == cat_ids, "result-audits ids equal catalogue ids")
    rec_ids = {r["id"] for r in records}
    check(rec_ids == cat_ids, "data/records ids equal catalogue ids")

    # 3. required files and JSON validity
    for rel in AUDIT_MDS + METHOD_MDS + ROOT_DOCS:
        p = ROOT / rel
        check(p.exists() and p.stat().st_size > 500, f"required file exists/non-trivial: {rel}")
    for rel in AUDIT_JSONS + METHOD_JSONS:
        p = ROOT / rel
        try:
            json.loads(p.read_text())
            check(True, f"valid JSON: {rel}")
        except Exception as exc:
            check(False, f"valid JSON: {rel} ({exc})")

    # 4. method coverage
    mc_path = ROOT / "data" / "method_coverage.json"
    if mc_path.exists():
        mc = json.loads(mc_path.read_text())
        check(mc.get("total_methods") == 100, "method coverage total=100")
        check(mc.get("covered_methods") == 100, f"method coverage covered=100 ({mc.get('covered_methods')})")
        check(mc.get("missing_methods") == [], f"no missing methods ({mc.get('missing_methods')})")
        inv = json.loads((ROOT / "data" / "cogsecskills_inventory.json").read_text())
        check(inv.get("count") == 100 and len(inv.get("skills", [])) == 100, "CogSecSkills inventory 100")
    else:
        check(False, "data/method_coverage.json missing")

    # 5. findings + placeholder scan
    fj = json.loads((ROOT / "findings.json").read_text())
    fs = fj.get("findings", [])
    check(len(fs) >= 200, f"findings register populated ({len(fs)})")
    check(any(f.get("severity") == "high" for f in fs), "findings register has high-severity findings")
    high_sources = {f.get("source") for f in fs if f.get("severity") == "high"}
    check(len(high_sources) >= 5, f"high findings span >=5 sources ({len(high_sources)})")
    placeholder = re.compile(r"\b(TODO|TBD|FIXME)\b|lorem ipsum", re.I)
    bad_placeholders = []
    for rel in AUDIT_MDS + METHOD_MDS + ["README.md", "METHODOLOGY.md", "FINDINGS.md", "METHOD_MATRIX.md"]:
        p = ROOT / rel
        if p.exists() and placeholder.search(p.read_text(errors="replace")):
            bad_placeholders.append(rel)
    check(not bad_placeholders, f"no TODO/TBD/PLACEHOLDER in reports ({bad_placeholders})")

    # 6. stale count correction check (192-whitespace scan = 194/45/149/8)
    stale = []
    for rel in AUDIT_MDS + METHOD_MDS + ["README.md"]:
        p = ROOT / rel
        if not p.exists():
            continue
        txt = p.read_text(errors="replace")
        if re.search(
            r"\b182(?:/202|\s+(?:of\s+)?202|\s+(?:guides?|PDFs?|GUIDE))",
            txt,
            re.I,
        ):
            stale.append(rel)
    check(
        not stale,
        f"no stale 182 guide-count figures ({stale})",
    )
    # README should carry reconciled counts
    rd = (ROOT / "README.md").read_text()
    check("195/202" in rd and "45/202" in rd, "README carries 195/202 and 45/202 guide counts")
    md = (ROOT / "METHODOLOGY.md").read_text()
    check(
        not re.search(r"\b(194/202|149/202|8/202)\b", rd + "\n" + md),
        "README/METHODOLOGY contain no superseded 194/149/8 guide counts",
    )
    check("ERRATA.md" in rd and "issues/README.md" in rd, "README links errata and private issue pack")

    # Red-team coverage
    rt = json.loads((ROOT / "red-team" / "summary.json").read_text())
    check(not rt["meta"].get("missing_finding_ids"), "red-team checked all 250 top-level findings")
    check(rt["meta"].get("claims_checked", 0) >= 250, "red-team claims_checked >= 250")
    check(rt["meta"].get("errors_found_total", 0) >= 60, "red-team errors_found >= 60")
    cj = ROOT / "red-team" / "CORRECTIONS.json"
    check(cj.exists(), "red-team/CORRECTIONS.json exists")

    # Issue pack
    ij = ROOT / "issues" / "issues.json"
    if ij.exists():
        im = json.loads(ij.read_text())
        check(im.get("validation", {}).get("ok") is True, "issue pack validation ok")
        check(im.get("counts", {}).get("total", 0) >= 50, f"issue pack has >=50 active issues ({im.get('counts', {}).get('total')})")
        active = im.get("issues", [])
        check(all((ROOT / x["draft_file"]).exists() for x in active), "all issue draft files exist")
        check(all(x.get("red_team_verdict") in {"CONFIRMED", "CORRECTED", "HOLD", "WITHDRAWN"} for x in active), "all issues have a red-team verdict")
        check(any(x.get("submit_ready") is False for x in active), "held issues retain submit_ready=false")
        reviews = sorted((ROOT / "issues" / "red-team").glob("review-*.json"))
        check(len(reviews) == 3, f"3 independent issue reviews present ({len(reviews)})")
        cov = (ROOT / "issues" / "COVERAGE.md").read_text()
        check("UNMAPPED" not in cov, "all issue candidates mapped or merged")
        draft_txt = "\n".join((ROOT / x["draft_file"]).read_text() for x in active)
        check("194/202" not in draft_txt and "149/202" not in draft_txt, "issue drafts use corrected guide counts")
        deep_path = ROOT / "issues" / "candidates-deep.json"
        if deep_path.exists():
            dp = json.loads(deep_path.read_text())
            dm = dp.get("meta", {})
            deep = dp.get("candidates", [])
            check(dm.get("deep_candidates", 0) >= 20, f"deep candidate collector emits >=20 ({dm.get('deep_candidates')})")
            check(dm.get("errors") == [], f"deep candidate collector errors empty ({dm.get('errors')})")
            check(len({c.get("candidate_id") for c in deep}) == len(deep), "deep candidate ids unique")
            covered = set()
            for p in sorted((ROOT / "red-team" / "candidates").glob("deep-sci*.json")):
                covered.update(json.loads(p.read_text()).get("reviewed_ids", []))
            check(cat_ids <= covered, f"deep statement slices cover all 202 catalogue ids ({len(covered & cat_ids)}/202)")
            continuation_files = [
                "red-team/candidates/validation-postpin.json",
                "red-team/candidates/validation-deep-major.json",
                "red-team/candidates/validation-deep-rest.json",
                "red-team/candidates/validation-wave2.json",
                "red-team/candidates/new-audit-pdf-remaining.json",
                "red-team/candidates/new-audit-defs-remaining.json",
                "red-team/candidates/new-audit-site-ci.json",
                "red-team/candidates/fresh-wave2-postpin.json",
                "red-team/candidates/fresh-summary-wave2.json",
                "red-team/candidates/fresh-rnt-wave2.json",
                "red-team/candidates/validation-summary-wave2.json",
                "red-team/candidates/validation-rnt-wave2.json",
            ]
            for rel in continuation_files:
                cp = ROOT / rel
                try:
                    cj = json.loads(cp.read_text())
                    check(bool(cj), f"continuation validation valid: {rel}")
                except Exception as exc:
                    check(False, f"continuation validation valid: {rel} ({exc})")
            check(im.get("counts", {}).get("total", 0) >= 95, f"continuation issue count integrated ({im.get('counts', {}).get('total')})")
            pdfrem = json.loads((ROOT / "red-team/candidates/new-audit-pdf-remaining.json").read_text())
            defrem = json.loads((ROOT / "red-team/candidates/new-audit-defs-remaining.json").read_text())
            check(len(pdfrem.get("reviewed_ids", [])) >= 159, "remaining PDF slice covers 159 records")
            check(len(defrem.get("reviewed_ids", [])) >= 151, "remaining definitions slice covers 151 records")
        else:
            check(False, "issues/candidates-deep.json missing")
    else:
        check(False, "issues/issues.json missing")

    passed = sum(1 for ok, _ in checks if ok)
    failed = [(msg) for ok, msg in checks if not ok]
    for ok, msg in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {msg}")
    print("=" * 72)
    print(f"checks passed: {passed}   failures: {len(failed)}")
    print("VERDICT:", "PASS" if not failed else "FAIL")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
