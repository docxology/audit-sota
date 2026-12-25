# Curator output schema — issue consolidation

Curators merge candidate issues into final **private** GitHub issue drafts for
`continuable-intelligence/continuable-intelligence-mathematical-results`.
No live GitHub writes.

Read `issues/candidates-pool.json`, `red-team/summary.json`,
`red-team/live/guide_claims_canonical.json`, `red-team/INTAKE_SCHEMA.md`, and
`issues/ISSUE_SCHEMA.md`. Use red-team corrections over uncorrected candidate
figures when they conflict (e.g., guide claims = **195/202** mention independent
audit, **45** detailed footnote, **150** generic-only, **7** absent; CI pinned
run = **12 built + 197 reused + 1 cancelled/never**, 13 selected; cited-not-read =
**70** explicit records/121 explicit statements, **79** records/133 broader
statements; 1,270 declaration links = 1,267 unique; CI-04 uncredited arXiv-citing
records = **55** not 49; arXiv claims 195/40/86/108 or README-link 184/37/84/106
depending on extractor — state definitions explicitly).

## Output JSON (`issues/curated/curator-<name>.json`)

```json
{
  "curator": "verify | catalogue | ops-site",
  "assigned_candidate_ids": ["..."],
  "issues": [
    {
      "temp_id": "V-01",
      "title": "short imperative GitHub issue title",
      "severity": "major | medium | minor",
      "priority": "P0 | P1 | P2 | P3",
      "category": "verification | release-history | attribution | citations | docs | metadata | workflow | security | governance | site | statement-fidelity | duplication",
      "labels": ["lean", "ci", "verification"],
      "confidence": "high | medium | low",
      "submit_ready": true,
      "affected": ["record id(s), file:line, URL, commit"],
      "source_candidate_ids": ["FRESH-..."],
      "source_finding_ids": ["..."],
      "summary": "2–4 sentences, what is wrong",
      "impact": "who is affected and why it matters",
      "evidence": [{"ref": "file:line / URL / SHA / command", "observed": "exact fact"}],
      "reproduction": "commands or steps",
      "expected": "...",
      "actual": "...",
      "proposed_fix": "specific conservative fix",
      "acceptance_criteria": ["observable condition"],
      "notes": "caveats, cross-issue overlaps, maintainer input needed"
    }
  ],
  "merged": [
    {"candidate_ids": ["..."], "into": "V-01", "reason": "same root cause"}
  ],
  "dropped": [
    {"candidate_id": "...", "reason": "duplicate of ... | unsupported | not actionable | private-only", "merged_into": "..."}
  ],
  "validation": {
    "assigned": 0,
    "covered_by_issues_or_dropped": 0,
    "missing": []
  }
}
```

## Rules

- Every assigned candidate ID must appear in exactly one issue's
  `source_candidate_ids` or in `dropped`/`merged` referencing the issue that covers it.
- Merge duplicates and near-duplicates by root cause; keep genuinely distinct fixes
  separate. Preserve the **complete affected list** of merged candidates.
- Every issue needs concrete evidence with file:line/commit/URL, reproduction,
  expected/actual, specific fix, and acceptance criteria.
- Use verified canonical numbers from red-team evidence; do not propagate known
  stale counts. If a candidate contains a stale figure, correct it and note the
  correction in `notes`.
- No intent accusations, no PII/secrets, no live GitHub writes.
- `submit_ready: false` for contested/unverifiable items or items requiring
  maintainer-only info.
- Aim for coherent issue count, not minimal or maximal: usually one issue per
  actionable defect/fix.
