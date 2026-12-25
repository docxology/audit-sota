# Expanded scope v2 — all SOTA repositories, 4-tier severity, exhaustive claims
**Baseline:** 2026-12-25 ~03:15 UTC. Private work only — no live GitHub writes, comments, or issues.

## All public SOTA repositories
Account `github.com/continuable-intelligence` (GitHub User id 741586, display “Artist 0.4”, formerly `alvovich`, created 2011-04-20) has **2 public repositories** (verified via GitHub API `/users/continuable-intelligence/repos`, and GitHub search for `sotaresearch`/`"Continuable Intelligence"`):
1. `continuable-intelligence/continuable-intelligence-mathematical-results` — HEAD `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (15 commits, created 2026-12-02, no license, 0 open issues, 0 tags/releases, unprotected main; live site `sotaresearch.org` points to this commit).
2. `continuable-intelligence/RNT-LIGHT` — HEAD `db2a296…` (7 commits, created 2025-10-07, pushed 2026-09-07, Apache-2.0 license, 0 open issues, 0 tags/releases, unprotected main; 97 files, ~433 KB; README badge links to old owner alias `github.com/alvovich/RNT-LIGHT`).
No other public repos found for this account or names `sotaresearch`, `SOTA-Research`, `sotaresearch-org`. Private repos are invisible and out of scope. Live site scope: `sotaresearch.org`, Firebase mirror `sotaresearch-org.web.app`.
- Fresh read-only clones: `/Volumes/GitVault/Local/tmp/sota-live` and `/Volumes/GitVault/Local/tmp/rnt-light-live`.
- RNT-LIGHT exact snapshot at HEAD: `sources/rnt-light/` (+ `MANIFEST.json`). GitHub metadata/runs/issues: `red-team/live/all-repos/RNT-LIGHT.*`. Math-results metadata: `red-team/live/all-repos/continuable-intelligence-mathematical-results.*`.
- Existing math-results audits: `findings.json`, `ERRATA.md`, `red-team/summary.json`, `red-team/parts/*`, `issues/issues.json` + `issues/drafts/ISSUE-001..058` (57 active issues after merge; 8 major / 21 medium / 28 minor; 51 submit-ready, 6 held).

## Severity rubric (now 4 tiers: critical / major / medium / minor)
- **critical** — Directly invalidates or misrepresents proof/verification/publication integrity, or asserts a materially false verification/audit claim that readers/citers may rely on: e.g., a formal result claimed kernel-checked without a completed build; an “independent audit” claim with no public evidence; a failed/red verification state presented as checked; a release/proof integrity failure that can mislead citation or trust decisions.
- **major** — Material trust, licensing, release-history, governance, provenance, or security defect requiring urgent correction but not directly declaring an unverified proof verified: e.g., withdrawal erased from public log; no license; autonomy/oversight undisclosed; untrusted PR code execution; cache integrity trust boundary; major attribution/provenance gaps.
- **medium** — Substantive documentation, summary, citation, metadata, CI-workflow, accessibility, or statement-packaging defect that should be corrected but does not by itself invalidate a proof/claim: e.g., dropped “stated by us” hedges; partial summaries; stale version pins; PDF timestamps; missing coauthors; security headers; copy/focus bugs.
- **minor** — Small typos, formatting, navigation, metadata, or single-instance documentation inconsistencies: e.g., off-by-one slide citation, favicon 404, canonical/OG metadata, focus/contrast polish.

## Candidate schema v2 (`red-team/candidates/*.json`)
Same fields as `issues/CURATOR_SCHEMA.md` candidate fields, plus:
- `target_repo`: `"continuable-intelligence/continuable-intelligence-mathematical-results"` or `"continuable-intelligence/RNT-LIGHT"`.
- `severity`: `"critical" | "major" | "medium" | "minor"`.
- `relationship`: `"new" | "expands" | "duplicate"` relative to the 57 existing math-results issues.
- `related_issue_id`: existing `ISSUE-NNN` if it expands/overlaps, else `""`.
- `affected`, `evidence` [{ref, observed}], `reproduction`, `expected`, `actual`, `proposed_fix`, `acceptance_criteria`, `confidence`, `submit_ready`, `notes`.

A candidate is only useful if it is **concrete, independently checkable, reproducible, and actionable**. Group repeated instances of the same defect into one candidate with a complete affected list. No intent allegations, no PII/secrets, no fabricated counts. Use fresh clone/live probes; record exact command/file:line/SHA/URL outputs.

## Existing 57 math-results issues (avoid duplicate new candidates)
Candidates for math-results should aim to find **defects not already covered** by these 57 issues, or provide verified corrections/expansion to them. Check `issues/issues.json` and `issues/drafts/` before drafting a candidate. If a record-level typo/mismatch repeats across many records, create one grouped candidate with the full affected list.
