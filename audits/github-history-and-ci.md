# GitHub History, Release, and CI Verification Audit

**Target:** `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (site `catalogueData.commit` matches).
**Audit date:** 2026-12-24 (snapshots UTC 2026-12-25). **Evidence roots:** read-only clone `/Volumes/GitVault/Local/tmp/sota-source` (15 commits, 202 problem bundles, 210 Lake projects, 4,232 `.lean` files, 404 PDFs), `sources/github/*` (commits, 15 runs, 15 job sets, 7 run logs, workflow file, repo/contributor metadata), `sources/site/*` (captured 2026-12-25T01:34:32Z). No builds were run; every verification statement is read from CI receipts or git objects.

---

## BLUF

The repository's *machinery* is unusually good: one pinned Lean toolchain and one pinned Mathlib revision across all 210 Lake projects, SHA-pinned actions, read-only workflow permissions, no `sorry` and no `axiom` declarations, and a content-addressed reuse plan that I reproduced offline to the exact project and group. The repository's *public claims* are weaker than the machinery. No release was gated on a green run of its own tree: three of the four release commits have red or cancelled runs, and the first was verified only 23 minutes after publication; the 21 December release of 13 results was withdrawn 5 h 36 min later and then erased from both the README publication log and the site's release array; the 23 December "18 results" is 9 new results plus 9 re-releases of the withdrawn entries; and one flagship project, `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`, has **no successful build at any commit** while its README says its theorems are "each checked by the Lean kernel."

Coverage at the pinned commit: **12 of 210** Lake projects built directly at `fa9259a` (run 51438228280 groups 2–5), **197** reused with byte-identical Lake inputs verified at an ancestor, and **1** (`ExactGapFamilyTwo`) with no successful build evidence. The reuse logic is sound for the observed data — no case of an input-changed-but-reused project was found — but its trust root is a vacuous `count=0` success at the withdrawal commit `e18ec6c`, and it ignores successful groups inside cancelled runs.

I found **no evidence that the withdrawal concealed a failed proof**: 12 of the 13 withdrawn bundles return with byte-identical or comment-only Lean content, and the thirteenth (tridisc) is restructured with its claim preserved and strengthened. The withdrawal is better explained by editorial consolidation and claim re-framing than by mathematical repair — but the removal of explicit "this restriction is ours" caveats on re-publication is a real transparency regression.

**Scope.** In scope: the 15-commit history and the tree at each commit; the README publication log and the site's release/catalogue data; the withdrawal and re-publication mapping; the workflow file and its historical versions; all 15 runs, 15 job sets, and 7 captured logs; commit/repo/account metadata and the workflow's security posture. Out of scope: the mathematical correctness of the 202 results; independent Lean builds (not run); the site's non-catalogue pages; private author intent. **Method:** git object forensics (`ls-tree`, `show`, blob-hash comparison), CI receipt analysis, an offline replication of the plan's content-addressed inventory (`scripts/analyze_history.py`), and the 18 assigned CogSecSkills methods (application log in §5).

---

## 1. Commit chronology and release arithmetic

### 1.1 Commits

All 15 commits have author = committer identity `SOTA PROJECT`, are unsigned (`%G? = N`), and have no co-author trailers. Dates are author dates in the repository's local offset (`-08:00`).

| # | SHA | Author date | Subject | Bundles | Lake projects | `.lean` | PDFs | Non-`problems/` files |
|---|---|---|---|---|---|---|---|---|
| 1 | `dc2042a` | 2026-12-02 14:01:36 | Publish SOTA PROJECT mathematical results | 45 | 45 | 1,291 | 90 | `.github/workflows/lean.yml`, `.gitignore`, `README.md` |
| 2 | `99d5fe0` | 2026-12-04 17:06:13 | Publish 50 new results | 95 | 95 | 1,918 | 190 | `README.md` |
| 3 | `025fee4` | 2026-12-04 17:13:50 | Use `\mathrm` instead of `\operatorname` in Markdown math | 95 | 95 | 1,918 | 190 | `README.md` |
| 4 | `497661c` | 2026-12-04 17:15:13 | Spell named operators as `\mathop{\mathrm{...}}\nolimits` for GitHub math | 95 | 95 | 1,918 | 190 | `README.md` |
| 5 | `13e636e` | 2026-12-11 10:25:38 | Prepare 89 mathematical results for publication | 184 | 184 | 3,126 | 368 | workflow, `README.md` |
| 6 | `44bdfc0` | 2026-12-11 12:04:15 | Fix Lean verification for the December 11 release | 184 | 184 | 3,126 | 368 | workflow |
| 7 | `7ee92fc` | 2026-12-11 13:15:29 | Limit memory demand for both large quantum query proofs | 184 | 184 | 3,126 | 368 | workflow |
| 8 | `b520eda` | 2026-12-21 13:56:17 | Publish 21 December 2026: 13 new result(s), 197 in the collection | 197 | 197 | 3,439 | 394 | `README.md` |
| 9 | `9379fbf` | 2026-12-21 15:33:30 | Build only changed proof projects and elaborate large certificates one at a time | 197 | 197 | 3,439 | 394 | workflow |
| 10 | `e7d8a14` | 2026-12-21 15:38:58 | Reserve 32 GiB of swap for the largest certificate modules | 197 | 197 | 3,439 | 394 | workflow |
| 11 | `e18ec6c` | 2026-12-21 19:32:39 | Withdraw the publication of 21 December 2026: 13 results, 184 in the collection | 184 | 184 | 3,126 | 368 | `README.md` |
| 12 | `00d8007` | 2026-12-23 12:28:43 | Publish 10 results on 23 December 2026 and verify only new Lean projects | 194 | 199 | 3,986 | 388 | workflow, `README.md` |
| 13 | `37cdde5` | 2026-12-23 12:45:25 | Shorten Lean comments, restore certificate swap and retain verified build groups | 194 | 199 | 3,986 | 388 | workflow |
| 14 | `7b4591f` | 2026-12-23 12:47:56 | Recover successful Lean groups across repair pushes on hosted runners | 194 | 199 | 3,986 | 388 | workflow |
| 15 | `fa9259a` | 2026-12-23 13:05:24 | Publish eight consolidated studies, bringing the catalogue to 202 results | 202 | 210 | 4,232 | 404 | workflow, `README.md` |

Counts are `git ls-tree` at each commit. Bundle count = directories directly under `problems/`; Lake-project count = distinct Lake roots under each bundle's `lean/` (multi-root bundles appear only from `00d8007`: `exact-query-all-gaps` 3, `g1-stability-and-zames-falb` 2, `hadwiger-matching-reduction-plane-seven` 2, `harmonic-valence-quadratic-pencils` 2, `lieb-thirring-sum-three` 2, `mub-ten-six-parity-classes` 2, `pair-mortality-rational-parameters` 2).

Only two commits change a project's Lake inputs outside additions: `13e636e → 44bdfc0` changes `problems/b3-liminf-limsup-block-law/lean`; `00d8007 → 37cdde5` changes 5 projects (`ExactGapFamilyTwo`, `MubTenMaximum`, `thrackle-pattern-laws-even-eight`, `tridisc-tetrablock-least-size-three`, `zaremba-bound-five-powers-of-seven`). All other deltas are pure additions or deletions.

### 1.2 Release arithmetic (verified by tree listing)

| Release | Commit | Bundles before → after | In collection | Run at that commit | Where the release was actually verified |
|---|---|---|---|---|---|
| 27 Nov | `dc2042a` | 0 → 45 | 45 | run 1 (workflow_dispatch) **success**, all 5 groups | run 1, all 45 built |
| 4 Dec | `99d5fe0` | 45 → 95 | 95 | run 2 **cancelled** (superseded by run 3) | run 4 at `497661c` **success**, all 95 built |
| 11 Dec | `13e636e` | 95 → 184 | 184 | run 5 **cancelled**, groups 1 and 3 failure | run 7 at `7ee92fc` **success**, all 184 built |
| 21 Dec | `b520eda` | 184 → 197 | 197 | run 8 **cancelled**, groups 3/4/5 failure, group 1 cancelled | run 10 at `e7d8a14` **success**, all 13 selected built |
| 23 Dec | `00d8007` → `fa9259a` | 184 → 194 → 202 | 202 | run 12 **failure**; run 15 **cancelled** (group 1 unbuilt) | 12 of 13 selected at `fa9259a`; 197 reused; 1 never |

The 21 Dec release is arithmetically invisible in the public log: 197 was reached and then withdrawn back to 184, so the log's `184 → 202` step can be presented as `+18` without ever mentioning the intermediate 197. The publication log at `fa9259a` has four rows (45, 50, 89, 18); the site `releases` array has the same four. The `e18ec6c` diff deletes the row `| 21 December 2026 | 13 | 197 |`. **The withdrawal is preserved in git history and erased from both public release surfaces.**

Timing matters for the motive question. `b520eda` was published at 2026-12-21T21:56:17-08:00; the release's own run (8) was red. The repair commits `9379fbf` (23:33) and `e7d8a14` (23:38) were pushed; run 10 at `e7d8a14` built all 13 selected projects and finished **green at 2026-12-22T00:42:36Z**. The withdrawal came at **2026-12-22T03:32:39Z** — 5 h 36 min after publication, but **2 h 50 min after the release's first fully green build**. The withdrawal therefore was not a reaction to a build failure: by the time it was made, the 13 results had been successfully elaborated. That fact is what makes the "editorial consolidation / claim re-framing" hypothesis (H1/H3) more consistent than "mathematical repair" (H2).

### 1.3 The withdrawal: 13 IDs and where they went

`b520eda → e18ec6c` removes exactly 13 bundles (184 = 197 − 13). By 23 Dec all 13 have returned, but only 5 at their original paths.

| Withdrawn bundle | Returned as | Kind | Lean content vs withdrawn | README/PDF |
|---|---|---|---|---|
| `borcea-one-variance-degree-four` | same path | restored | 2 files, comment/docstring only | rewritten / regenerated |
| `bordered-horn-copositive-six-parrilo` | same path | restored | 2 files, comment/docstring only | rewritten / regenerated |
| `casas-alvero-support-f1` | same path | restored | none (byte-identical) | rewritten / regenerated |
| `harmonic-interval-value-two-count` | same path | restored | none (byte-identical) | rewritten / regenerated |
| `ppt-squared-four-cptp-bridge` | same path | restored | 4 files, comment/docstring only | rewritten / regenerated |
| `g1-absolute-stability-exact` | `g1-stability-and-zames-falb` | consolidated | inside `G1Window` root; 73/73 `.lean` blobs shared across the three g1 bundles | new |
| `g1-odd-zames-falb-threshold` | `g1-stability-and-zames-falb` | consolidated | `G1Odd` root; 73/73 blobs shared | new |
| `g1-window-hierarchy-reaches-margin` | `g1-stability-and-zames-falb` | consolidated | `G1Window` root; 73/73 blobs shared | new |
| `column-two-pencil-separated-regime` | `harmonic-valence-quadratic-pencils` | consolidated | `ColumnTwoPencil` root; 30/32 blobs identical, 2 comment-only | new |
| `lundberg-family-column-two-cap` | `harmonic-valence-quadratic-pencils` | consolidated | `LundbergFamilyCap` root; byte-identical | new |
| `pair-mortality-finitely-many-bases` | `pair-mortality-rational-parameters` | consolidated | `PairMortalityFinite` root; 1 comment-only file | new |
| `pair-mortality-orbit-padic-trap` | `pair-mortality-rational-parameters` | consolidated | `PairMortalityOrbit` root; byte-identical | new |
| `symmetrized-tridisc-parrott-four-by-four` | `tridisc-tetrablock-least-size-three` | restructured / strengthened | 0/20 blobs identical; 19 modules → 15 `Tridisc/*` modules plus new `Tetra/*`, `RowThree/*`, `GammaN/*`; `Statement` preserved via `IsFailureWitness` and extended | new |

**Nothing remains withdrawn.** The 13 map to 9 returned entries: 5 restorations, 3 consolidations covering 8 bundles, and 1 restructured bundle.

Content check for the restructured case: the withdrawn `TridiscParrott.Statement` was the five-conjunct claim (commuting, rational spectral, not complete, no normal dilation, no dilation) existentially quantified over a matrix triple. The new `TridiscTetrablockParrott.Statement` applies `IsFailureWitness` — the same five conjuncts — to the explicit `parrottTriple tridiscMatrices`, and adds `3 ∈ tetrablockFailureSizes ∧ ¬ IsLeast tetrablockFailureSizes 4`. The old claim is preserved and the new claim is stronger; it built successfully at `fa9259a` (group 5).

### 1.4 The 23 December "18 results": 9 new + 9 re-releases

`00d8007` adds 10 bundles and `fa9259a` adds 8. Of the 18:

- **9 genuinely new:** `binary-rota-basis-ranks-four-five`, `depolarizing-threshold-bracket`, `exact-query-all-gaps`, `hadwiger-matching-reduction-plane-seven`, `hamiltonian-cayley-p-times-two`, `lieb-thirring-sum-three`, `mub-ten-six-parity-classes`, `thrackle-pattern-laws-even-eight`, `zaremba-bound-five-powers-of-seven`.
- **9 re-releases covering the 13 withdrawn:** `tridisc-tetrablock-least-size-three` (1), the 5 same-path restorations, and the 3 consolidations (`g1-stability-and-zames-falb`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`).

The site's 18 records dated `2026-12-23` are exactly these 18 ids. The 5 restored records carry date `2026-12-23` even though they first appeared at `b520eda` (2026-12-21); the site's date field is reset by delete-and-re-add. The catalogue count (202) is true; the novelty implied by "18 results published" is not.

### 1.5 Caveat removal on re-publication

Lean statements are unchanged in the 5 restorations, but their prose was rewritten and, in 4 of 5, the explicit statement that the *scope restriction is the authors' own* was deleted:

- `borcea`: "the restriction to degree four is ours" and "the restriction to real zeros and to an extreme zero is ours" — removed.
- `bordered-horn`: "The restriction to this family is ours; the rest of the quantifier prefix is the source's." — removed.
- `ppt-squared`: "The list adds trace preservation to the source's conjecture. No source asks whether the two forms agree; the statement below is ours: …" — replaced with a neutral description of the equivalence.
- `casas`: "We prove, in a precise form that we state, that …" — replaced with "We give an independent Lean proof for the family …".

The new READMEs also add "Our contribution" sections and comparisons to other AI efforts (e.g. Cuixjnoob/AI4Maths, OpenAI Codex with C. Davis, Wu and Peng), so the rewrite is not uniformly a reduction in disclosure: related-work attribution improved while self-scoping disclosure regressed.

---

## 2. GitHub Actions verification integrity

### 2.1 Workflow design

`.github/workflows/lean.yml` (pinned blob `a582499`) has three jobs: `plan` (discover projects, choose base, build matrix), `build` (5-way matrix, one group per job), and no publish step. Triggers are `push`, `pull_request`, and `workflow_dispatch` with `scope: changed|all`. Permissions are `contents: read` and `actions: read`; `persist-credentials: false`; actions are pinned by SHA (`actions/checkout@11bd719…`, `leanprover/lean-action@38fbc41…`); Mathlib and GitHub caches are disabled. Job timeout is 300 min, raised to 350 min only for a group containing `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`. `cancel-in-progress` is `false` at the pin (it was `true` through `7b4591f`).

The plan's reuse rule: compute, for every Lake root, a key of all file modes and blob IDs under that root (minus `lean/README.md`); treat a project as verified if its key equals the key of any project in the last successful ancestor's inventory, or in any other successful ancestor's inventory (`HISTORY`), or in a group recovered from a failed push. Otherwise select it for a build.

The workflow logic changed at four points: change detection added at `9379fbf`, inventory/base logic at `00d8007`, failed-run group recovery at `7b4591f`, and `cancel-in-progress: false` at `fa9259a`. Six of the 15 commits touch the workflow; two of those (`00d8007`, `37cdde5`) bundle CI changes with content changes, and there is no second reviewer.

### 2.2 Run-by-run table

Selected/reused values marked † are inferred from the commit delta and the workflow version (no log for that run); all others are read from plan logs.

| # | Run | SHA | Event | Conclusion | Queued → started | Wall | Selected / reused | Groups (S/F/C) | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46982714685 | `dc2042a` | dispatch | success | 0 min | 11.5 min | 45 / 0 | 5/0/0 | all 45 built |
| 2 | 47459124592 | `99d5fe0` | push | cancelled | 0 | 7.5 | 95 / 0 † | 0/0/5 | superseded by run 3 |
| 3 | 47459951637 | `025fee4` | push | cancelled | 0 | 1.6 | 95 / 0 † | 0/0/5 | superseded by run 4 |
| 4 | 47460104042 | `497661c` | push | success | 0 | 23.4 | 95 / 0 | 5/0/0 | all 95 built |
| 5 | 48856044837 | `13e636e` | push | cancelled | 0 | 50.1 | 184 / 0 | 0/2/3 | group 1 killed (143) while building `ExactUnbalanceEight`; group 3 `BThreeBlockLaw/Bounded.lean:13` line-length lint; groups 2/4/5 cancelled |
| 6 | 48864922048 | `44bdfc0` | push | failure | 0 | 137.5 | 184 / 0 | 3/2/0 | groups 1 and 2 failure (no log; the follow-up commit names memory demand for the two large quantum query proofs — inference) |
| 7 | 48877345746 | `7ee92fc` | push | success | 0 | 173.3 | 184 / 0 | 5/0/0 | all 184 built; group 1 173 min |
| 8 | 50908627515 | `b520eda` | push | cancelled | 0 | 94.5 | 197 / 0 | 1/3/1 | groups 3/4/5 failure (no log; the swap fix at `e7d8a14` follows); group 1 cancelled (cause not logged; the fix push followed 2.6 min later); group 2 success |
| 9 | 50926237645 | `9379fbf` | push | cancelled | 0 | 5.6 | 13 / 184 † | 0/0/5 | superseded by run 10 |
| 10 | 50927171072 | `e7d8a14` | push | success | 0 | 63.6 | 13 / 184 | 5/0/0 | all 13 selected built; group 1 63 min |
| 11 | 50964215943 | `e18ec6c` | push | success | 0 | 0.2 | 0 / 184 | build skipped | vacuous success (`count=0`) |
| 12 | 51430986641 | `00d8007` | push | failure | 0 | 16.0 | 14 / 185 | 2/3/0 | group 1 killed (143), group 3 thrackle lint, group 5 zaremba lint |
| 13 | 51434246709 | `37cdde5` | push | cancelled | 0 | 1.4 | 8 / 191 † | 0/0/5 | cancelled ~87 s in; cause unknown |
| 14 | 51434650475 | `7b4591f` | push | cancelled | 0 | 350.4 | 8 / 191 † | 4/0/1 | group 1 `ExactGapFamilyTwo` hit 350-min timeout |
| 15 | 51438228280 | `fa9259a` | push | cancelled | 331.5 | 682.0 | 13 / 197 | 4/0/1 | group 1 hit 350-min timeout; groups 2–5 success |

Run 15 was created 2026-12-23T21:06:59Z but its plan job started 2026-12-24T02:38:30Z: with `cancel-in-progress: false`, it waited 5.5 hours for run 14's group 1 to time out. The badge in the README points at this run, which is `cancelled` — the "Lean checked" badge is not green.

### 2.3 The pinned run 51438228280

Plan log (2026-12-24T02:38:47Z):

```
last verified ancestor on main: e18ec6c6a430dd85026b8e6f919210b4a71fa3b7
Comparing complete Lake projects against e18ec6c…
Verified at 00d80073… in job 158923708802: binary-rota…, depolarizing…, mub-ten-six…/MubSixMaximum
Verified at 00d80073… in job 158923708898: hadwiger…/HadwigerNelsonSeven, hamiltonian…, lieb-thirring…/LiebThirringSum
…identical to verified … at e7d8a14: casas, g1-odd→G1Odd, g1-window→G1Window, harmonic-interval, lundberg→LundbergFamilyCap, pair-mortality-orbit→PairMortalityOrbit
problems/exact-query-all-gaps/lean/ExactUnbalanceEight: identical to verified problems/exact-query-unbalance-eight/lean
Building 13 of 210 Lake projects; reusing 197 verified projects
group 1: problems/exact-query-all-gaps/lean/ExactGapFamilyTwo
group 2: problems/borcea-one-variance-degree-four/lean
group 3: problems/thrackle-pattern-laws-even-eight/lean
group 4: problems/zaremba…, mub-ten…/MubTenMaximum, lieb-thirring…/LiebThirringPair, harmonic-valence…/ColumnTwoPencil, exact-query-all-gaps/ExactQueryAllGaps
group 5: hadwiger…/HadwigerAndPlane, tridisc-tetrablock…, pair-mortality…/PairMortalityFinite, ppt-squared…, bordered-horn…
```

Groups 2–5 all succeeded (88.3, 11.1, 16.2, 13.7 min). Group 1 ran 02:38:52 → 08:28:57 = **350.1 min and was cancelled at the 350-minute timeout**, in the middle of `BaseH4`. Before that it had built `BasePackG5` (02:46:18 → 04:13:25 = **87 min**) and at least 28 of the project's 79 modules; `BaseH4` ran 04:13:25 → 08:28:57 (**255 min, unfinished**). The project's `largest_modules` list has 12 heavy certificate modules; only 1 of the 12 completed. No captured log anywhere contains `Built ExactGapFamilyTwo.BaseH4`.

My offline replication of the plan (same `ls-tree` inventory, base `e18ec6c`, history `e7d8a14`, six recovered projects) produces exactly **13 selected / 197 reused** and the same group membership, so the plan's arithmetic is reproducible and correct; the failure is the build budget for one project, not a plan bug.

### 2.4 Run 51430986641 (`00d8007`) failures

| Group | Projects | Conclusion | Duration | Error |
|---|---|---|---|---|
| 1 | `ExactGapFamilyTwo` | failure (143) | 13.8 min | runner shutdown signal; `df: invalid option -- 'M'`; `Swap: 3.0Gi` only |
| 2 | `binary-rota`, `depolarizing`, `MubSixMaximum` | success | 15.8 min | — |
| 3 | `thrackle`, `tridisc`, `ExactQueryAllGaps` | failure | 5.2 min | `ConwayThrackle/RankParity.lean:148:100` and `CurveIndex/Jump.lean:357:100`: "This line exceeds the 100 character limit" |
| 4 | `hamiltonian`, `HadwigerNelsonSeven`, `LiebThirringSum` | success | 14.1 min | — |
| 5 | `zaremba`, `HadwigerAndPlane`, `MubTenMaximum`, `LiebThirringPair` | failure | 3.3 min | `ZarembaSeven/Glue.lean:176:100`: same lint |

The group 3 and group 5 failures are **style-lint failures promoted to errors** (`weak.linter.mathlibStandardSet = true`, `warningAsError = true`), not elaboration failures: the proofs up to that point had checked. Group 3 stopped at `thrackle` (both errors are in that bundle: `ConwayThrackle/RankParity.lean:148` and `CurveIndex/Jump.lean:357`), so `tridisc` and `ExactQueryAllGaps` were never reached; group 5 stopped at `zaremba`, so `HadwigerAndPlane`, `MubTenMaximum`, and `LiebThirringPair` were never reached. The group 1 death is different: the workflow's ExactGapFamilyTwo swap block computed the free-disk size with `df -PM`, which GNU `df` rejects (`df: invalid option -- 'M'`). The pipeline's exit status came from `awk`, so `set -e` did not fire; `free_mib` was empty, `size` became −4096, and the `if ((size > 0))` guard skipped swap creation. The job then ran with the runner's 3 GiB swap and was killed at 13.8 min; the log records a runner shutdown signal (exit 143), not a Lean error, so memory pressure is the plausible cause but not a proven one. `37cdde5` fixed this (`df -Pk`, `/1024`, `set -o pipefail`, and a fail-closed `size < 32768` check); the pinned run shows `Setting up swapspace version 1, size = 48 GiB` and `Swap: 50Gi`.

### 2.5 Repair commits and re-verification

`37cdde5` changed the Lean sources of exactly the five projects that either failed or were not reached at `00d8007`: `ExactGapFamilyTwo`, `MubTenMaximum`, `thrackle`, `tridisc`, `zaremba`. Its own run (13) was cancelled after 87 seconds, so it verified nothing. `7b4591f` changed no Lean source (workflow only); its run (14) verified groups 2–5 (7 projects) but group 1 (`ExactGapFamilyTwo`) timed out at 350 min. `fa9259a` changed no Lean source (README + workflow); its run (15) rebuilt the 12 changed/new projects and verified them, and again timed out on `ExactGapFamilyTwo`.

So the repair chain is: 5 projects repaired → 5 re-verified (plus 7 others) at `fa9259a`; 1 project (`ExactGapFamilyTwo`) repaired → never re-verified. The cancelled run 14's successes were not banked by the recovery logic (it scans only `status=failure`), so the 7 projects were rebuilt at `fa9259a` — wasted compute, no coverage loss.

### 2.6 Final verification coverage at `fa9259a`

| Bucket | Projects | Evidence |
|---|---|---|
| Direct success at pinned SHA | **12** | run 15 groups 2–5, job conclusions success |
| Identical inputs verified at an ancestor | **197** | 184 at `7ee92fc` (run 7, all 5 groups); 1 `ExactUnbalanceEight` matching the base `exact-query-unbalance-eight`; 6 at `e7d8a14` (run 10) — `casas`, `harmonic-interval`, `G1Odd`, `G1Window`, `LundbergFamilyCap`, `PairMortalityOrbit`; 6 recovered from `00d8007` (run 12 groups 2 and 4) |
| No successful build evidence | **1** | `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` |
| **Total** | **210** | matches the plan log "13 of 210" |

Read the other way: **198 of 210** projects have no direct build at the pinned SHA. Of those, 197 carry an identical-input receipt from an ancestor and 1 carries none. The 12 direct builds are 6 new results (`ExactQueryAllGaps`, `HadwigerAndPlane`, `LiebThirringPair`, `MubTenMaximum`, `thrackle`, `zaremba`) and 6 re-released projects whose Lean inputs changed on 23 Dec (`borcea`, `bordered-horn`, `ppt`, `tridisc`, `ColumnTwoPencil`, `PairMortalityFinite`); the 197 are the unchanged remainder.

The 197-reuse bucket is genuinely content-addressed: I compared each reused project's `(mode, blob)` tuple at `fa9259a` with the tuple at the commit that built it, and found no case where the inputs changed but the project was still reused. The 184 at `7ee92fc` are byte-identical in their Lake inputs through `b520eda`, `9379fbf`, `e7d8a14`, and `e18ec6c` (deltas: additions only, then a pure 13-bundle deletion). The 6 recovered from `00d8007` are exactly the 6 projects whose groups succeeded there and whose inputs survived `37cdde5` unchanged.

### 2.7 Soundness of the recovery logic

**What is sound.** The reuse key is the full set of file modes and blob IDs under each Lake root, so a changed byte or mode changes the key. The recovered-group path (`finished_projects`) requires the failed run's `head_sha` to be in `git rev-list --first-parent base..parent`, the run to be a `push` on the same branch, the plan job to have succeeded, the group job to have concluded success, and the project to appear in that group's plan-log line. It then keys the recovered project by its inputs at that SHA, not by its path. All five conditions held for the 6 recovered projects, and their inputs are identical at `fa9259a`. No false reuse was found.

**What is weak.**

1. **The base is trusted wholesale.** `verified = {inputs: project for project, inputs in inventory(base)}` treats every project at the last successful commit as verified without checking that the base run built it. At `e18ec6c` the run succeeded in 13 s with `count=0` and the build job skipped: a green run that certifies only "the remaining 184 match previously built content." The induction is sound here because those 184 were built at `7ee92fc`, but the mechanism lets a deletion-only commit become the trust root, and the run summary does not record which ancestor actually built each reused project.
2. **Cancelled runs are invisible.** The GitHub query is `workflows/lean.yml/runs?event=push&status=failure`. A cancelled run's successful groups are not recovered (run 14's 4 successful groups were ignored), and a cancelled run's failed groups are also not recovered (safe direction, but it means a timeout leaves no trace in the reuse map). Runs 13 and 14 are both `cancelled`, so neither contributes.
3. **The recovery trusts the plan log.** The group listing is parsed from the failed run's plan log with a regex. A writer with push access to `main` could in principle forge a `group N: problems/...` line and a successful job to skip a build. This is self-trust today (one account), but it becomes a real boundary if collaborators are added.
4. **The API scan is first-page only.** `runs?event=push&status=failure` returns the default page (30); with 15 runs this is fine, but it is not paginated.
5. **No input-changed-but-reused case was found**, so the main theoretical loophole did not materialise. The 6 recovered projects are the exact 6 whose inputs survived the repair commit.

### 2.8 Was group 1 ever verified elsewhere?

No. `ExactGapFamilyTwo` was added at `00d8007`; it did not exist at `e7d8a14`, so the fully green 21 Dec run (run 10, all 5 groups) could not have built it. Its only prior appearances are run 12 group 1 (killed at 13.8 min), run 14 group 1 (350-min timeout), and run 15 group 1 (350-min timeout). The 21 Dec tree's group 1 was `borcea-one-variance-degree-four` (success). There is no commit at which `ExactGapFamilyTwo` has a successful build.

---

## 3. Attribution, metadata, and security

**Authorship.** All 15 commits are authored and committed by `SOTA PROJECT`. Fourteen use `741586+continuable-intelligence@users.noreply.github.com`; the first (`dc2042a`) uses `741586+alvovich@users.noreply.github.com`. The numeric ID 741586 is the repository owner and the sole contributor. The GitHub user API for `continuable-intelligence` returns id 741586, display name **"Artist 0.4"**, created **2011-04-20**, updated 2026-12-15; `api.github.com/users/alvovich` returns 404. The noreply email therefore records a username change: the account was `alvovich` when the first commit was authored on 2026-12-02 and is `continuable-intelligence` by 2026-12-23. "SOTA PROJECT" is a persona on a 2011-era personal account, not an organisation or a fresh bot account.

**Signatures and trailers.** All 15 commits are unsigned (`%G? = N`). No `Co-authored-by`, `Signed-off-by`, or other trailers; the only trailer is `skip-checks: true` on `dc2042a`, a checks-bypass directive the workflow does not implement. `13e636e` has author date 10:25:38 and committer date 11:11:19, indicating an amend/rebase before push; every other commit has author date = committer date.

**Repository state.** Created 2026-12-02T22:11:43Z; first commit authored 22:01:36Z (local commit predates repo creation, as expected for an API-seeded repo); pushed_at 2026-12-23T21:06:57Z; size 116,395 KB; default branch `main`; **license null**; 0 stars, 0 forks, 0 watchers, 0 issues, 0 PRs, 0 tags, 0 GitHub releases; `has_projects` true, `has_wiki` false, `has_pages` false. The only workflow is `lean.yml`, created 2026-12-02T22:12:07Z. There is no `LICENSE`, `CITATION.cff`, `AUTHORS`, `CONTRIBUTORS`, or `SECURITY.md` in the tree.

**Workflow security.** Strengths: SHA-pinned actions; `contents: read` + `actions: read` only; `persist-credentials: false`; no secrets; no `pull_request_target`; GitHub and Mathlib caches disabled; `PREVIOUS_PUSH` validated with `re.fullmatch("[a-f0-9]{40}")` and an ancestor check before use; `gh api` logs captured to a pipe with `--allow-escape-sequences` rather than a terminal; `BASE`/`HISTORY`/`SCOPE` passed via `env:` rather than interpolated into shell. Residual risks: `lake build` executes PR code on hosted runners (compute abuse, no secret exposure); `lake exe cache get` downloads Mathlib oleans without a workflow-level hash check; the recovery path trusts main-branch logs (self-trust); the `pull_request` trigger uses the PR's workflow file, so a PR can change the workflow, though the token stays read-only and no secrets are present.

**Verification depth.** `lake build` elaborates and kernel-checks each declaration, but the workflow does not run an independent kernel re-check: `lean-action` inputs are `leanchecker: false`, `lean4checker: false`, `nanoda: false` (the `nanoda-allow-sorry: true` line in the action's input dump is inert while `nanoda: false`). `native_decide` appears in 44 `.lean` files, which trusts the compiler for the evaluated decision; there are **0** `sorry` and **0** `axiom` declarations at `fa9259a` (the 20 `admit` and 6 `partial` grep hits are English prose in docstrings, not tactics), and 68 files contain `#print axioms` checks. The uniform pinning is a strength: all 210 projects use `leanprover/lean4:v4.33.1` and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, matching the site's `lean: 4.33.1`.

**Site attribution.** `results.js` has 202 records and a 169-entry `authors` map, but that map indexes *cited related-work authors*, not result bylines; the records have no author field. The catalogue presents the results without per-result attribution beyond the repository persona.

---

## 4. Findings

Severity and confidence are independent. Evidence refs are commit SHAs, paths, run/job IDs, or log lines.

| ID | Severity | Confidence | Finding | Evidence | Remedy |
|---|---|---|---|---|---|
| GH-01 | high | high | The release log is written before verification; three of the four public release rows have red or cancelled runs | `99d5fe0` + run 47459124592 (cancelled, superseded by run 3); `13e636e` + run 48856044837 (cancelled, groups 1/3 failure); `b520eda` + run 50908627515 (cancelled, groups 3/4/5 failure); `00d8007` + run 51430986641 (failure); `fa9259a` + run 51438228280 (cancelled, group 1 unbuilt); `dc2042a` run 1 success only at 22:24:52Z, 23 min after the 22:01:36Z commit | Gate the publication-log row on a green run for the release tree |
| GH-02 | high | high | `ExactGapFamilyTwo` has no successful build at any commit while its README claims kernel checking | run 15 plan group 1; job 159134136944 cancelled 350.1 min; job 158936341183 cancelled 350.1 min; job 158923708889 failure 13.8 min; no `Built ExactGapFamilyTwo.BaseH4` in any log; `problems/exact-query-all-gaps/README.md` "each checked by the Lean kernel" | Build BaseH4 in a dedicated job / split the module / label the project not CI-verified |
| GH-03 | medium | high | Certificate swap silently disabled by invalid `df -PM` at `00d8007` | run-51430986641.log group 1: `df: invalid option -- 'M'`, `Swap: 3.0Gi`; job 158923708889 exit 143; fix at `37cdde5` (`df -Pk`, `pipefail`, min 32768 check); run 15 shows 48 GiB swap | Keep the fail-closed check; assert `swapon --show` |
| GH-04 | medium | high | The 21 Dec release and its withdrawal are erased from the public release log and site | README 4 rows; `e18ec6c` deletes the 21 Dec row; site `releases` 4 entries; 5 restored records dated 2026-12-23 though first added at `b520eda`; 8 consolidated ids absent | Publish a dated correction/withdrawal log; keep the withdrawn row marked |
| GH-05 | medium | high | "18 results" is 9 new + 9 re-releases of the withdrawn entries | `00d8007` adds 10 (9 new + tridisc replacement); `fa9259a` adds 8 (5 restorations + 3 consolidations); site 18 records = 9 new + 9 re-releases | Report "9 new, 9 re-published/consolidated" |
| GH-06 | medium | high | Re-published READMEs drop explicit "this restriction is ours / that we state" caveats | `borcea`, `bordered-horn`, `ppt`, `casas` README diffs `b520eda → fa9259a`; Lean statements unchanged | Restore scope-ownership sentences; add a machine-readable scope field |
| GH-07 | medium | high | A vacuous `count=0` success can become the verification base | run 50964215943 success in 13 s, build skipped; `e18ec6c` delta removed 13 changed 0; plan logs use base `e18ec6c` | Record base provenance per reused project; require a non-vacuous attestation |
| GH-08 | low | high | Recovery scans only failed runs, ignoring successful groups in cancelled runs | workflow `status=failure`; run 51434650475 cancelled with groups 2–5 success; run 15 rebuilt 7 projects that had succeeded at run 14 (inference) | Also scan `status=cancelled`, recover per-job successes |
| GH-09 | info | high | Single-account persona, formerly `alvovich`, unsigned commits, no external review | 14× `741586+continuable-intelligence@…`, 1× `741586+alvovich@…` (`dc2042a`); contributor id 741586; user API name "Artist 0.4", created 2011-04-20; `/users/alvovich` 404; `%G? = N`; 0 stars/forks/issues/PRs/tags/releases | Disclose human/automation split; sign release commits; invite review |
| GH-10 | medium | high | No license file | `repo.json license=null`; top-level tree has no `LICENSE`; README has no license section | Add explicit license terms |
| GH-11 | low | high | Commit metadata anomalies | `13e636e` committer date 11:11:19 vs author 10:25:38; `dc2042a` body `skip-checks: true`; run 1 is `workflow_dispatch` with no push run for the initial push | Document the pipeline; drop the dead trailer |
| GH-12 | info | high | CI security posture is sound, with bounded residual risks | permissions read-only; SHA pins; `persist-credentials: false`; caches off; `PREVIOUS_PUSH` regex + ancestor check; log capture with `--allow-escape-sequences` | Keep; add first-time-PR approval and a Mathlib cache hash check |
| GH-13 | info | high | Verification depth is `lake build` only; no independent kernel re-check | lean-action `lean4checker/nanoda: false`; `native_decide` in 44 files; 0 `sorry`, 0 `axiom`; 68 files with `#print axioms` | Run `lean4checker` on a sample or all |
| GH-14 | info | high | No evidence that the withdrawal concealed a proof failure (negative finding) | g1 73/73 blobs identical; casas/harmonic-interval 0 Lean changes; pencil 30/32, pairmortality 18/19; borcea/bordered-horn/ppt comment-only; tridisc claim preserved via `IsFailureWitness` and strengthened | None; keep the proof bytes as the audit trail |
| GH-15 | info | high | Reproducibility strengths: uniform pinning and an independently reproducible plan | 210/210 `lean-toolchain = leanprover/lean4:v4.33.1`; 210/210 mathlib `0df444a…`; offline replication gives 13 selected / 197 reused and the same groups; site commit matches pin | None; keep the pinning discipline |

**Severity rationale.** GH-01 and GH-02 are high because the public claim is "Lean checked" and the release gate does not establish it for the release commit (GH-01) or for one specific project at all (GH-02). Neither is "critical" under the review rubric because the proofs may still be correct; the defect is evidence and process, not a demonstrated false theorem. GH-04–GH-06 are medium: the underlying results are preserved, but the public record loses a release, overstates novelty, and drops scope caveats. GH-10 is medium for a public corpus with no reuse terms. GH-14 and GH-15 are explicit negative findings / strengths.

---

## 5. Method application log

Every assigned method was read (`SKILL.md` + `workflow.md` under `/Volumes/GitVault/Username/docxology/Public/CogSecSkills/skills/<group>/<slug>/`) and applied; limits are stated where the method could not be fully exercised.

| Method | Applied to | Result | Limits |
|---|---|---|---|
| `critical_review.reproducibility_assessment` | Data/code availability, environment, seeds, result match | Public pinned repo; Lean 4.33.1 + Mathlib `0df444a` pinned for all 210; deterministic, no seeds; direct execution not attempted → execution "not assessable"; CI receipts used for match. Overall **partially reproducible / not independently executed** | No build run; one project has no receipt |
| `critical_review.project_critical_review` | Whole repo, release gate, claims | BLUF + adversarial/constructive passes; verify-the-verifier = offline plan replication (13/210, same groups) plus a negative control on the release log | No independent build; no maintainer interview |
| `critical_review.red_team_review` | Adversary = publisher maximizing apparent verification | Ranked paths: publish-before-green (5×4), vacuous base (4×4), log erasure (5×3), kernel claim for an unbuilt project (3×5); all remediable | Hypothetical adversary; intent not observed |
| `critical_review.logical_coherence_review` | Argument "release log + badge ⇒ every entry Lean-checked" | Valid only with the hidden premise "every entry has a successful build at or before release"; premise fails for 1/210 and for the 13-entry release at publication; "18 new" invalid for 9 | Math correctness out of scope |
| `critical_review.claim_evidence_audit` | Publication log, kernel claims, badge, "18 results" | "202 in collection" well-supported; "18 results" overclaim (9+9); "each checked by the Lean kernel" overclaim for `ExactGapFamilyTwo`; badge cancelled | Local builds unobservable |
| `counterintelligence.denial_and_deception_detection` | Scenario: withdraw a failed result, re-add consolidated, erase the row | Capability/motive/opportunity present; indicators for concealment = log deletion, caveat removal, no reason; against = byte-identical proofs, preserved history, all 13 returned. Plausibility **low** for proof concealment, **medium** for framing management | No private notes |
| `counterintelligence.indicators_of_deception_analysis` | MOM / POP / MOSES / EVE | MOM present; POP none (3-week repo); MOSES high (all channels owner-controlled) but git is append-only; EVE favours editorial consolidation. Composite **low–moderate** | No independent channel |
| `counterintelligence.analytic_process_hardening` | Author → commit → CI → README/site → public | Top surfaces: release log, site date generator, CI base selection. Controls: green-CI gate, correction log, base provenance, signed commits, external rebuild | Recommendations only |
| `osint_integrity.metadata_integrity_check` | Commit/repo/account metadata | Consistent with one automated publisher (id 741586); anomalies: `alvovich` email on `dc2042a`, committer-date skew on `13e636e`; no forged-author evidence beyond the persona rename | GitHub does not expose rename history |
| `osint_integrity.chain_of_custody_documentation` | Clone, API snapshots, logs, site capture | Hashes in `logs/MANIFEST.json`; clone at pinned commit; site capture manifest. **Gap:** no capture of the site at `b520eda`/`e18ec6c` | No Wayback capture |
| `osint_integrity.claim_provenance_verification` | "202 results", "18 published" | "202" traces to 202 bundles at the pin; "18" traces to 18 additions, 9 of them re-releases; the 21 Dec release is missing from the chain. Verdict **partially verified, scope drift on "new"** | Site generator source not in snapshot |
| `research_methods.evidence_grading` | Each evidence item | A/1 git objects and CI logs; A/2 API snapshots; B/2 site capture; C/3 intent inferences. Strong on mechanics, weak on motive | Single-fetch API |
| `research_methods.analytic_confidence_assessment` | Per-finding tiers | High for coverage/chronology/metadata; medium for withdrawal-reason findings; weakest-dimension rule applied | No build, no author statement |
| `research_methods.calibrated_estimation` | Three numeric estimates | P(`ExactGapFamilyTwo` completes under current 350-min config) ≈ 0.1; P(withdrawal primarily editorial/attribution) ≈ 0.7; P(hidden math error in the 13) ≈ 0.15. Calibration unverified | Sparse reference class |
| `sat.analysis_of_competing_hypotheses` | H1 editorial consolidation; H2 math repair; H3 verification re-anchoring; H4 priority/legal | H1 and H3 least disconfirmed; H2 disconfirmed by byte-identical Lean content; H4 untested. Most diagnostic item: Lean blob identity across the withdrawal | No private comms |
| `sat.key_assumptions_check` | Coverage claim | Load-bearing/uncertain: (a) group success proves every listed project built (supported by `check=True` + log markers); (b) site date = publication date (it is not, strictly); (c) 210-project denominator (matches plan). Collapse tests recorded | (a) verified only for logged runs |
| `sat.chronologies_and_timelines` | 15 commits, 15 runs, release/withdrawal | Clusters: release commits followed by red runs; 3 h between green `e7d8a14` and withdrawal; 5.5 h queue before the pinned run. Gaps: no initial-push run; 8 runs without logs; no 21–22 Dec site capture | Timestamps not independently synchronized |
| `sat.premortem_analysis` | "This audit failed badly" | Top causes: (1) `ExactGapFamilyTwo` built locally, CI-only gap (4×4); (2) hidden math error behind comment edits (2×5); (3) site date misread as publication date (3×2); (4) `alvovich` attribution wrong (2×3); (5) clone diverges from public repo (1×5). Leading indicators and mitigations recorded | No build, no author contact |

---

## 6. Limitations and unknowns

- **No builds were run** (assignment constraint). All verification claims are read from CI receipts, git objects, and API snapshots; independent elaboration is the next discriminating check.
- **Logs exist for 7 of 15 runs** (1, 5, 7, 10, 11, 12, 15). Runs 2, 3, 4, 6, 9, 13, 14 have only job-level conclusions; selected/reused counts marked † are inferred from the commit delta and the workflow version.
- **The pre-withdrawal site state is not archived.** I cannot establish whether the site showed 197 records on 21 Dec or whether the withdrawal was ever publicly visible there; the current site shows 202 records and four releases.
- **The withdrawal reason is not recorded.** The commit message states the fact, not the cause; the intent analysis (ACH) is inference from content and timing.
- **The `alvovich` rename** rests on the noreply email plus the shared numeric ID; the API 404 is consistent but not definitive proof of the rename direction.
- **The site generator** (`build-catalogue.cjs`) is not in the snapshot; the date-field derivation is inferred from the observed records.
- **Single-fetch API snapshots** were used; no second independent fetch of runs/jobs was made.
- **The 13 withdrawn results' mathematical correctness** is out of scope; GH-14 only establishes that the Lean bytes were preserved, not that the theorems are true.

## 7. Next checks

1. Build `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` locally or on a larger runner and publish the receipt; this is the single check that would retire GH-02.
2. Split `BaseH4` (and the other 10 unbuilt heavy modules) into smaller modules, or run that project in a dedicated job with a timeout above 600 min.
3. Re-run the pinned workflow with `scope=all` to obtain one green run covering all 210 projects, and record the base provenance for each reused project in the run summary.
4. Archive the site at `b520eda` (or a Wayback capture) to establish what was public on 21 Dec, closing the custody gap.
5. Ask the publisher for the withdrawal reason and a correction-log policy; add the withdrawn row back to the public log with a "withdrawn" marker.
6. Enable `lean4checker` on a sample (or all) projects to test kernel-level re-checking, and consider a hash check on the Mathlib cache download.
7. Add a license, sign release commits, and disclose the human/automation split.

---

### Evidence index

- Commits/trees: `git -C /Volumes/GitVault/Local/tmp/sota-source log/ls-tree/show` at the 15 SHAs; counts in `data/github_history_analysis.json` (`commit_counts`, `deltas`).
- Runs/jobs: `sources/github/workflow_runs.json`, `sources/github/jobs/*.json` (15 files), `sources/github/logs/run-*.log` (7 files, SHA-256 in `logs/MANIFEST.json`).
- Workflow: `sources/github/workflow_file_lean.yml`; historical blobs `55d1c01`, `3e5aaae`, `43a20f0`, `fd505fb`, `d899b93`, `f72546e`, `873ee47`, `023b51d`, `e198f49`, `a582499`.
- Site: `sources/site/assets/results.js` (`commit`, `records`, `releases`, `authors`), `sources/site/catalogue.html`, `sources/site/MANIFEST.json`.
- Repo/account: `sources/github/repo.json`, `contributors.json`, `pinned_commit.json`; `https://api.github.com/users/continuable-intelligence` (id 741586, name "Artist 0.4", created 2011-04-20); `https://api.github.com/users/alvovich` (404).
- Offline replication: `scripts/analyze_history.py` (inventory and plan reproduction).
