# Red-team and issue-candidate intake schemas

Private working documents for the adversarial re-verification of `audit-sota` and
the preparation of itemized GitHub issue drafts for
`continuable-intelligence/continuable-intelligence-mathematical-results`.
**No live GitHub writes are authorized in this phase.**

## Evidence baseline (2026-12-25 ~02:15 UTC)

- Fresh read-only clone: `/Volumes/GitVault/Local/tmp/sota-live`
  - HEAD = `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (same as audit pin; 15 commits, clean).
  - `git ls-remote` confirmed remote `refs/heads/main` = same SHA.
- Live site: `sources/site` pages/assets are byte-identical to live `sotaresearch.org`
  (`red-team/live/site_compare.json`); live `results.js` commit = `fa9259a…`;
  live badge title = `Lean checked - failing` (`red-team/live/badge.svg`).
- GitHub REST API was rate-limited during this baseline; `sources/github/*` contains
  the authenticated snapshot from 2026-12-25T01:34Z (15 runs, 15 job sets, 7 logs),
  and `red-team/live/*_prior_snapshot.json` copies it. Repo metadata observed before
  the limit: `pushed_at=2026-12-23T21:06:57Z`, `open_issues_count=0`, `license=null`,
  `has_issues=true`, `has_discussions=false`; branch-protection API returned 404.
- Every factual verdict must cite a probe actually run (command output or `file:line`).
  Do not trust a prior audit report just because it says so; re-derive.

## Red-team verdict vocabulary

- `CONFIRMED` — independently re-derived and correct as stated.
- `CORRECTED` — substance holds but a number/wording/severity/scope was wrong; give exact correction.
- `REFUTED` — claim is wrong or unsupported by the fresh evidence.
- `PLAUSIBLE` — supported by evidence but not fully verifiable (e.g., intent, estimate, missing internal data).
- `UNVERIFIED` — could not re-probe with available evidence; state what is missing.
- `DUPLICATE` — same claim as another finding; note canonical ID.

## Red-team part JSON (`red-team/parts/rt-<slug>.json`)

```json
{
  "part": "rt-<slug>",
  "scope": "which sources/areas were attacked",
  "sources": ["github-history-ci", "lean-verification"],
  "claims_checked": [
    {
      "finding_id": "GH-01",
      "source": "github-history-ci",
      "original_claim": "short quote/paraphrase",
      "verdict": "CONFIRMED | CORRECTED | REFUTED | PLAUSIBLE | UNVERIFIED | DUPLICATE",
      "corrected_claim": "if CORRECTED/REFUTED: corrected wording; else empty",
      "severity_before": "high",
      "severity_after": "high",
      "confidence_after": "high",
      "evidence": ["command output / file:line / hash"],
      "probe": "exact command or method used",
      "notes": "alternatives, caveats, context"
    }
  ],
  "errors_found": [
    {
      "error_id": "RT-<SLUG>-01",
      "finding_ids": ["..."],
      "error": "what was wrong in the prior audit finding",
      "correction": "what the evidence supports",
      "impact": "does it change a headline, count, issue, or only wording",
      "evidence": ["..."],
      "probe": "..."
    }
  ],
  "coverage": {
    "assigned_findings": 0,
    "checked": 0,
    "confirmed": 0,
    "corrected": 0,
    "refuted": 0,
    "plausible": 0,
    "unverified": 0,
    "duplicate": 0
  },
  "limitations": ["..."],
  "next_checks": ["..."]
}
```

Every finding ID assigned to the part must appear in `claims_checked` (grouped
verdicts are acceptable only for exact duplicates; list all IDs explicitly in
`notes` or as separate entries).

Markdown (`rt-<slug>.md`): BLUF, top errors/corrections, table of non-CONFIRMED
claims, notable confirmations, method/evidence, limitations.

## Fresh-audit candidate JSON (`red-team/candidates/fresh-<slug>.json`)

```json
{
  "area": "lean-ci | catalogue-docs | citations | ops-governance | site-frontend | math-statement",
  "candidates": [
    {
      "candidate_id": "FRESH-<AREA>-01",
      "suggested_issue_title": "short imperative GitHub issue title",
      "severity": "major | medium | minor",
      "category": "verification | release-history | attribution | citations | docs | metadata | workflow | security | governance | site | statement-fidelity | duplication",
      "labels": ["bug", "documentation", "verification"],
      "affected": ["record id(s), path(s), URL(s)"],
      "summary": "what is wrong, in 2-4 sentences",
      "evidence": [
        {"ref": "file:line or URL/SHA/command", "observed": "exact fact/output"}
      ],
      "reproduction": "command or step-by-step check",
      "expected": "what the artifact/claim should say/do",
      "actual": "what it does/says now",
      "proposed_fix": "specific, conservative fix the maintainer can apply",
      "acceptance_criteria": ["observable completion conditions"],
      "confidence": "high | medium | low",
      "source_finding_ids": ["existing audit finding IDs or empty"],
      "submit_ready": true,
      "notes": "caveats, overlap candidates, items not suitable for public issue"
    }
  ],
  "coverage": "what was scanned/examined and how",
  "limitations": ["..."],
  "next_checks": ["..."]
}
```

Candidate rules:
- One issue per coherent, independently actionable defect; group repeated instances
  of the same defect into one issue with a complete affected list.
- Prefer concrete, falsifiable, conservative wording. Never allege intent, fraud,
  or deliberate deception; never include private/personal information not already
  public and relevant; no secrets; no PII beyond public repo/project identities.
- Cite the lowest-level evidence (file path + line, git SHA, command output).
- Mark `submit_ready: false` for items needing maintainer input, contested
  interpretations, or items better kept private.
- Do not write to GitHub. Do not modify the target repo/site.
