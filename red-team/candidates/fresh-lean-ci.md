# Fresh Lean formalization and GitHub Actions/release audit candidates

**Area:** lean-ci · **Baseline:** 2026-12-25 UTC · **Target:** `continuable-intelligence/continuable-intelligence-mathematical-results` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Fresh clone:** `/Volumes/GitVault/Local/tmp/sota-live` (clean, 15 commits, 202 problem bundles, 210 Lake roots, 4,232 `.lean` files)
**Companion JSON:** `red-team/candidates/fresh-lean-ci.json` (18 candidates)

## BLUF

The CI/Lean pipeline is structurally thoughtful (single Lean 4.33.1 pin, one locked Mathlib revision, content-addressed project reuse, SHA-pinned actions, read-only permissions), but the published tree is not green and several concrete gaps remain. The headline failure is unchanged: **`ExactGapFamilyTwo` cannot complete inside the 350-minute hosted job**, so the pinned HEAD is cancelled and the top-level "Lean checked" badge is red. Fresh inspection adds actionable findings the prior audit did not capture or misstated: **25 lakefiles pin Mathlib by a mutable tag instead of the locked commit**, **57 READMEs omit `lake exe cache get`**, **10 `lean_lib` targets have no root modules**, **workflow hardcoded G1 paths are stale**, **the manual Mathlib cache download is an unverified binary trust boundary**, and **the 27 November 2026 verification/publication claim predates the repository and its first recorded run**. The previous audit's `282 files disable linter.style.longLine` count is a units error: it is **282 occurrences across 74 files** (444 total linter-false occurrences across 121 files).

## Top fresh findings (beyond the prior report)

1. **25 lakefiles use the mutable Mathlib tag `v4.33.1`** instead of the commit `0df444a360eaa60ab8c11dca51a86af692955474` pinned in all 210 manifests. The tag currently resolves to that commit; a `lake update` or regenerated manifest could drift. (FRESH-LEAN-CI-09)
2. **57 README files under `problems/` contain `lake build` but never mention `lake exe cache get`**, including the token-sliding-distances README linked from the root build example. (FRESH-LEAN-CI-08)
3. **10 `lean_lib` declarations in nine lakefiles expect non-existent `<Name>.lean` root modules** (e.g. `G1AbsStability`, `FivePointFuglede`, `CurveIndex`), making direct `lake build <Name>` fail although default `lake build` succeeds via imports. (FRESH-LEAN-CI-10)
4. **The workflow keeps deleted G1 paths** (`problems/g1-absolute-stability-exact/lean`, `problems/g1-window-hierarchy-reaches-margin/lean`) in swap conditions and `largest_modules` keys; timeout/swap/serialization policies are scattered hardcoded strings. (FRESH-LEAN-CI-11)
5. **Manual `lake exe cache get` downloads 8,690 precompiled Mathlib archives from `mathlib4-master` with no cryptographic content-hash verification** in the pinned Mathlib cache code; `use-mathlib-cache: false` on lean-action does not prevent this. (FRESH-LEAN-CI-12)
6. **The 27 November 2026 verification claim has no repository artifact**: initial commit `dc2042a` is dated 2026-12-02T22:01:36Z and says the 27 Nov verification built all 45 projects and audited declarations; the repo was created 22:11:43Z and the first workflow run was 22:13:24Z. (FRESH-LEAN-CI-17)
7. **Reuse protocol blind spots**: the base tree is trusted wholesale (including a zero-build run), and the workflow/checker version is not part of the reuse key, so future strengthening of gates would skip 197 reused projects. (FRESH-LEAN-CI-04)
8. **Concurrency serialization:** one group with `cancel-in-progress: false` made run 15 wait 5h31m behind run 14's timed-out heavy job and then run another 5h50m to cancellation. (FRESH-LEAN-CI-14)
9. **Thrackle README labels the unproved `ConwayThrackle.Statement` definition as "Theorem 1"** while saying every numbered statement is proved. (FRESH-LEAN-CI-18)

## Prior-audit corrections / confirmations

- **LV-07 units error:** `linter.style.longLine false` occurs **282 times across 74 files**, not in 282 files. All `linter.* false` occurrences are **444 across 121 files**. `maxHeartbeats` occurs 442 times across 134 files (10 files ≥20,000,000); `BaseH4.lean:488` is 40,000,000.
- **GH-11 skip-checks interpretation:** `skip-checks: true` is a GitHub-recognized commit-message workflow-skip trailer (documented under GitHub's "Skipping workflow runs"), not merely an unimplemented repository convention. `dc2042a` has that trailer and no push run; its only run is `workflow_dispatch` 46982714685. This explains the missing initial push run and strengthens the release-gating finding.
- **GH-03 (df -PM) is historical, not current:** run 12 at `00d8007` has `df: invalid option -- 'M'` (`sources/github/logs/run-51430986641.log:1790`), but `37cdde5` fixed it and the pin uses `df -Pk` (workflow line 316). It is not filed as a current candidate, except as history in FRESH-LEAN-CI-01 notes.
- **Prior coverage/statement counts confirmed:** 210 roots, 210 toolchains all `leanprover/lean4:v4.33.1`, all manifests Mathlib `0df444a...`, 192 `Statement.lean` files across 165 roots / 157 problems, 45 problems prove directly, 1,270 README declaration links verified clean by prior audit (I independently checked 2,339 relative links with 0 broken). All 4,230 non-lakefile `.lean` files are reachable from `defaultTargets`; all explicit `roots`/`globs` entries exist.
- **Current static scan confirms prior LV-05 positive:** after comment/string stripping, 0 code hits for `sorry`, `admit`, `axiom` declarations, `native_decide`, `unsafe`, `opaque` declarations, `extern`, `implemented_by`, `#exit`, `#eval`; one benign macro (`ConwayThrackle/RankParitySum.lean:218`) and one `run_cmd` axiom self-audit (`UnitaryDilation.lean:12`). Zero current proof-escape constructs, but no CI gate prevents future ones.

## Candidate summary

| ID | Severity | Category | Submit-ready | Title |
|---|---|---|---|---|
| FRESH-LEAN-CI-01 | major | verification | yes | ExactGapFamilyTwo cannot complete in the hosted Lean job, leaving one of 210 roots unverified |
| FRESH-LEAN-CI-02 | major | verification | yes | Published HEAD has no green Lean run and the README Lean checked badge is failing |
| FRESH-LEAN-CI-03 | major | release-history | yes | Release log is not gated on green verification and main has no required status check |
| FRESH-LEAN-CI-04 | medium | workflow | yes | Verification reuse trusts whole base trees and omits the workflow/checker version from the key |
| FRESH-LEAN-CI-05 | minor | workflow | yes | Group recovery ignores cancelled and timed-out runs, discarding successful groups |
| FRESH-LEAN-CI-06 | major | verification | yes | CI has no axiom, sorry, or native_decide gate and no independent kernel re-check |
| FRESH-LEAN-CI-07 | medium | verification | yes | Widespread linter suppression and very high heartbeat limits weaken CI checks |
| FRESH-LEAN-CI-08 | minor | docs | yes | Fifty-seven problem/Lean READMEs omit `lake exe cache get` from their build instructions |
| FRESH-LEAN-CI-09 | minor | metadata | yes | Twenty-five lakefiles declare Mathlib by mutable tag v4.33.1 instead of its pinned commit |
| FRESH-LEAN-CI-10 | minor | workflow | yes | Ten lean_lib targets in nine lakefiles refer to non-existent root modules |
| FRESH-LEAN-CI-11 | minor | workflow | yes | Workflow keeps stale G1 path conditions and hardcoded heavy-project keys |
| FRESH-LEAN-CI-12 | medium | security | yes | Manual Mathlib cache download is an unverified binary trust boundary |
| FRESH-LEAN-CI-13 | medium | security | yes | pull_request runs untrusted Lean/lake code and PR workflow edits on hosted runners |
| FRESH-LEAN-CI-14 | medium | workflow | yes | Single concurrency group serializes every main push behind the multi-hour heavy job |
| FRESH-LEAN-CI-15 | minor | docs | yes | G1Odd and G1Window lake roots lack per-root README.md files |
| FRESH-LEAN-CI-16 | minor | release-history | yes | Publication log is not anchored to git tags or GitHub Releases |
| FRESH-LEAN-CI-17 | medium | release-history | no | The 27 November 2026 verification/publication claim predates the repository and its first workflow run |
| FRESH-LEAN-CI-18 | minor | statement-fidelity | yes | Thrackle README lists the unproved Conway Statement definition as Theorem 1 |

## Key evidence snapshot

- **ExactGapFamilyTwo timeout:** run 51438228280 group 1 cancelled 02:38:52→08:28:57Z; `Built ExactGapFamilyTwo.BasePackG5 (5096s)` (log:2667), `Building ExactGapFamilyTwo.BaseH4` (log:2669), `The operation was canceled` (log:2690). Run 14 repeated the 350-minute timeout (jobs/51434650475.json).
- **Badge:** `red-team/live/badge.svg:2` → `<title>Lean checked - failing</title>`; README.md:3 points to `lean.yml/badge.svg?branch=main`; latest success run 50964215943 built nothing (jobs/50964215943.json build job skipped; log:197 "scope: 13 project(s) changed" from withdrawn deletions).
- **Release gate:** `sources/github/branches.json` main `protected=false`; release runs 99d5fe0/13e636e/b520eda/fa9259a cancelled and 00d8007 failed; `dc2042a` body has `skip-checks: true` and only a workflow_dispatch run.
- **Reuse:** workflow line 154 trusts all base inventory; inventory only reads `problems` (line 83); run at e18ec6c used older workflow; pinned plan reused 197 (log:309).
- **Recovery:** only `workflows/lean.yml/runs?event=push&status=failure` (line 127); run 14 groups 2–5 succeeded but is cancelled, so not recovered; run 15 rebuilt those projects.
- **No gate:** workflow lines 252–260; log lines 459–462 `leanchecker: false`, `lean4checker: false`, `nanoda: false`, `nanoda-allow-sorry: true`; 230 `#print axioms` occurrences in 68 files are informational; only `UnitaryDilation.lean:12` run_cmd checks 9 declarations.
- **Build-doc omission:** root README:462–471 includes `lake exe cache get`; `problems/token-sliding-distances/README.md:29-34` omits it; 57 READMEs under `problems/` contain `lake build` and never `cache get`.
- **Tag pins:** 24 TOML lakefiles + `problems/isoholonomic-exact-minimum/lean/lakefile.lean:12` use `v4.33.1`; manifests pin `0df444a...`; remote tag currently resolves to `0df444a...`.
- **Broken lean_lib roots:** 10 declarations across 9 lakefiles; local Lake 4.35 reproduction: default `lake build` succeeds, `lake build Sub` fails "no such file ... Sub.lean".
- **Stale workflow paths:** lines 241–242 and 289–290 mention G1 paths deleted at e18ec6c; `test -e` false.
- **Cache:** workflow lines 259–260 disable lean-action cache, but lines 296–298 run `lake exe cache get`; log:638 downloads 8690 files from `lakecache.blob.core.windows.net/mathlib4-master`; Mathlib `Cache/Requests.lean:445–463` renames downloaded `.part` after HTTP success without a cryptographic digest check.
- **27 Nov provenance:** `git show dc2042a:README.md:131` claims 27 Nov 2026 verification; commit author 2026-12-02T14:01:36-08:00; repo created 2026-12-02T22:11:43Z; first run 2026-12-02T22:13:24Z.
- **Thrackle:** README:61–67 labels `ConwayThrackle.Statement` (def at Statement.lean:55) as Theorem 1; no theorem mentions `ConwayThrackle.Statement`.

## Method / prose coverage

- Parsed all 210 lakefiles (208 TOML + 2 Lean), manifests, and toolchains; compared lakefile `require` pins to manifests; computed import reachability from `defaultTargets` and explicit layers; checked every `Claim`-style table row for Statement links; checked all 57 build blocks; checked 2,339 relative links.
- Read the full workflow and all 15 job sets; compared 10 workflow versions across commits; inspected all 7 captured logs; checked run/job timeline for queue, timeout, and recovery.
- Fetched the pinned Mathlib cache implementation (`Cache/Requests.lean`, `Cache/Main.lean`) at `0df444a` to inspect download/clean behavior; no target repo writes or GitHub calls.
- Verified live badge and site snapshot: `about.html:56` still claims "Our GitHub workflow builds every project" (prior LV-01), while the pinned run built 12/13 selected and reused 197; README root wording is accurate.

## Limitations

- No Lean 4.33.1 toolchain/Mathlib install locally; the `lean_lib` failure was reproduced under Lake 4.35.0 and no full 4.33.1 build was run.
- GitHub REST API rate-limited during baseline; tags/releases/branch protection come from the authenticated 2026-12-25 snapshot plus `git ls-remote --tags` (empty).
- Logs are absent for 7 of 15 runs; recovery/selection counts for those runs are inferred from commits/job conclusions and the prior offline plan replication.
- 27 Nov provenance is a conservative evidence gap: an external pre-repository verification is plausible; no intent is alleged.
- Mathematical correctness and statement semantics are covered by other lanes; this report focuses on Lean/CI/release evidence and buildability.

## Next checks

1. Run a split/artifact-backed ExactGapFamilyTwo job on a larger runner and record a full-root receipt; then re-check badge and branch protection.
2. Add/lint gate for forbidden proof-escape constructs and an asserted `#print axioms` check; test with negative fixtures.
3. Verify Mathlib cache bytes against a pinned hash manifest; document toolchain/cache trust or enable an independent checker.
4. Confirm 27 Nov 2026 provenance and create tags/GitHub Releases for the publication waves; fix or label the 57 README build blocks and 25 lakefile tags.
5. Validate all 10 `lean_lib` targets and the pruned heavy-project policy under Lean 4.33.1.
