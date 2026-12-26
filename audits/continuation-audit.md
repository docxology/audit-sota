# Continuation audit wave (2026-12-25/26)

**Target baselines:** `continuable-intelligence/continuable-intelligence-mathematical-results`
at `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` (previous audit pin `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`);
`continuable-intelligence/RNT-LIGHT` at `db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
**Mode:** read-only against target clones; live GitHub metadata read-only; **91 validated issues
submitted live** after validation and public sanitization (82 math-results, 9 RNT-LIGHT) and
recorded in `issues/submission-result.json`; docs-only PRs `#36`, `#84`, `#85`, and `#86` are
open for ISSUE-068, ISSUE-025, ISSUE-026, and ISSUE-035.

## Verdict

**38 new issue drafts** (29 math-results, 9 RNT-LIGHT) were validated and integrated, taking the private issue
pack to **95 issues**: 11 major, 44 medium, 40 minor. After the concurrent remaining-issue sanitization wave,
**91 validated issues are submitted live and 4 drafts are resolved/withdrawn** (ISSUE-005, ISSUE-006,
ISSUE-056 fixed at `d4a06d4`; ISSUE-037 withdrawn false positive). No new critical or
proof-invalidating theorem was established. The new major findings are scientific priority/attribution
defects (3) plus the public-axiom-claim expansion of ISSUE-008.

## Parallel audit slices and coverage

| Slice | Coverage | Output | Result |
|---|---|---|---|
| Post-pin delta / CI | `fa9259a..d4a06d4` (12 files); run 51859224068; affected existing issues | `red-team/candidates/validation-postpin.json` | 13 issue verdicts: 10 valid, ISSUE-056 fixed, ISSUE-005/006 initially blocked then green run at 00:50:51Z resolved timeout/no-green-run parts; 3 new minor candidates (option inflation, ESD17 `%d` comments, recovery pagination) |
| Deep major validation | 4 candidates (golomb, root-lines, coprime, trust) against live sources | `red-team/candidates/validation-deep-major.json` | 4 confirmed: 3 new major issues (ISSUE-059..061); trust expansion merged into ISSUE-008 |
| Deep medium/minor validation | 16 candidates | `red-team/candidates/validation-deep-rest.json` | 14 new issues (13 medium, 1 minor); 1 expanded existing (held), 1 merged/held; 0 dropped |
| Wave-2 / RNT-LIGHT validation | 16 candidates + RNT repo 97 files + live metadata | `red-team/candidates/validation-wave2.json` | 15 new issues (6 math-results, 9 RNT-LIGHT); 2 merged into ISSUE-013/030; 1 extra RNT provenance finding |
| Remaining PDF audit | 159 note+guide PDFs (complement of earlier 43; 202/202 total covered) | `red-team/candidates/new-audit-pdf-remaining.json` | 1 new minor issue (matrix-moments-least-rank); no new major/critical |
| Remaining definitions/statements | 151 records (complement of earlier 51; 202/202 total covered); 131 Statement.lean / 175 prop defs; 2,875 Lean files; post-pin ExactGapFamilyTwo diff | `red-team/candidates/new-audit-defs-remaining.json` | 1 new medium issue (DEFREM-01, merged with DEEP-SCI1-001 into ISSUE-072); no new vacuity or proof escape |
| Site/CI/security | live site, 202 pages, headers/TLS, GitHub rules/branch/workflow metadata, 30 affected existing issues | `red-team/candidates/new-audit-site-ci.json` | 4 new site/security issues (1 medium, 3 minor); 28 existing issues valid, ISSUE-056 fixed, ISSUE-005 pending |
| Remaining-draft sanitization | 42 ready + 9 held drafts across 5 parallel slices | `red-team/candidates/sanitize-group{1,2,3,4}.json`, `sanitize-held.json` | 47 drafts public-sanitized and submitted (41 from prior ready set + 6 held); ISSUE-037 withdrawn false positive; ISSUE-005/006/056 resolved; 0 forbidden strings in all live bodies |

## New major findings

| Issue | Finding |
|---|---|
| ISSUE-059 | `golomb-ruler-distribution` claims a fixed-triple Conjecture 4.1 proof and calls uniformity open, after Cintioli arXiv:2612.00687 v1 (1 Dec 2026) proved the uniform form and credited Bado. |
| ISSUE-060 | `root-lines-grothendieck` claims to prove the Fishburn–Reeds conjecture although Pokutta’s Lemmata note (v1 22 Nov 2026) already proved the exact values and ratio for all d>=2 with a kernel-checked Lean theorem. |
| ISSUE-061 | `coprime-density-bound` omits Majchrzak’s 20–21 Nov 2026 negative answer to Problem 4 and repeats its Theorem 3 conclusion. |
| ISSUE-008 (expanded) | 202 GUIDE.pdf and 43 READMEs assert a standard-axiom profile, while only 2/210 Lake roots have any in-repo check; 33 of 34 README-claiming problems have no axiom check. |

## Live submission and PR

- **Math-results:** **82** validated issues created live as issues `#1–35` and `#37–83` (PR `#36` occupies number 36); mapping in `issues/submission-result.json` and `issues/issues.json` `submission_url`. The remaining-issue wave created 47 issues: `#37–49` (13) and `#50–83` (34).
- **RNT-LIGHT:** 9 validated issues created as issues `#1–9`.
- **Open docs-only PRs (fork `docxology/continuable-intelligence-mathematical-results`):**
  - https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/36 — ISSUE-068 (`orthonormal-bases-dimensions` `d=2` wording)
  - https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/84 — ISSUE-025 (`binary-rota` rank-five summary conditionality)
  - https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/85 — ISSUE-026 (`thrackle` Conway statement table)
  - https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/pull/86 — ISSUE-035 (Goel 13 December version DOI)
- Custom labels were skipped because the submitting viewer has READ permission (only existing default labels could be applied); all issue bodies are complete and public-clean (forbidden-string scan: 0 hits across all 82 live math-results issue bodies).
- **Not submitted (4 resolved/withdrawn):** ISSUE-005, ISSUE-006, ISSUE-056 fixed at `d4a06d4`; ISSUE-037 withdrawn false positive (Morris UCLA open problem is on slide 6 of 18; current README citations are correct).
- **Live run 51859224068 completed success** at 2026-12-26T00:50:51Z (`Build proof projects (group 1)` success; ExactGapFamilyTwo built; badge now `Lean checked - passing`). Site About copy still says "Our GitHub workflow builds every project"; live site data still pins `fa9259a` (covered by site/snapshot issues).
- **Secondary rate limit:** the first 13 new issues (`#37–49`) were created before GitHub returned a secondary content-creation 403; after cooldown the remaining 34 were created (`#50–83`). `scripts/submit_issues.py` now uses the REST endpoint, records rate limits explicitly, and preserves prior `created` results.

## Existing-issue status updates

- **ISSUE-008** expanded with DEEP-TRUST-01 evidence and updated `d4a06d4` workflow lines; still submit-ready.
- **ISSUE-056** fixed at `d4a06d4` (cancelled/failed-run recovery implemented and exercised by run 51859224068; 209 reused/1 built); resolved and not submitted.
- **ISSUE-005 and ISSUE-006** were resolved as fixed/withdrawn after run `51859224068` at `d4a06d4` completed **success** at 2026-12-26T00:50:51Z (ExactGapFamilyTwo built; badge passing; 210/210 roots covered). They are not submitted.
- **ISSUE-037** was withdrawn as a false positive after coordinate-level PDF extraction showed the quoted open problem is on slide 6 of 18; the two READMEs cite slide 6 correctly.
- Validated major issues submitted live: ISSUE-001, 002, 003, 004, 007, 008, 059, 060, 061 (9 major issues total; 2 held/resolved majors ISSUE-005/006).
- `issues/submission-result.json` records 91 created issues; 4 drafts remain resolved/withdrawn.

## Integration notes

- New issue drafts: `ISSUE-059..ISSUE-087` (math-results) and `RNT-001..RNT-009` (RNT-LIGHT), generated by `scripts/apply_continuation_wave.py`.
- Merges: DEEP-TRUST-01 -> ISSUE-008; DEEP-SCI1-001 + DEFREM-01 -> ISSUE-072; W2-MATH-01 -> ISSUE-013; W2-MATH-06 -> ISSUE-030; DEEP-OUT-04 (V-DR-06) held with ISSUE-016.
- `scripts/submit_issues.py` now filters issues by `--repo` via per-issue `target_repo`, skips missing labels unless `--create-labels` is passed, and keeps dry-run default.

## Residual gaps and limits

1. **Live run 51859224068 completed success** at 2026-12-26T00:50:51Z (ExactGapFamilyTwo built in group 1; badge passing). ISSUE-005/006/056 are resolved and ISSUE-037 is withdrawn; all four remain in the private pack for audit history but were not submitted.
2. **No local Lean v4.33.1 rebuild** (host toolchain v4.35/v4.36; no `.lake` Mathlib caches). Lean conclusions are static source/workflow/CI-log evidence; no proof-term kernel recheck was run locally.
3. **Priority evidence is live/time-sensitive.** Cintioli, Pokutta Lemmata, Majchrzak Zenodo, Filković arXiv, OpenAI preprints and erdosproblemaday were fetched 2026-12-25/26 UTC; some are unrefereed preprints.
4. **47 remaining validated drafts were public-sanitized and submitted** (including 6 previously held drafts); 4 resolved/withdrawn drafts remain private and are not for submission.
5. **Remaining PostPin candidates are uncurated** (`POSTPIN-OPTION-INFLATION`, `POSTPIN-ESD17-GEN-ARTIFACTS`, `POSTPIN-RECOVERY-PAGINATION`); they are minor and recorded in `validation-postpin.json`.
6. **RNT-LIGHT** had no Lean/Lake toolchain locally; its stdlib checkers/star validator were run read-only and pass; full release gate was not rebuilt.
7. **Custom GitHub labels were not applied** (viewer has READ permission); existing default labels were applied where matched. Live issue numbering: math-results `#1–35` and `#37–83`; RNT-LIGHT `#1–9`; map via `issues/submission-result.json`.
8. **GitHub secondary content-creation limit** paused the remaining-issue wave after 13 issues; the remaining 34 were created after cooldown (see `audits/remaining-issues-audit.md`).
