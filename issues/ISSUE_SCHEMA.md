# Private issue draft schema — `issues/`

These are **drafts only** for the target repository
`continuable-intelligence/continuable-intelligence-mathematical-results`.
Nothing in this directory is posted to GitHub. Submission happens only after
explicit operator approval.

## Issue markdown format

Each file: `issues/drafts/ISSUE-NNN-<slug>.md`

```markdown
---
id: ISSUE-001
title: "..."
severity: major | medium | minor
priority: P0 | P1 | P2 | P3
category: verification | release-history | attribution | citations | docs | metadata | workflow | security | governance | site | statement-fidelity | duplication
labels: [bug, documentation]
confidence: high | medium | low
submit_ready: true | false
affected: ["..."]
source_finding_ids: ["..."]
source_candidate_ids: ["..."]
---

## Summary

2–4 sentences describing the defect.

## Impact

Who is affected and why it matters (reader, citer, maintainer, verifier).

## Evidence

- `path:line` / git SHA / URL — exact observed fact.
- ...

## Reproduction

Concrete command(s) or steps that demonstrate the defect.

## Expected vs actual

| | |
|---|---|
| Expected | ... |
| Actual | ... |

## Proposed fix

Specific, conservative remediation (files/commands/wording).

## Acceptance criteria

- [ ] Observable completion condition.
- [ ] ...

## Notes / uncertainty

Caveats, overlapping issues, items requiring maintainer input.
```

## Machine manifest (`issues/issues.json`)

```json
{
  "target_repo": "continuable-intelligence/continuable-intelligence-mathematical-results",
  "status": "private-drafts",
  "generated_at": "...",
  "counts": {"total": 0, "major": 0, "medium": 0, "minor": 0},
  "issues": [
    {
      "id": "ISSUE-001",
      "title": "...",
      "severity": "major | medium | minor",
      "priority": "P0 | P1 | P2 | P3",
      "category": "...",
      "labels": ["..."],
      "confidence": "high | medium | low",
      "submit_ready": true,
      "affected": ["..."],
      "source_finding_ids": ["..."],
      "source_candidate_ids": ["..."],
      "draft_file": "issues/drafts/ISSUE-001-slug.md",
      "red_team_verdict": "CONFIRMED | CORRECTED | DROPPED | MERGED"
    }
  ],
  "dropped": [
    {"candidate_id": "...", "reason": "duplicate of ISSUE-NNN | not actionable | unsupported | private-only"}
  ]
}
```

## Editorial rules

- **Deduplicate by root cause**, not by report. One issue per actionable defect;
  list every affected record/path inside it rather than splitting identical defects.
- **Severity** reflects impact on a reader/citer/verifier, not rhetorical force:
  - `major`: verification/trust failures, false or misleading public claims,
    release-history erasure, security/legal gaps, unbuilt proof claim.
  - `medium`: material data/docs/citation/metadata/CI defects requiring correction.
  - `minor`: typos, small metadata/format inconsistencies, non-blocking doc drift.
- **No intent claims.** Say what the artifact shows and what fix is needed.
- **No private/PII/secret material**; cite only public repo/site artifacts.
- **No duplicate of existing target issues** (target currently has 0 issues).
- **Submit-ready** requires: confirmed evidence, concrete repro, actionable fix,
  non-contested wording. Items needing maintainer input/contested interpretation
  are `submit_ready: false`.
- **Coverage map** (`issues/COVERAGE.md`): every candidate and every red-team
  error is mapped to an issue, merged, or explicitly dropped with reason.
