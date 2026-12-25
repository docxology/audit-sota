#!/usr/bin/env python3
"""Aggregate top-level findings from audit data, method reports, and result chunks.

Writes findings.json and FINDINGS.md. Keeps source IDs and paths so every
finding remains traceable; does not silently merge distinct findings.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

AUDIT_SOURCES = [
    ("data/catalogue_integrity.json", "catalogue-integrity"),
    ("data/github_history_analysis.json", "github-history-ci"),
    ("data/lean_static_audit.json", "lean-verification"),
    ("data/site_entity_evidence.json", "site-entity"),
    ("data/citation_verification.json", "citations-provenance"),
    ("data/cross_result_audit.json", "cross-result"),
    ("data/statement_faithfulness.json", "statement-faithfulness"),
]

SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}


def norm_sev(v: object) -> str:
    s = str(v or "").strip().lower()
    if s in SEV_ORDER:
        return s
    if s.startswith("med"):
        return "medium"
    if s.startswith("hi"):
        return "high"
    if s.startswith("lo"):
        return "low"
    if s.startswith("crit"):
        return "critical"
    return "info"


def norm_conf(v: object) -> str:
    s = str(v or "").strip().lower()
    if s.startswith("hi"):
        return "high"
    if s.startswith("med"):
        return "medium"
    if s.startswith("lo"):
        return "low"
    return s or "n/a"


def as_text(v: object) -> str:
    if isinstance(v, str):
        return v.strip()
    if isinstance(v, list):
        return "; ".join(as_text(x) for x in v if x)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False)
    return ""


def extract_evidence(f: dict) -> list[str]:
    out: list[str] = []
    for key in (
        "evidence_refs",
        "evidence",
        "affected",
        "evidence_ref",
        "sources",
    ):
        v = f.get(key)
        if v is None:
            continue
        if isinstance(v, list):
            for x in v:
                if isinstance(x, (str, int, float)):
                    out.append(str(x))
                elif isinstance(x, dict):
                    out.append(
                        json.dumps(x, ensure_ascii=False)[:220]
                    )
                else:
                    out.append(str(x))
        elif isinstance(v, (str, dict)):
            if isinstance(v, dict):
                out.append(json.dumps(v, ensure_ascii=False)[:300])
            else:
                out.append(v)
    # dedupe preserving order
    seen = set()
    res = []
    for x in out:
        x = x.strip()
        if x and x not in seen:
            seen.add(x)
            res.append(x)
    return res[:12]


def normalize_findings(findings: list, source: str, scope: str) -> list[dict]:
    out = []
    for i, f in enumerate(findings or []):
        if not isinstance(f, dict):
            continue
        title = (
            f.get("title")
            or f.get("finding")
            or f.get("summary")
            or f.get("claim")
            or f.get("detail")
            or f.get("finding_id")
            or ""
        )
        detail_parts = []
        for k in ("finding", "detail", "summary", "description", "claim", "note"):
            v = f.get(k)
            if isinstance(v, str) and v.strip() and v.strip() != str(title).strip():
                detail_parts.append(v.strip())
        for k in ("alternative", "alternatives", "benign_alternatives"):
            v = f.get(k)
            if isinstance(v, list) and v:
                detail_parts.append(
                    "Alternatives: " + "; ".join(str(x) for x in v[:3])
                )
            elif isinstance(v, str) and v:
                detail_parts.append("Alternative: " + v)
        methods = (
            f.get("method_ids")
            or f.get("methods")
            or f.get("method")
            or []
        )
        if isinstance(methods, str):
            methods = [methods]
        out.append(
            {
                "id": str(f.get("id") or f.get("finding_id") or f"{source}-{i+1}"),
                "source": source,
                "scope": scope,
                "title": re.sub(r"\s+", " ", str(title))[:240],
                "detail": re.sub(r"\s+", " ", " ".join(detail_parts))[:1400],
                "severity": norm_sev(f.get("severity")),
                "confidence": norm_conf(f.get("confidence")),
                "methods": [str(x) for x in methods if x][:12],
                "evidence": extract_evidence(f),
                "next_check": str(
                    f.get("next_check") or f.get("remedy") or ""
                )[:500],
            }
        )
    return out


def main() -> int:
    all_findings: list[dict] = []
    sources_used = {}

    for rel, label in AUDIT_SOURCES:
        p = ROOT / rel
        if not p.exists():
            print(f"WARN missing {rel}")
            continue
        try:
            d = json.loads(p.read_text())
        except Exception as exc:
            print(f"WARN invalid {rel}: {exc}")
            continue
        fs = d.get("findings") if isinstance(d, dict) else None
        if not isinstance(fs, list):
            continue
        norm = normalize_findings(fs, label, "collection")
        sources_used[label] = len(norm)
        all_findings.extend(norm)

    for p in sorted((ROOT / "method-reports").glob("*.json")):
        try:
            d = json.loads(p.read_text())
        except Exception as exc:
            print(f"WARN invalid {p.name}: {exc}")
            continue
        fs = d.get("findings") if isinstance(d, dict) else None
        if not isinstance(fs, list):
            continue
        label = "method:" + p.stem
        norm = normalize_findings(fs, label, "method-report")
        sources_used[label] = len(norm)
        all_findings.extend(norm)

    # Record-level high/critical findings from consolidated result audits.
    res_path = ROOT / "results" / "result-audits.json"
    if res_path.exists():
        try:
            rd = json.loads(res_path.read_text())
            hi = []
            for rec in rd.get("records", []):
                for f in rec.get("findings", []):
                    if norm_sev(f.get("severity")) in {"high", "critical"}:
                        hi.append(
                            {
                                "id": f"{rec['id']}:{len(hi)+1}",
                                "title": f.get("finding", ""),
                                "finding": f.get("finding", ""),
                                "severity": f.get("severity"),
                                "confidence": f.get("confidence"),
                                "method_ids": f.get("method_ids", []),
                                "evidence_refs": [f.get("evidence_ref", "")],
                                "next_check": rec.get("next_check", ""),
                            }
                        )
            norm = normalize_findings(hi, "record-audit", "record")
            sources_used["record-audit(high/critical)"] = len(norm)
            all_findings.extend(norm)
        except Exception as exc:
            print(f"WARN result-audits: {exc}")

    # Highest severity first; stable sort within severity by confidence then id.
    conf_order = {"high": 0, "medium": 1, "low": 2, "n/a": 3}
    all_findings.sort(
        key=lambda f: (
            SEV_ORDER.get(f["severity"], 9),
            conf_order.get(f["confidence"], 9),
            f["source"],
            f["id"],
        )
    )

    sev_counts = Counter(f["severity"] for f in all_findings)
    src_counts = Counter(f["source"] for f in all_findings)
    out = {
        "meta": {
            "target": "SOTA RESEARCH catalogue (sotaresearch.org/catalogue.html)",
            "pinned_commit": "fa9259a13ae1a2f902e2bbe50e4909ff180f4154",
            "audit_date": "2026-12-24/25",
            "counts": {
                "total": len(all_findings),
                "by_severity": dict(sev_counts),
                "by_source": dict(src_counts),
            },
            "note": (
                "Findings retain their source IDs and may overlap across "
                "audits; duplicates are not silently merged."
            ),
        },
        "findings": all_findings,
    }
    (ROOT / "findings.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n"
    )

    lines = [
        "# Consolidated Findings Register",
        "",
        "Target: SOTA RESEARCH catalogue (https://sotaresearch.org/catalogue.html) "
        "and `continuable-intelligence/continuable-intelligence-mathematical-results` "
        "at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`.",
        "",
        f"Total findings: **{len(all_findings)}** · by severity: "
        + ", ".join(f"{k}={v}" for k, v in sorted(sev_counts.items(), key=lambda kv: SEV_ORDER.get(kv[0], 9)))
        + ".",
        "",
        "Findings below are the union of all technical audits, method reports, "
        "and high/critical per-record findings. Source IDs are preserved; "
        "overlapping findings across independent reports are left visible as "
        "convergence evidence rather than deduplicated. Machine-readable: `findings.json`.",
        "",
        "## Findings by severity",
        "",
    ]
    for sev in ("critical", "high", "medium", "low", "info"):
        rows = [f for f in all_findings if f["severity"] == sev]
        if not rows:
            continue
        lines += [
            f"### {sev.upper()} ({len(rows)})",
            "",
            "| ID | Source | Confidence | Finding | Evidence |",
            "|---|---|---|---|---|",
        ]
        for f in rows:
            txt = f["title"]
            if not txt and f.get("detail"):
                txt = f["detail"][:160]
            if f.get("detail") and f["detail"] not in txt and len(txt) < 160:
                # include a short detail hint only if title is brief
                pass
            txt = txt.replace("|", "/")[:220]
            ev = "; ".join(f["evidence"][:2]).replace("|", "/")[:180]
            lines.append(
                f"| {f['id']} | {f['source']} | {f['confidence']} | {txt} | {ev} |"
            )
        lines.append("")
    lines += [
        "## Source counts",
        "",
        "| source | findings |",
        "|---|---|",
    ]
    for s, n in sorted(src_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"| {s} | {n} |")
    lines += [
        "",
        "## Reproduce",
        "",
        "```sh",
        "python3 scripts/consolidate_findings.py",
        "```",
        "",
    ]
    (ROOT / "FINDINGS.md").write_text("\n".join(lines))
    print("findings:", len(all_findings), "by severity:", dict(sev_counts))
    return 0


if __name__ == "__main__":
    main()
