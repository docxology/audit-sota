#!/usr/bin/env python3
"""Aggregate red-team parts and verify all 250 top-level findings were checked."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "red-team" / "parts"
FINDINGS = ROOT / "findings.json"
OUT_JSON = ROOT / "red-team" / "summary.json"
OUT_MD = ROOT / "red-team" / "SUMMARY.md"
OUT_ERRORS = ROOT / "red-team" / "errors.json"

VERDICTS = {
    "CONFIRMED",
    "CORRECTED",
    "REFUTED",
    "PLAUSIBLE",
    "UNVERIFIED",
    "DUPLICATE",
}


def main() -> int:
    findings = json.loads(FINDINGS.read_text())["findings"]
    all_ids = {f["id"] for f in findings}
    src_of = {f["id"]: f["source"] for f in findings}
    parts = []
    claimed: dict[str, dict] = {}
    dupes: list[str] = []
    errors: list[dict] = []
    verdict_counts: Counter[str] = Counter()
    errors_by_part: dict[str, int] = {}
    warnings: list[str] = []

    for p in sorted(PARTS.glob("rt-*.json")):
        data = json.loads(p.read_text())
        parts.append({"file": p.name, "part": data.get("part"), "coverage": data.get("coverage")})
        for c in data.get("claims_checked", []):
            fid = c.get("finding_id")
            v = str(c.get("verdict", "")).upper()
            if not fid:
                warnings.append(f"{p.name}: claim without finding_id")
                continue
            if v not in VERDICTS:
                warnings.append(f"{p.name}:{fid}: bad verdict {v!r}")
            if fid in claimed:
                dupes.append(fid)
            claimed[fid] = {**c, "_part": p.name, "verdict": v}
            verdict_counts[v] += 1
        errors_by_part[p.name] = len(data.get("errors_found", []))
        for e in data.get("errors_found", []):
            errors.append({**e, "_part": p.name})

    missing = sorted(all_ids - set(claimed))
    extra = sorted(set(claimed) - all_ids)
    corrections = [
        {
            "finding_id": fid,
            "source": src_of.get(fid),
            "verdict": c["verdict"],
            "original": c.get("original_claim", ""),
            "corrected": c.get("corrected_claim", ""),
            "severity_before": c.get("severity_before", ""),
            "severity_after": c.get("severity_after", ""),
            "confidence_after": c.get("confidence_after", ""),
            "evidence": c.get("evidence", []),
            "probe": c.get("probe", ""),
            "notes": c.get("notes", ""),
            "part": c.get("_part"),
        }
        for fid, c in sorted(claimed.items())
        if c["verdict"] != "CONFIRMED"
    ]
    summary = {
        "meta": {
            "total_top_level_findings": len(all_ids),
            "claims_checked": len(claimed),
            "missing_finding_ids": missing,
            "extra_finding_ids": extra,
            "duplicate_finding_ids": sorted(set(dupes)),
            "verdicts": dict(verdict_counts),
            "parts": parts,
            "errors_found_total": len(errors),
            "errors_by_part": errors_by_part,
            "warnings": warnings,
        },
        "corrections": corrections,
        "errors_found": errors,
    }
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n")
    OUT_ERRORS.write_text(
        json.dumps({"meta": summary["meta"], "errors_found": errors}, ensure_ascii=False, indent=1) + "\n"
    )

    lines = [
        "# Red-team summary of prior audit findings",
        "",
        f"Top-level findings in `findings.json`: **{len(all_ids)}** · checked: **{len(claimed)}** · "
        f"missing: **{len(missing)}** · duplicate checks: **{len(set(dupes))}**",
        "",
        "## Verdict distribution",
        "",
        "| verdict | count |",
        "|---|---:|",
    ]
    for v in ("CONFIRMED", "CORRECTED", "REFUTED", "PLAUSIBLE", "UNVERIFIED", "DUPLICATE"):
        lines.append(f"| {v} | {verdict_counts.get(v, 0)} |")
    lines += [
        "",
        "## Parts",
        "",
        "| part | assigned | checked | confirmed | corrected | refuted | plausible | unverified | duplicate | errors found |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for p in parts:
        cov = p.get("coverage") or {}
        lines.append(
            f"| `{p['file']}` | {cov.get('assigned_findings','')} | {cov.get('checked','')} | "
            f"{cov.get('confirmed','')} | {cov.get('corrected','')} | {cov.get('refuted','')} | "
            f"{cov.get('plausible','')} | {cov.get('unverified','')} | {cov.get('duplicate','')} | "
            f"{errors_by_part.get(p['file'], 0)} |"
        )
    lines += [
        "",
        "## Errors found in prior findings (aggregated)",
        "",
        "| error ID | finding IDs | error | correction | impact |",
        "|---|---|---|---|---|",
    ]
    for e in errors:
        err = str(e.get("error", "")).replace("|", "/").replace("\n", " ")[:400]
        fix = str(e.get("correction", "")).replace("|", "/").replace("\n", " ")[:400]
        imp = str(e.get("impact", "")).replace("|", "/").replace("\n", " ")[:180]
        lines.append(
            f"| {e.get('error_id','')} | {', '.join(e.get('finding_ids', []) or [])} | {err} | {fix} | {imp} |"
        )
    if not errors:
        lines.append("| — | — | — | — | — |")
    if missing or extra or dupes or warnings:
        lines += ["", "## Validation issues", ""]
        if missing:
            lines.append(f"- Missing finding IDs: {missing}")
        if extra:
            lines.append(f"- Extra finding IDs: {extra}")
        if dupes:
            lines.append(f"- Duplicate checks: {sorted(set(dupes))}")
        for w in warnings[:30]:
            lines.append(f"- {w}")
    lines.append("")
    OUT_MD.write_text("\n".join(lines))

    print(
        f"parts={len(parts)} checked={len(claimed)}/{len(all_ids)} missing={len(missing)} "
        f"dupes={len(set(dupes))} verdicts={dict(verdict_counts)} errors={len(errors)}"
    )
    if missing:
        print("MISSING:", ", ".join(missing))
    if warnings:
        print("WARNINGS:", warnings[:10])
    return 0 if not missing and not dupes else 1


if __name__ == "__main__":
    sys.exit(main())
