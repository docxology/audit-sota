#!/usr/bin/env python3
"""Collect wave-2 candidates (RNT-LIGHT + exhaustive math-results hunts) with schema v2."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAND_DIR = ROOT / "red-team" / "candidates"
OUT = ROOT / "issues" / "candidates-wave2.json"
DEEP_OUT = ROOT / "issues" / "candidates-deep.json"
ALL_OUT = ROOT / "issues" / "candidates-all-v2.json"
MATH_REPO = "continuable-intelligence/continuable-intelligence-mathematical-results"
RNT_REPO = "continuable-intelligence/RNT-LIGHT"

V1_FILES = {
    "fresh-catalogue-docs.json",
    "fresh-citations.json",
    "fresh-lean-ci.json",
    "fresh-math-statement.json",
    "fresh-ops-governance.json",
    "fresh-site-frontend.json",
}
WAVE2_FILES = {
    "rnt-light.json",
    "wave2-math-results.json",
}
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
SEV = {"critical", "major", "medium", "minor"}
REL = {"new", "expands", "duplicate", ""}


def main() -> int:
    cands = []
    files = []
    errors = []
    seen = {}
    for p in sorted(CAND_DIR.glob("*.json")):
        if p.name not in V1_FILES and p.name not in WAVE2_FILES and not p.name.startswith("deep-"):
            continue
        try:
            d = json.loads(p.read_text())
        except Exception as exc:
            errors.append(f"{p.name}: invalid JSON: {exc}")
            continue
        files.append(p.name)
        is_v1 = p.name in V1_FILES
        wave = "v1" if is_v1 else ("wave2" if p.name in WAVE2_FILES else "deep-sci")
        for c in d.get("candidates", []):
            cid = c.get("candidate_id", "?")
            for k in REQ:
                if k not in c:
                    errors.append(f"{p.name}:{cid}: missing {k}")
            sev = str(c.get("severity", "")).lower()
            if sev not in SEV:
                errors.append(f"{p.name}:{cid}: invalid severity {sev!r}")
            if cid in seen:
                errors.append(f"duplicate candidate_id {cid} ({p.name} and {seen[cid]})")
            seen[cid] = p.name
            target = c.get("target_repo") or (
                RNT_REPO if p.name.startswith("rnt-") or cid.startswith("RNT-") else MATH_REPO
            )
            rel = c.get("relationship", "" if is_v1 else "new")
            if rel not in REL:
                errors.append(f"{p.name}:{cid}: invalid relationship {rel!r}")
            cands.append(
                {
                    **c,
                    "target_repo": target,
                    "severity": sev,
                    "relationship": rel or "new",
                    "related_issue_id": c.get("related_issue_id") or "",
                    "_file": p.name,
                    "_wave": wave,
                    "_area": d.get("area"),
                }
            )
    cands.sort(key=lambda c: ({"critical": 0, "major": 1, "medium": 2, "minor": 3}.get(c["severity"], 9), c["candidate_id"]))
    wave2 = [c for c in cands if c["_wave"] == "wave2"]
    deep = [c for c in cands if c["_wave"] == "deep-sci"]
    meta = {
        "files": files,
        "total_candidates": len(cands),
        "wave2_candidates": len(wave2),
        "deep_candidates": len(deep),
        "by_wave": dict(Counter(c["_wave"] for c in cands)),
        "by_file": dict(Counter(c["_file"] for c in cands)),
        "by_severity": dict(Counter(c["severity"] for c in cands)),
        "wave2_by_severity": dict(Counter(c["severity"] for c in wave2)),
        "wave2_by_target": dict(Counter(c["target_repo"] for c in wave2)),
        "deep_by_severity": dict(Counter(c["severity"] for c in deep)),
        "deep_by_target": dict(Counter(c["target_repo"] for c in deep)),
        "errors": errors,
    }
    OUT.write_text(json.dumps({"meta": meta, "candidates": wave2}, ensure_ascii=False, indent=1) + "\n")
    DEEP_OUT.write_text(json.dumps({"meta": meta, "candidates": deep}, ensure_ascii=False, indent=1) + "\n")
    ALL_OUT.write_text(json.dumps({"meta": meta, "candidates": cands}, ensure_ascii=False, indent=1) + "\n")
    print(
        f"files={len(files)} all={len(cands)} wave2={len(wave2)} deep={len(deep)} "
        f"deep_sev={meta['deep_by_severity']} errors={len(errors)}"
    )
    for e in errors[:40]:
        print("ERROR:", e)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
