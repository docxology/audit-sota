---
id: ISSUE-005
title: "ExactGapFamilyTwo cannot finish in the hosted Lean job, leaving one of 210 roots unbuilt and its README kernel-checked wording unqualified"
severity: major
priority: P1
category: verification
labels: ["lean", "ci", "verification", "timeout"]
confidence: high
submit_ready: false
affected: ["problems/exact-query-all-gaps/lean/ExactGapFamilyTwo", "problems/exact-query-all-gaps/README.md:7,49-53", "problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/Statement.lean:56-59", "problems/exact-query-all-gaps/lean/ExactQueryAllGaps/ExactQueryAllGaps/Statement.lean:65-69", ".github/workflows/lean.yml:221,283-335", "commit fa9259a13ae1a2f902e2bbe50e4909ff180f4154", "GitHub Actions run 51438228280 (job 159134136944)", "GitHub Actions run 51434650475 (commit 7b4591f)"]
source_finding_ids: ["GH-02", "LV-02", "GH-01", "SE-01", "SF-03"]
source_candidate_ids: ["FRESH-LEAN-CI-01", "FRESH-OPS-GOV-04", "FRESH-MATH-01"]
---

## Summary

At the published HEAD fa9259a the pinned Lean workflow selected 13 of 210 Lake projects, reused 197 content-addressed ancestor projects, directly built 12 (groups 2-5 succeeded), and cancelled group 1 (ExactGapFamilyTwo) at the 350-minute timeout. BasePackG5 finished in 5096 s, BaseH4 started at 2026-12-24T04:13:25Z, and the job was cancelled at 08:28:57Z before the remaining 10 certificate modules and the default ExactGapFamilyTwo target ran. Run 14 at 7b4591f timed out the same way; no run shows a completed BaseH4 or full ExactGapFamilyTwo build. The problem README nevertheless says its theorems are each checked by the Lean kernel and that Lean proves every numbered statement, and `scope=all` recovery would still hit the same 350-minute job.

## Impact

Readers, citers and verifiers relying on the catalogue-wide Lean-checked claim cannot know that one of the 210 Lake roots has never completed a CI build at the published commit. It is also the direct reason the main-branch workflow badge is failing and why the 202-result tree has no fully green run.

## Evidence

- `.github/workflows/lean.yml:221` — timeout-minutes: 350 when matrix.projects contains problems/exact-query-all-gaps/lean/ExactGapFamilyTwo, otherwise 300.
- GitHub Actions run 51438228280 log (https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280) — Building 13 of 210 Lake projects; reusing 197 verified projects; group 1: problems/exact-query-all-gaps/lean/ExactGapFamilyTwo.
- GitHub Actions run 51438228280 log — Building ExactGapFamilyTwo.BasePackG5; 04:13:25Z Built ExactGapFamilyTwo.BasePackG5 (5096s); 04:13:25Z Building ExactGapFamilyTwo.BaseH4; 08:28:53Z ##[error]The operation was canceled.
- GitHub Actions run 51438228280 jobs — Build proof projects (group 1) concluded cancelled, started 2026-12-24T02:38:52Z, completed 2026-12-24T08:28:57Z; groups 2-5 concluded success, i.e. 12 projects built directly.
- GitHub Actions run 51434650475 jobs — Run 14 at 7b4591f: group 1 cancelled 2026-12-23T20:48:19Z -> 2026-12-24T02:38:26Z; groups 2-5 success.
- `problems/exact-query-all-gaps/README.md:7,49-53` — Line 7: 'Theorems proved here, each checked by the Lean kernel'; line 49: 'Lean proves every numbered statement of the note'; line 53 table row labels Definition 1 as 'Conjecture 1 ... as one Lean proposition' linked to ExactQueryAllGaps.Statement.
- `problems/exact-query-all-gaps/lean/ExactQueryAllGaps/ExactQueryAllGaps/Statement.lean:65-69` — Definition 1's target is `def Statement : Prop := forall n k l, ... IsLeast ...`; a proposition definition, not a proved theorem.
- `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/Statement.lean:56-59` — The family k=2, l=n-2 target is also `def Statement : Prop := forall n, 6 <= n -> IsLeast ...`; Theorem 14 is conditional and no theorem proves this Statement unconditionally.
- `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/lakefile.toml:1-2` — defaultTargets = ["ExactGapFamilyTwo"]; the heavy-module prefix that completed is not a completed default target.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results && git checkout fa9259a13ae1a2f902e2bbe50e4909ff180f4154
gh run view 51438228280 --repo continuable-intelligence/continuable-intelligence-mathematical-results --json jobs --jq '.jobs[] | [.name,.conclusion,.startedAt,.completedAt] | @tsv'
gh run view 51438228280 --repo continuable-intelligence/continuable-intelligence-mathematical-results --log | grep -n 'Building 13 of 210\|BasePackG5\|Building ExactGapFamilyTwo.BaseH4\|operation was canceled'
sed -n '7p;49,53p' problems/exact-query-all-gaps/README.md
sed -n '56,59p' problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/Statement.lean

## Expected vs actual

| | |
|---|---|
| **Expected** | A successful workflow run at HEAD (or a content-addressed identical successor) completes the whole ExactGapFamilyTwo root, including BaseH4 and the default target, and records it as directly built. The README's kernel-checking claim is backed by a recorded CI receipt, and its 'every numbered statement' wording distinguishes conjectural `def Statement` propositions from proved theorems. |
| **Actual** | Group 1 is cancelled at 350 minutes after BasePackG5 and an unfinished BaseH4; the other 10 heavy modules and the default ExactGapFamilyTwo target never run. No run shows a completed BaseH4 or full-project build (12 direct built, 197 reused, 1 unbuilt). The README states unqualified kernel-checking and every-numbered-statement claims while Definition 1 and the family target are unproved `def Statement` propositions. |

## Proposed fix

Split the 12 large certificate modules (or at least BaseH4) into separate matrix jobs with uploaded build artifacts, or use a dedicated runner with an explicitly justified timeout. Cache project build artifacts keyed by input hash so BasePackG5 is not rebuilt on each attempt, and make `scope=all` recovery able to finish the heavy root. Until a receipt exists, mark ExactGapFamilyTwo as not CI-verified and amend README lines 7 and 49 to label Definition 1 and the family `def Statement` as conjectures/definitions rather than proved numbered statements.

## Acceptance criteria

- [ ] A workflow run at HEAD (or a successor with byte-identical inputs) concludes success with ExactGapFamilyTwo built in full, including BaseH4 and the default target, within the declared job limit.
- [ ] The run log contains the project's completed build output and the plan/coverage report no longer selects it as unverified (all 210 roots covered).
- [ ] The root README's kernel-checking statement maps to a recorded CI receipt, and Definition 1 plus the family `def Statement` are labeled as definitions/conjectures rather than proved theorems.

## Notes / uncertainty

Combines the ExactGapFamilyTwo build-timeout and README-claim findings: the timeout and the resulting unsupported verification claim share one root cause. CI split: 13 selected, 12 built directly, 197 reused, 1 never built. An earlier `df -PM` diagnostic failure is historical and fixed at 37cdde5; run 12 log line 1790 confirms the old error. Run 15 also queued 5.5 h behind run 14 because of the single concurrency group. Statement-wording findings overlap other issues but are kept here because they are tied to this project's missing build. No claim that the existing compiled modules are mathematically wrong.
