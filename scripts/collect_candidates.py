#!/usr/bin/env python3
"""Collect and schema-check all fresh-audit candidate JSONs into one pool."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAND_DIR = ROOT / "red-team" / "candidates"
OUT = ROOT / "issues" / "candidates-pool.json"

REQ = [
    "candidate_id",
    "suggested_issue_title",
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
    "confidence",
    "submit_ready",
]
SEV = {"major", "medium", "minor"}


def main() -> int:
    cands = []
    files = []
    errors = []
    seen = {}
    for p in sorted(CAND_DIR.glob("fresh-*.json")):
        try:
            d = json.loads(p.read_text())
        except Exception as exc:
            errors.append(f"{p.name}: invalid JSON: {exc}")
            continue
        files.append(p.name)
        for c in d.get("candidates", []):
            cid = c.get("candidate_id", "?")
            for k in REQ:
                if k not in c:
                    errors.append(f"{p.name}:{cid}: missing {k}")
            if str(c.get("severity", "")).lower() not in SEV:
                errors.append(f"{p.name}:{cid}: invalid severity {c.get('severity')!r}")
            if cid in seen:
                errors.append(f"duplicate candidate_id {cid} ({p.name} and {seen[cid]})")
            seen[cid] = p.name
            cands.append(
                {
                    **c,
                    "_file": p.name,
                    "_area": d.get("area"),
                }
            )
    cands.sort(key=lambda c: ({"major": 0, "medium": 1, "minor": 2}.get(c.get("severity"), 9), c.get("candidate_id", "")))
    out = {
        "meta": {
            "files": files,
            "total_candidates": len(cands),
            "by_severity": dict(Counter(c.get("severity") for c in cands)),
            "by_file": dict(Counter(c.get("_file") for c in cands)),
            "errors": errors,
        },
        "candidates": cands,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(
        f"files={len(files)} candidates={len(cands)} by_severity={out['meta']['by_severity']} "
        f"by_file={out['meta']['by_file']} errors={len(errors)}"
    )
    for e in errors[:40]:
        print("ERROR:", e)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
