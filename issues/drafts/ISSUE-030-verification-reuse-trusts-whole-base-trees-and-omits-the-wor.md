---
id: ISSUE-030
title: "Verification reuse trusts whole base trees and omits the workflow/checker version from the reuse key"
severity: medium
priority: P2
category: workflow
labels: ["ci", "verification", "workflow"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:81-111,158-169", "GitHub Actions run 50964215943 (e18ec6c plan-only success)", "GitHub Actions run 51859224068 (d4a06d4 plan reusing 209)"]
source_finding_ids: ["GH-07", "LV-04", "GH-15"]
source_candidate_ids: ["FRESH-LEAN-CI-04"]
---

## Summary

The plan treats every project present in the last successful ancestor as verified without checking which run built it, and the reuse key hashes only files under problems/ (not the workflow or checking protocol). The successful push run at d4a06d49ec8641a3e308f8447216cdc5d2685bb2 (run 51859224068) used e18ec6c as its base, the commit whose run 50964215943 succeeded with its only build job skipped (plan-only, zero build jobs scheduled), and reused 209 of 210 projects. If the workflow later adds an axiom gate, independent checker or stricter linter, all reused projects would skip the new gate because their problem inputs are unchanged.

## Impact

The reuse mechanism can silently carry verification across changes to the checking protocol, and a plan-only deletion run can become the blanket base for later catalogues. Future verification strengthening would not apply to reused projects unless maintainers remember to force scope=all; at d4a06d4, 209 of 210 Lake projects were reused from base e18ec6c.

## Evidence

- `.github/workflows/lean.yml:81-111` — inventory(ref) reads only `git ls-tree -rz ref -- problems` and hashes files under each Lake root (excluding README.md); the workflow/checker protocol is not part of the key.
- `.github/workflows/lean.yml:158-169` — with `scope` other than `all`, `verified = {inputs: project for project, inputs in inventory(base)}` marks every project in the base tree verified wholesale; additional history recovery is layered on top.
- GitHub Actions run 50964215943 at e18ec6c — conclusion success, with its only build job skipped (`Build proof projects (group ${{ matrix.group }})`); the plan log prints `last verified commit on main: e7d8a147be97ee60665c52f957ca1d5fa5e325e1` and `scope: 13 project(s) changed since e7d8a147be97ee60665c52f957ca1d5fa5e325e1`, and no build group is scheduled.
- GitHub Actions run 51859224068 at d4a06d49ec8641a3e308f8447216cdc5d2685bb2 — successful push run; the plan log prints `last verified ancestor on main: e18ec6c6a430dd85026b8e6f919210b4a71fa3b7` and `Building 1 of 210 Lake projects; reusing 209 verified projects`.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba .github/workflows/lean.yml | sed -n '81,111p;158,169p'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/50964215943/jobs --jq '.jobs[] | [.name,.conclusion] | @tsv'
gh run view 50964215943 --repo continuable-intelligence/continuable-intelligence-mathematical-results --log | grep -E 'last verified commit on main|scope: [0-9]+ project'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51859224068/jobs --jq '.jobs[] | [.name,.conclusion] | @tsv'
gh run view 51859224068 --repo continuable-intelligence/continuable-intelligence-mathematical-results --log | grep -E 'last verified ancestor on main|Building [0-9]+ of [0-9]+ Lake projects; reusing'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Reuse records the run/job that actually built each project's exact inputs and invalidates reuse when the checking protocol changes; a zero-build deletion run is not accepted as a blanket verification base. |
| **Actual** | Base tree contents are trusted wholesale; the workflow/checker version is absent from the key, so future strengthening of checks cannot invalidate already-reused projects, and e18ec6c's plan-only success became the base for the run at d4a06d4, which reused 209 of 210 projects. |

## Proposed fix

Add a verification-protocol version (or a hash of the workflow file and checking script/toolchain) to the project key and base acceptance, require a non-vacuous base run or per-project provenance, and require scope=all after any change to the checking protocol.

## Acceptance criteria

- [ ] Each reused project cites a run/job that built its exact inputs.
- [ ] Changing the workflow or checker version causes affected projects to be selected unless explicitly force-scoped.
- [ ] A zero-build success is not accepted as the sole verification base.

## Notes / uncertainty

Current evidence does not demonstrate a false reuse of project proofs — this is a safeguard gap exposed by the plan-only e18ec6c base. It overlaps the separate CI request to add an axiom and independent-checker gate: under the current key, adding such a gate would leave the reused projects untouched.
