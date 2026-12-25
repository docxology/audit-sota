---
id: ISSUE-030
title: "Verification reuse trusts whole base trees and omits the workflow/checker version from the reuse key"
severity: medium
priority: P2
category: workflow
labels: ["ci", "verification", "workflow"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:81-111,149-160", "GitHub Actions run 50964215943 (e18ec6c plan-only success)", "GitHub Actions run 51438228280 (fa9259a plan reusing 197)"]
source_finding_ids: ["GH-07", "LV-04", "GH-15"]
source_candidate_ids: ["FRESH-LEAN-CI-04"]
---

## Summary

The plan treats every project present in the last successful ancestor as verified without checking which run built it, and the reuse key hashes only files under problems/ (not the workflow or checking protocol). The pinned plan used e18ec6c as its base, whose successful run was a zero-build old-workflow run, and reused 197 projects. If the workflow later adds an axiom gate, independent checker or stricter linter, all reused projects would skip the new gate because their problem inputs are unchanged.

## Impact

The reuse mechanism can silently carry verification across changes to the checking protocol, and a plan-only deletion run can become the blanket base for the next catalogue. Future verification strengthening would not apply to the 197 reused projects unless maintainers remember to force scope=all.

## Evidence

- `.github/workflows/lean.yml:81-111` — inventory(ref) reads only `git ls-tree -rz ref -- problems` and hashes project files under problems/ (excluding README.md); the workflow/checker protocol is not part of the key.
- `.github/workflows/lean.yml:149-160` — verified = {inputs: project for project, inputs in inventory(base)} marks every project in the base tree verified wholesale; additional history recovery is layered on top.
- `sources/github/jobs/50964215943.json` — Run at e18ec6c (50964215943) succeeded with its only build job skipped (plan-only, zero projects built).
- `sources/github/logs/run-50964215943.log:126,197` — last verified commit on main: e7d8a147...; scope: 13 project(s) changed since e7d8a147...; count=0.
- `sources/github/logs/run-51438228280.log:144,309` — last verified ancestor on main: e18ec6c6a...; Building 13 of 210 Lake projects; reusing 197 verified projects.

## Reproduction

cd /Volumes/GitVault/Local/tmp/sota-live && sed -n '81,111p;149,160p' .github/workflows/lean.yml && cd /Volumes/GitVault/Username/docxology/Private/audit-sota && jq -r '.jobs[] | [.name,.conclusion] | @tsv' sources/github/jobs/50964215943.json && sed -n '144p;309p' sources/github/logs/run-51438228280.log

## Expected vs actual

| | |
|---|---|
| **Expected** | Reuse records the run/job that actually built each project's exact inputs and invalidates reuse when the checking protocol changes; a zero-build deletion run is not accepted as a blanket verification base. |
| **Actual** | Base tree contents are trusted wholesale; the workflow/checker version is absent from the key, so future strengthening of checks cannot invalidate already-reused projects, and e18ec6c's plan-only success became the base for the pinned run. |

## Proposed fix

Add a verification-protocol version (or a hash of the workflow file and checking script/toolchain) to the project key and base acceptance, require a non-vacuous base run or per-project provenance, and require scope=all after any change to the checking protocol.

## Acceptance criteria

- [ ] Each reused project cites a run/job that built its exact inputs.
- [ ] Changing the workflow or checker version causes affected projects to be selected unless explicitly force-scoped.
- [ ] A zero-build success is not accepted as the sole verification base.

## Notes / uncertainty

Current evidence does not demonstrate a false reuse of project proofs — this is a safeguard gap exposed by the zero-build e18ec6c base. Overlaps ISSUE-008: adding an axiom/independent-checker gate would leave the 197 reused projects untouched under the current key.
