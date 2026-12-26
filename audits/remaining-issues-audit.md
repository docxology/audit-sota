# Remaining-issue sanitization and submission wave (2026-12-26)

**Targets:** `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; `continuable-intelligence/RNT-LIGHT` at
`db2a296f6ef853bbe250fe3136a0d1a35d7607ba`; live site `https://sotaresearch.org/`.
**Mode:** five parallel read-only validation/sanitization slices; 47 validated issues submitted
live after sanitization; four docs-only PRs open (one pre-existing plus three new).

## Verdict

- **47 previously unsubmitted validated issues** were public-sanitized and submitted live
  (41 from the prior ready set after withdrawing one false positive, plus 6 held issues that
  passed revalidation). Total live submissions are now **91**: **82 math-results** and
  **9 RNT-LIGHT**.
- **4 drafts are resolved/withdrawn and not submitted:**
  - `ISSUE-005` and `ISSUE-006` — fixed by green run `51859224068` at `d4a06d4`
    (2026-12-26T00:50:51Z; `ExactGapFamilyTwo` built; 210/210 roots covered; badge passing).
  - `ISSUE-056` — cancelled/failed-run recovery implemented at `d4a06d4` and exercised by
    run `51859224068` (26 projects recovered; 209 reused, 1 built).
  - `ISSUE-037` — **withdrawn false positive**: coordinate-level PDF extraction confirms the
    Morris UCLA open problem is on slide 6 of 18; both READMEs cite slide 6 correctly.
- **No new critical finding and no false/vacuous Lean theorem** was verified. The three minor
  latent post-pin candidates remain recorded (`POSTPIN-RECOVERY-PAGINATION`,
  `POSTPIN-OPTION-INFLATION`, `POSTPIN-ESD17-GEN-ARTIFACTS`) but were not expanded into new
  drafts in this wave.

## Parallel sanitization and validation slices

| Slice | Drafts / scope | Output | Result |
|---|---|---|---|
| Group 1 | ISSUE-010..013, 015, 017, 022, 034–036 | `red-team/candidates/sanitize-group1.json` | 10 verified and sanitized; factual corrections to ISSUE-015 (guide `CreationDate` only, no `ModDate`) and ISSUE-036 (228 versioned mentions) |
| Group 2 | ISSUE-014, 018–021, 023, 024, 029, 031, 054 | `red-team/candidates/sanitize-group2.json` | 10 verified and sanitized; updated `d4a06d4` counts (16 unsigned commits, run 51859224068, 288/74 longLine, 450/121 linter-false, 976/133 maxHeartbeats) |
| Group 3 | ISSUE-025–028, 030, 038–042 | `red-team/candidates/sanitize-group3.json` | 10 verified and sanitized; exact title counts 25/86/73/12 and updated run/base evidence |
| Group 4 | ISSUE-037, 044, 046–052, 055, 057, 058 | `red-team/candidates/sanitize-group4.json` | 11 public-safe; ISSUE-037 withdrawn; updated 355-minute timeout and workflow lines |
| Held revalidation | ISSUE-005, 006, 009, 016, 032, 033, 045, 053, 056 | `red-team/candidates/sanitize-held.json` | 6 held issues revalidated and made submit-ready; 3 resolved at `d4a06d4`; no new high-severity issue |

All 47 submitted drafts pass `scripts/submit_issues.py` validation and a separate forbidden-string
scan (no `/Volumes/`, `/Users/`, `audit-sota`, `Local/tmp`, `red-team/`, `sources/`, internal issue
IDs, or private snapshot references in any live body). Existing live issues #1–49 were rescanned
and contain none of those strings.

## Live submissions

- **Math-results:** 35 + 48 = **82** issues live as numbers `#1–35` and `#37–83` (PR `#36`
  occupies number 36). The 47 newly submitted issues are `#37–49` and `#50–83`.
- **RNT-LIGHT:** 9 issues live as `#1–9` (unchanged from the previous wave).
- **Submission results:** `issues/submission-result.json`; per-issue `submission_url` values in
  `issues/issues.json`.
- **Operational note:** the first 13 new issues (`#37–49`) were created before GitHub returned a
  secondary content-creation 403; 34 remained pending until the cooldown cleared, then all were
  created as `#50–83` (ISSUE-022 was created separately as `#50`). `scripts/submit_issues.py` now
  uses the REST issue endpoint, treats empty responses as failures, records rate limits explicitly,
  and does not overwrite a prior `created` result with a later `skipped-duplicate` entry.

## Open PRs

All four are docs-only on branches in fork `docxology/continuable-intelligence-mathematical-results`:

| PR | Issue | Branch | Change |
|---|---|---|---|
| [#36](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/36) | ISSUE-068 (#16) | `fix/orthonormal-bases-d2-wording` | Fix `d=2` wording in `orthonormal-bases-dimensions` README |
| [#84](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/84) | ISSUE-025 (#53) | `fix/binary-rota-rank-five-summary` | State binary rank-five summary is conditional on unproved occupancy statements |
| [#85](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/85) | ISSUE-026 (#54) | `fix/thrackle-conway-statement-row` | Relabel Conway conjecture row as unproved; clarify Lean README scope list |
| [#86](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/86) | ISSUE-035 (#63) | `fix/goel-zenodo-version-doi` | Cite v1.04 version DOI `10.5281/zenodo.25162753` for the 13 December priority claim |

Custom GitHub labels were skipped because the submitting account has READ permission and only
existing default labels could be applied; issue bodies are complete and public-safe.

## Residual gaps and limits

1. **No local Lean 4.33.1 rebuild** (host toolchain v4.35/v4.36; no `.lake` Mathlib
   caches). Lean conclusions remain static source/workflow/CI-log based; no proof-term kernel
   recheck was run locally.
2. **Priority evidence is live/time-sensitive** (Cintioli, Pokutta Lemmata, Majchrzak Zenodo,
   Filković, OpenAI preprints, Zixuan He remnants); some sources are unrefereed preprints.
3. **Custom labels** were not applied; the target repo retains only its default label set.
4. **Four resolved/withdrawn drafts remain in the private pack** for audit history
   (`ISSUE-005`, `ISSUE-006`, `ISSUE-037`, `ISSUE-056`); they are not intended for submission.
5. **Three minor post-pin candidates remain uncurated** (`POSTPIN-OPTION-INFLATION`,
   `POSTPIN-ESD17-GEN-ARTIFACTS`, `POSTPIN-RECOVERY-PAGINATION`).
6. **RNT-LIGHT** has no local Lean/Lake toolchain; its stdlib validators were run read-only and
   passed, but a full release gate was not rebuilt.
