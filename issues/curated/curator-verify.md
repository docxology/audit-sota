# Curator summary — verify (private issue drafts)

Curator: `verify`
Coverage: **24/24 assigned candidates** (19 issues; 4 merge groups covering 9 candidates; 0 dropped).

## Issues

| ID | Severity | Priority | Submit ready | Title | Candidates |
|---|---|---|---|---|---|
| V-01 | major | P1 | yes | ExactGapFamilyTwo cannot finish in the hosted Lean job, leaving one of 210 roots unbuilt and its README kernel-checked wording unqualified | LC-01, OPS-04, MATH-01 |
| V-02 | major | P1 | yes | Published HEAD has no green Lean run, the live badge says failing, and the About page says the workflow builds every project | LC-02, OPS-05 |
| V-03 | major | P2 | yes | Release-log updates are not gated on green Lean verification and main has no required status check | LC-03 |
| V-04 | medium | P2 | yes | Verification reuse trusts whole base trees and omits the workflow/checker version from the reuse key | LC-04 |
| V-05 | minor | P3 | yes | Group recovery ignores cancelled and timed-out runs, discarding successful groups | LC-05 |
| V-06 | major | P2 | yes | CI has no axiom, sorry, or native_decide gate and no independent kernel re-check | LC-06 |
| V-07 | minor | P3 | yes | Widespread linter suppression and very high heartbeat limits weaken CI checks and hide build cost | LC-07 |
| V-08 | minor | P3 | yes | Twenty-five lakefiles declare Mathlib by mutable tag v4.33.1 instead of its pinned commit | LC-09 |
| V-09 | minor | P3 | yes | Ten lean_lib targets in nine lakefiles refer to non-existent root modules | LC-10 |
| V-10 | minor | P3 | yes | Workflow keeps stale G1 path conditions and hardcoded heavy-project keys | LC-11 |
| V-11 | medium | P2 | yes | Manual Mathlib cache download is an unverified binary trust boundary | LC-12 |
| V-12 | medium | P2 | yes | pull_request runs untrusted Lean/lake code and PR workflow edits on hosted runners | LC-13 |
| V-13 | medium | P2 | yes | Single concurrency group serializes every main push behind the multi-hour heavy job | LC-14 |
| V-14 | minor | P3 | yes | G1Odd and G1Window lake roots lack per-root README.md files | LC-15 |
| V-15 | medium | P2 | yes | Fifty-seven problem/Lean READMEs and 44 site commands omit the required `lake exe cache get` build step | LC-08, CD-03 |
| V-16 | medium | P2 | yes | Thrackle table lists Conway's conjecture as a proved Theorem 1 via an unproved `def Statement` | LC-18, MATH-02 |
| V-17 | medium | P2 | yes | Main `Statement` lacks the fixed level in two copositive-six README theorems | MATH-03 |
| V-18 | medium | P2 | yes | Six main `Statement` declarations omit explicit witnesses, uniqueness, or crossing-equality clauses stated in their README theorems | MATH-04 |
| V-19 | minor | P3 | yes | Root README proof links point to supporting or partial declarations instead of the headline theorems in three projects | MATH-05 |

Candidate short names: LC = FRESH-LEAN-CI, CD = FRESH-CATALOGUE-DOCS, MATH = FRESH-MATH, OPS = FRESH-OPS-GOV.

## Merge groups

- **V-01**: FRESH-LEAN-CI-01 + FRESH-OPS-GOV-04 + FRESH-MATH-01 — ExactGapFamilyTwo timeout, missing full build receipt, and unqualified README verification wording.
- **V-02**: FRESH-LEAN-CI-02 + FRESH-OPS-GOV-05 — public verification-status claims: failing badge, no green run at HEAD, and About page "builds every project" wording.
- **V-15**: FRESH-LEAN-CI-08 + FRESH-CATALOGUE-DOCS-03 — missing `lake exe cache get` in record/nested READMEs and generated site commands.
- **V-16**: FRESH-LEAN-CI-18 + FRESH-MATH-02 — thrackle table presenting the unproved Conway `def Statement` as proved Theorem 1.

## Count and evidence corrections applied

- **Pinned CI split:** fa9259a run 51438228280 selected **13** of 210 roots, built **12** directly (groups 2–5 success), reused **197**, and never built **1** (ExactGapFamilyTwo, group 1 cancelled at 350 min after BasePackG5 5096 s and unfinished BaseH4). Do not say "13 built".
- **Head green state:** latest conclusion-success run e18ec6c (50964215943) was plan-only and built zero projects; last substantive green build was e7d8a14 (50927171072) at 197 results; neither attests the 18 newest records. Live badge title: `Lean checked - failing`.
- **Linter/heartbeat counts:** 282 `linter.style.longLine false` occurrences across **74** files (not 282 files); 444 `linter.* false` occurrences across 121 files; 442 `maxHeartbeats` settings across 134 files; 40,000,000 at BaseH4.lean:488. Red-team downgraded LV-07 severity medium→low (mapped to minor).
- **native_decide:** 44 raw `native_decide` tokens are all comment/docstring lines; code has 0 `native_decide` and 0 `ofReduceBool`. V-06 is a missing preventive gate, not an observed unsound proof.
- **Cache-get census:** 44 root record READMEs missing cache get (18 under `## Check the proof`, 8 under `## Build`, 18 under other headings/tail prose — corrects CD-03's stale "36 Check the proof"); plus 13 nested Lean/subproject READMEs = **57** files total; papers.js has 44/202 commands without cache get and 158 with it.
- **Mutable Mathlib pins:** 25 lakefiles use tag v4.33.1 (24 TOML + isoholonomic lakefile.lean); 185 other lakefiles and all 210 manifests use commit 0df444a360eaa60ab8c11dca51a86af692955474.
- **Lean roots/targets:** 210 Lake roots; 208/210 have root README (G1Odd, G1Window missing); 10 `lean_lib` declarations in 9 lakefiles point to absent root modules (Lake 4.35 local repro; 4.33.1 not installed locally, confidence medium).
- **Statement fidelity:** canonical prior SF-01 count is 7 records (3 weakened verdicts + 4 disclosed weaker-form caveats); V-17/V-18 extend the review to fresh records and do not contradict that sample count. Only one record (thrackle) has a theorem-table row pointing to an unproved `def Statement`; the two no-Statement.lean records are a separate SF-06 item.
- **Cross-curator overlaps:** V-03 branch protection overlaps ops-site's branch-protection/signed-commits issue; V-06/V-11 overlap on independent checking; V-01/V-02/V-13 overlap on timeout/concurrency/badge symptoms and are kept separate by root cause as directed.
