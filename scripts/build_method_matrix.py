#!/usr/bin/env python3
"""Build the 100-method CogSecSkills coverage matrix from method reports.

Reads data/cogsecskills_inventory.json and method-reports/*.json (+ .md fallback),
writes data/method_coverage.json and METHOD_MATRIX.md, and reports methods with
no application record.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INV = ROOT / "data" / "cogsecskills_inventory.json"
REPORTS = ROOT / "method-reports"
OUT_JSON = ROOT / "data" / "method_coverage.json"
OUT_MD = ROOT / "METHOD_MATRIX.md"

METHOD_RE = re.compile(
    r"\b(?:sat|cognitive_security|critical_review|osint_integrity|"
    r"counterintelligence|information_environment|research_methods)"
    r"\.[a-z0-9_]+\b"
)


def first_str(vals: list[object]) -> str:
    for v in vals:
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


def extract_method_entries(obj: object) -> list[dict]:
    """Find method-entry dicts anywhere in a report JSON."""
    found: list[dict] = []

    def walk(node: object) -> None:
        if isinstance(node, dict):
            # candidate method entry: has an id/name-like key or explicit
            # applicability/method_id fields
            keys = set(node.keys())
            if keys & {
                "method_id",
                "applicability",
                "method",
                "method_name",
            } or (
                "id" in keys
                and any(
                    isinstance(node.get(k), str) and METHOD_RE.search(node[k])
                    for k in ("id", "name", "method_id", "method")
                )
            ):
                text = json.dumps(node, ensure_ascii=False)
                mids = sorted(set(METHOD_RE.findall(text)))
                # Prefer direct keys.
                direct = []
                for k in ("method_id", "method", "name", "id"):
                    v = node.get(k)
                    if isinstance(v, str):
                        direct.extend(METHOD_RE.findall(v))
                mid = direct[0] if direct else ""
                if not mid and len(mids) == 1:
                    mid = mids[0]
                if mid:
                    app = first_str(
                        [
                            node.get("applicability"),
                            node.get("status"),
                            node.get("verdict"),
                            node.get("applicability_verdict"),
                        ]
                    )
                    conf = first_str(
                        [node.get("confidence"), node.get("confidence_level")]
                    )
                    note = first_str(
                        [
                            node.get("applicability_note"),
                            node.get("key_finding"),
                            node.get("application"),
                            node.get("reason"),
                            node.get("note"),
                            node.get("notes"),
                            node.get("summary"),
                            node.get("finding"),
                        ]
                    )
                    found.append(
                        {
                            "method_id": mid,
                            "applicability": app,
                            "confidence": conf,
                            "note": note,
                        }
                    )
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(obj)
    return found


def main() -> int:
    inv = json.loads(INV.read_text())
    methods = inv["skills"]
    by_id = {m["id"]: m for m in methods}
    entries: dict[str, list[dict]] = defaultdict(list)
    report_methods: dict[str, list[str]] = {}

    for path in sorted(REPORTS.glob("*.json")):
        try:
            d = json.loads(path.read_text())
        except Exception as exc:
            print(f"WARN: {path.name} invalid JSON: {exc}")
            continue
        found = extract_method_entries(d)
        # dedupe within a report by method_id, merging fields
        by_mid: dict[str, dict] = {}
        for e in found:
            mid = e["method_id"]
            if mid not in by_id:
                continue
            if mid not in by_mid:
                by_mid[mid] = e
            else:
                for k in ("applicability", "confidence", "note"):
                    if not by_mid[mid].get(k) and e.get(k):
                        by_mid[mid][k] = e[k]
        report_methods[path.name] = sorted(by_mid)
        for mid, e in by_mid.items():
            e["report"] = path.name
            entries[mid].append(e)

    # Markdown fallback for methods mentioned only in prose reports.
    md_texts = {
        p.name: p.read_text(errors="replace") for p in sorted(REPORTS.glob("*.md"))
    }
    for mid in by_id:
        if entries.get(mid):
            continue
        for name, text in md_texts.items():
            if mid in text:
                entries[mid].append(
                    {
                        "method_id": mid,
                        "applicability": "mentioned_in_report",
                        "confidence": "",
                        "note": f"see {name}",
                        "report": name,
                    }
                )
                break

    coverage = []
    missing = []
    for m in methods:
        mid = m["id"]
        rows = entries.get(mid, [])
        if not rows:
            missing.append(mid)
        coverage.append(
            {
                **m,
                "covered": bool(rows),
                "applications": rows,
            }
        )

    out = {
        "library": inv.get("library"),
        "total_methods": len(methods),
        "covered_methods": sum(1 for c in coverage if c["covered"]),
        "missing_methods": missing,
        "reports": report_methods,
        "methods": coverage,
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")

    lines = [
        "# CogSecSkills method coverage matrix (100 methods)",
        "",
        f"Library: {inv.get('library')} · "
        f"coverage: **{out['covered_methods']}/{out['total_methods']}** · "
        f"missing: {len(missing)}",
        "",
        "Every method below was screened against the SOTA RESEARCH audit evidence.",
        "Reports name each technique, tie findings to sources, and mark methods as",
        "applied, limited, or not applicable with reasons. Coverage counts method",
        "application records; it does not mean every method yielded a distinct finding.",
        "",
    ]
    groups = [
        ("sat", "Structured Analytic Techniques (SAT)"),
        ("cognitive_security", "Cognitive Security"),
        ("critical_review", "Critical Review"),
        ("osint_integrity", "OSINT Integrity"),
        ("counterintelligence", "Counterintelligence"),
        ("information_environment", "Information Environment"),
        ("research_methods", "Research Methods"),
    ]
    for gid, gname in groups:
        rows = [c for c in coverage if c["group"] == gid]
        lines += [
            f"## {gname} — {len(rows)} methods",
            "",
            "| method | report(s) | applicability | confidence | application note |",
            "|---|---|---|---|---|",
        ]
        for c in rows:
            apps = c["applications"]
            if apps:
                reps = ", ".join(
                    sorted({a["report"].replace(".json", "") for a in apps})
                )
                app = "; ".join(
                    sorted({a["applicability"] or "n/a" for a in apps})
                )
                conf = "; ".join(
                    sorted({a["confidence"] for a in apps if a["confidence"]})
                )
                note = next((a["note"] for a in apps if a["note"]), "")
            else:
                reps, app, conf, note = "**MISSING**", "", "", ""
            note = re.sub(r"\s+", " ", note).replace("|", "/")[:180]
            lines.append(
                f"| `{c['id']}` — {c['name']} | {reps} | {app} | {conf or '—'} | {note} |"
            )
        lines.append("")
    lines += [
        "## Coverage validation",
        "",
        f"- Methods in inventory: {out['total_methods']}",
        f"- Methods with at least one application record: {out['covered_methods']}",
        f"- Missing: {', '.join(missing) if missing else 'none'}",
        "- Machine-readable record: `data/method_coverage.json`",
        "",
    ]
    OUT_MD.write_text("\n".join(lines))

    print(
        f"methods={len(methods)} covered={out['covered_methods']} "
        f"missing={len(missing)}"
    )
    if missing:
        print("MISSING:", ", ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
