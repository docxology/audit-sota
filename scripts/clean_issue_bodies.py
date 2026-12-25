#!/usr/bin/env python3
"""Map internal candidate/curator IDs in issue bodies to final ISSUE IDs.

Front matter keeps candidate IDs for provenance; issue body notes become
self-contained for eventual GitHub submission.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISSUES = ROOT / "issues"


def main() -> int:
    manifest = json.loads((ISSUES / "issues.json").read_text())
    issues = manifest["issues"]
    cand_to_issue = {}
    for i in issues:
        for cid in i["source_candidate_ids"]:
            cand_to_issue[cid] = i["id"]
    # merged candidate map: 043 candidates now in 024 already included
    # temp-id map from curated files using candidate sets
    temp_to_issue = {}
    candsets = {tuple(sorted(i["source_candidate_ids"])): i["id"] for i in issues}
    for fn in ("curator-verify.json", "curator-catalogue.json", "curator-ops-site.json"):
        d = json.loads((ISSUES / "curated" / fn).read_text())
        for iss in d.get("issues", []):
            key = tuple(sorted(iss.get("source_candidate_ids", [])))
            iid = candsets.get(key)
            if not iid:
                mapped = {cand_to_issue.get(c) for c in iss.get("source_candidate_ids", [])}
                mapped.discard(None)
                if len(mapped) == 1:
                    iid = mapped.pop()
            if iid:
                temp_to_issue[iss.get("temp_id", "")] = iid
    # Also map old ISSUE-043 -> ISSUE-024
    issue_alias = {"ISSUE-043": "ISSUE-024"}

    # Ordered replacements: candidate ids, temp ids, issue aliases
    repl = {}
    for cid, iid in cand_to_issue.items():
        repl[cid] = iid
    for tid, iid in temp_to_issue.items():
        if tid:
            repl[tid] = iid
    # token pattern (avoid replacing inside ISSUE-xxx)
    keys = sorted(repl.keys(), key=len, reverse=True)
    token_re = re.compile(
        r"(?<!ISSUE-)(?<![\w-])(" + "|".join(re.escape(k) for k in keys) + r")(?![\w-])"
    ) if keys else None

    changed = 0
    leftovers = []
    for fi in issues:
        p = ROOT / fi["draft_file"]
        txt = p.read_text()
        m = re.match(r"^---\n.*?\n---\n", txt, re.S)
        if not m:
            continue
        fm, body = txt[: m.end()], txt[m.end():]
        original = body
        # Simplify "Merges <candidate list>." sentences before replacing IDs.
        body = re.sub(
            r"Merges (?:ISSUE-\d{3}|FRESH-[A-Z0-9-]+|OPS-\d+|SITE-\d+|C-\d+|V-\d+)"
            r"(?:(?:,| and )\s*(?:ISSUE-\d{3}|FRESH-[A-Z0-9-]+|OPS-\d+|SITE-\d+|C-\d+|V-\d+))*\.",
            "Combines related audit findings.",
            body,
        )
        # alias issue ids
        for a, b in issue_alias.items():
            body = body.replace(a, b)
        if token_re:
            body = token_re.sub(lambda mm: repl.get(mm.group(1), mm.group(1)), body)
        if body != original:
            p.write_text(fm + body)
            changed += 1
        # Check leftover internal working refs in body
        for pat in (r"FRESH-[A-Z]", r"\bOPS-\d+", r"\bSITE-\d+", r"\bC-\d+", r"\bV-\d+"):
            for mm in re.finditer(pat, body):
                leftovers.append((fi["id"], mm.group(0)))
    print(f"changed={changed}/{len(issues)} leftovers={len(leftovers)}")
    if leftovers:
        from collections import Counter
        print(Counter(x[1] for x in leftovers).most_common(20))
        for x in leftovers[:20]:
            print("LEFTOVER", x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
