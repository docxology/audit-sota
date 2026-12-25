#!/usr/bin/env python3
"""Validate and consolidate the 20 per-result audit chunks into one dataset.

Reads results/chunks/chunk-*.json, validates coverage/schema against
data/catalogue.json, and writes:
  - results/result-audits.json
  - results/result-flags.json
  - results/result-audits.md
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOGUE = ROOT / "data" / "catalogue.json"
CHUNKS = ROOT / "results" / "chunks"
OUT_JSON = ROOT / "results" / "result-audits.json"
OUT_FLAGS = ROOT / "results" / "result-flags.json"
OUT_MD = ROOT / "results" / "result-audits.md"

CORE_METHODS = [
    "critical_review.claim_evidence_audit",
    "critical_review.citation_integrity_review",
    "critical_review.reproducibility_assessment",
    "critical_review.logical_coherence_review",
    "osint_integrity.claim_provenance_verification",
    "research_methods.evidence_grading",
    "research_methods.analytic_confidence_assessment",
]

VERDICTS = {
    "supported",
    "supported-with-caveats",
    "minor-issues",
    "material-issues",
    "unverifiable",
}
SEVERITIES = {"info", "low", "medium", "high", "critical"}
CONFIDENCES = {"high", "medium", "low"}
SUMMARY_VERDICTS = {"match", "partial", "mismatch", "unverifiable"}
CLAIM_VERDICTS = {
    "well-supported",
    "hedged-adequately",
    "overclaim",
    "underclaim",
    "unsupported",
    "not-assessable",
}
EVIDENCE_TYPES = {"lean", "citation", "proof-sketch", "pdf", "inference", "none"}
PRIORITY_ASSESSMENTS = {"hedged", "overclaim", "unverified", "well-supported", "none"}

REQUIRED = [
    "id",
    "title",
    "field",
    "date",
    "audit_verdict",
    "severity",
    "confidence",
    "one_line",
    "summary_accuracy",
    "claims",
    "lean",
    "citations",
    "reproducibility",
    "priority_claims",
    "findings",
    "strengths",
    "gaps",
    "next_check",
]


def norm(v: object) -> str:
    return str(v or "").strip().lower().replace("_", "-").replace(" ", "-")


def main() -> int:
    cat = json.loads(CATALOGUE.read_text())
    expected = {r["id"]: r for r in cat["records"]}
    errors: list[str] = []
    warnings: list[str] = []
    records: list[dict] = []
    seen: dict[str, str] = {}
    chunk_files = sorted(CHUNKS.glob("chunk-*.json"))
    if len(chunk_files) != 20:
        errors.append(f"expected 20 chunk JSON files, found {len(chunk_files)}")

    for path in chunk_files:
        try:
            d = json.loads(path.read_text())
        except Exception as exc:
            errors.append(f"{path.name}: invalid JSON: {exc}")
            continue
        chunk = d.get("chunk")
        if isinstance(chunk, int):
            chunk = f"chunk-{chunk:02d}"
        chunk = str(chunk or path.stem)
        methods = d.get("methods_applied") or []
        missing_core = [m for m in CORE_METHODS if m not in methods]
        if missing_core:
            warnings.append(
                f"{path.name}: methods_applied missing core methods: {missing_core}"
            )
        recs = d.get("records")
        if not isinstance(recs, list) or not recs:
            errors.append(f"{path.name}: records list missing/empty")
            continue
        for rec in recs:
            rid = rec.get("id", "?")
            for key in REQUIRED:
                if key not in rec:
                    errors.append(f"{path.name}:{rid}: missing required key {key}")
            if rid in seen:
                errors.append(
                    f"{path.name}:{rid}: duplicate id (also in {seen[rid]})"
                )
            seen[rid] = path.name
            if rid not in expected:
                errors.append(f"{path.name}:{rid}: id not in catalogue")
            else:
                if rec.get("title") != expected[rid]["title"]:
                    warnings.append(f"{path.name}:{rid}: title differs from catalogue")
            if norm(rec.get("audit_verdict")) not in VERDICTS:
                errors.append(
                    f"{path.name}:{rid}: invalid audit_verdict {rec.get('audit_verdict')!r}"
                )
            if norm(rec.get("severity")) not in SEVERITIES:
                errors.append(
                    f"{path.name}:{rid}: invalid severity {rec.get('severity')!r}"
                )
            if norm(rec.get("confidence")) not in CONFIDENCES:
                errors.append(
                    f"{path.name}:{rid}: invalid confidence {rec.get('confidence')!r}"
                )
            sa = rec.get("summary_accuracy") or {}
            if norm(sa.get("verdict")) not in SUMMARY_VERDICTS:
                errors.append(
                    f"{path.name}:{rid}: invalid summary_accuracy.verdict {sa.get('verdict')!r}"
                )
            claims = rec.get("claims")
            if not isinstance(claims, list) or not claims:
                errors.append(f"{path.name}:{rid}: claims must be a non-empty list")
                claims = []
            for i, c in enumerate(claims):
                if norm(c.get("verdict")) not in CLAIM_VERDICTS:
                    errors.append(
                        f"{path.name}:{rid}: claims[{i}] invalid verdict {c.get('verdict')!r}"
                    )
                et = norm(c.get("evidence_type"))
                # allow slash-separated mixed types (e.g. lean+citation)
                parts = [p for p in re.split(r"[+,/|]", et) if p]
                if not parts or any(p not in EVIDENCE_TYPES for p in parts):
                    warnings.append(
                        f"{path.name}:{rid}: claims[{i}] evidence_type {c.get('evidence_type')!r}"
                    )
                if norm(c.get("severity")) not in SEVERITIES:
                    warnings.append(
                        f"{path.name}:{rid}: claims[{i}] severity {c.get('severity')!r}"
                    )
            findings = rec.get("findings")
            if not isinstance(findings, list) or not findings:
                errors.append(f"{path.name}:{rid}: findings must be a non-empty list")
                findings = []
            for i, f in enumerate(findings):
                if norm(f.get("severity")) not in SEVERITIES:
                    warnings.append(
                        f"{path.name}:{rid}: findings[{i}] severity {f.get('severity')!r}"
                    )
                if norm(f.get("confidence")) not in CONFIDENCES:
                    warnings.append(
                        f"{path.name}:{rid}: findings[{i}] confidence {f.get('confidence')!r}"
                    )
            pa = norm((rec.get("priority_claims") or {}).get("assessment"))
            if pa and pa not in PRIORITY_ASSESSMENTS:
                warnings.append(
                    f"{path.name}:{rid}: priority assessment {pa!r}"
                )
            rec["chunk"] = chunk
            records.append(rec)

    missing_ids = sorted(set(expected) - set(seen))
    if missing_ids:
        errors.append(f"missing {len(missing_ids)} catalogue ids: {missing_ids[:10]}")

    # Order by catalogue site order; include audit for every catalogue record.
    by_id = {r["id"]: r for r in records}
    ordered = [by_id[r["id"]] for r in cat["records"] if r["id"] in by_id]

    def counts(items: list[str]) -> dict[str, int]:
        return dict(Counter(items).most_common())

    stats = {
        "records_expected": len(expected),
        "records_audited": len(ordered),
        "missing": len(missing_ids),
        "verdicts": counts([norm(r.get("audit_verdict")) for r in ordered]),
        "severities": counts([norm(r.get("severity")) for r in ordered]),
        "confidences": counts([norm(r.get("confidence")) for r in ordered]),
        "summary_accuracy": counts(
            [norm((r.get("summary_accuracy") or {}).get("verdict")) for r in ordered]
        ),
        "claims_total": sum(len(r.get("claims") or []) for r in ordered),
        "claim_verdicts": counts(
            [
                norm(c.get("verdict"))
                for r in ordered
                for c in (r.get("claims") or [])
            ]
        ),
        "findings_total": sum(len(r.get("findings") or []) for r in ordered),
        "finding_severities": counts(
            [
                norm(f.get("severity"))
                for r in ordered
                for f in (r.get("findings") or [])
            ]
        ),
        "by_field": {},
    }
    field_stats: dict[str, Counter] = defaultdict(Counter)
    for r in ordered:
        field_stats[r.get("field") or expected[r["id"]]["field"]][
            norm(r.get("audit_verdict"))
        ] += 1
    stats["by_field"] = {
        k: dict(v) for k, v in sorted(field_stats.items())
    }

    meta = {
        "target": "sotaresearch.org catalogue",
        "pinned_commit": cat["commit"],
        "records": len(ordered),
        "chunks": len(chunk_files),
        "core_methods": CORE_METHODS,
        "stats": stats,
        "validation": {
            "errors": errors,
            "warnings": warnings,
            "ok": not errors,
        },
    }
    OUT_JSON.write_text(
        json.dumps(
            {"meta": meta, "records": ordered},
            ensure_ascii=False,
            indent=1,
        )
        + "\n"
    )
    flags = [
        {
            "id": r["id"],
            "chunk": r.get("chunk"),
            "title": r["title"],
            "field": r["field"],
            "audit_verdict": r["audit_verdict"],
            "severity": r["severity"],
            "confidence": r["confidence"],
            "one_line": r["one_line"],
            "findings": r["findings"],
            "gaps": r.get("gaps", []),
            "next_check": r.get("next_check"),
        }
        for r in ordered
    ]
    OUT_FLAGS.write_text(
        json.dumps(
            {"meta": meta, "records": flags},
            ensure_ascii=False,
            indent=1,
        )
        + "\n"
    )

    lines = [
        "# Per-result audits (202 catalogue records)",
        "",
        f"Pinned commit: `{cat['commit']}` · chunks: {len(chunk_files)} · "
        f"records audited: {len(ordered)}/{len(expected)} · validation: "
        f"{'PASS' if not errors else 'FAIL'} ({len(errors)} errors, {len(warnings)} warnings)",
        "",
        "Every record was audited against the pinned README, catalogue summary, "
        "site paper text, cited sources, and Lean metadata using seven core "
        "CogSecSkills methods. Static audit only: no local Lean kernel rebuild "
        "was performed per record.",
        "",
        "> **Red-team errata (2026-12-25):** the 20 chunks and this consolidated "
        "file retain the original per-result citation-resolution and CI-coverage "
        "narratives, plus a few schema/severity/CP-reference values discovered by "
        "the adversarial re-verification. Those stale per-result claims and the "
        "corrected statuses are documented in [`../ERRATA.md`](../ERRATA.md); "
        "machine-readable corrections are in `red-team/CORRECTIONS.json`. This "
        "file is regenerated from the chunks without rewriting all 202 records.",
        "",
        "## Distribution",
        "",
        "| dimension | counts |",
        "|---|---|",
        f"| audit verdict | {stats['verdicts']} |",
        f"| severity | {stats['severities']} |",
        f"| confidence | {stats['confidences']} |",
        f"| summary accuracy | {stats['summary_accuracy']} |",
        f"| claim verdicts | {stats['claim_verdicts']} |",
        f"| finding severities | {stats['finding_severities']} |",
        "",
        "## By field",
        "",
        "| field | audit verdicts |",
        "|---|---|",
    ]
    for fld, counts_d in stats["by_field"].items():
        lines.append(f"| {fld} | {counts_d} |")
    lines += [
        "",
        "## Records with material issues",
        "",
        "| record | verdict | severity | confidence | one-line |",
        "|---|---|---|---|---|",
    ]
    material = [
        r
        for r in ordered
        if norm(r.get("audit_verdict")) in {"material-issues", "minor-issues"}
        or norm(r.get("severity")) in {"medium", "high", "critical"}
    ]
    for r in material:
        lines.append(
            f"| `{r['id']}` | {r['audit_verdict']} | {r['severity']} | "
            f"{r['confidence']} | {str(r['one_line']).replace('|', '/')} |"
        )
    if not material:
        lines.append("| — | — | — | — | — |")
    lines += [
        "",
        "## High-signal findings across records",
        "",
        "| record | severity | finding | evidence |",
        "|---|---|---|---|",
    ]
    hi = []
    for r in ordered:
        for f in r.get("findings") or []:
            if norm(f.get("severity")) in {"high", "critical"}:
                hi.append((r["id"], f))
    for rid, f in hi[:100]:
        finding = str(f.get("finding", "")).replace("|", "/").replace("\n", " ")
        ev = str(f.get("evidence_ref", "")).replace("|", "/")
        lines.append(
            f"| `{rid}` | {f.get('severity')} | {finding} | {ev} |"
        )
    if not hi:
        lines.append("| — | — | — | — |")
    lines += [
        "",
        "## Chunk files",
        "",
        "Per-chunk Markdown reports live in `results/chunks/chunk-01.md` … "
        "`chunk-20.md`; raw JSON is in `results/chunks/chunk-01.json` … "
        "`chunk-20.json`. Consolidated machine-readable data: "
        "`results/result-audits.json` and `results/result-flags.json`.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines))

    print(
        f"records={len(ordered)}/{len(expected)} chunks={len(chunk_files)} "
        f"errors={len(errors)} warnings={len(warnings)}"
    )
    for e in errors[:40]:
        print("ERROR:", e)
    for w in warnings[:20]:
        print("WARN:", w)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
