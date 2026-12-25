---
id: ISSUE-016
title: "27 November 2026 release/verification date predates the repository and its first workflow run"
severity: medium
priority: P2
category: release-history
labels: ["release-history", "provenance", "metadata"]
confidence: high
submit_ready: false
affected: ["README.md:11", "sources/site/about.html:43", "sources/site/assets/results.js releases array (2026-11-27) and :46 record date", "data/records.json: 45 records dated 2026-11-27", "sources/github/repo.json", "sources/github/workflow_runs.json", "commit dc2042a (initial commit 2026-12-02T22:01:36Z)", "commit 99d5fe0 (removed the initial verification sentence, 2026-12-04)", "workflow run 46982714685 (first run 2026-12-02T22:13:24Z)"]
source_finding_ids: ["SE-08", "XR-07", "GH-04"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-02", "FRESH-LEAN-CI-17"]
---

## Summary

The public log and 45 record dates say 27 November 2026, but all 45 records were first added in initial commit dc2042a dated 2 December 2026 and the repository was created 2026-12-02T22:11:43Z. The initial README (dc2042a) also claimed 'The 27 November 2026 verification built all 45 projects and audited their declarations', while the first recorded workflow run is workflow_dispatch run 46982714685 at 2026-12-02T22:13:24Z and the initial workflow had no declaration/axiom audit step; that sentence was removed in commit 99d5fe0 (2026-12-04) and is absent from the current README, leaving the 27 Nov row/record dates. No tag, release, commit or run from 27 November exists in the available evidence.

## Impact

Readers and citers cannot reproduce or verify the claimed first release/verification provenance; the first public date is five days earlier than the repository itself, and the claim that the workflow audited declarations has no corresponding workflow artifact.

## Evidence

- `README.md:11` — Publication log row: | 27 November 2026 | 45 | 45 |.
- `git show -s --format='%H author=%aI committer=%cI' dc2042a` — Initial commit author=2026-12-02T14:01:36-08:00 (2026-12-02T22:01:36Z), committer same.
- `data/records.json publication_history` — All 45 records dated 2026-11-27 have first_added_commit dc2042a and first_added_date 2026-12-02.
- `sources/github/repo.json` — created_at=2026-12-02T22:11:43Z; pushed_at=2026-12-23T21:06:57Z.
- `sources/github/workflow_runs.json` — First run 46982714685 (dc2042a, workflow_dispatch) created 2026-12-02T22:13:24Z; no run dated 2026-11-27.
- `git show dc2042a:README.md:131` — 'The 27 November 2026 verification built all 45 projects and audited their declarations. It found only propext, Classical.choice and Quot.sound across the collection.'
- `sota-live/.github/workflows/lean.yml at dc2042a` — Initial workflow builds projects via lake build/lean-action; no declaration or axiom audit step exists.

## Reproduction

cd /Volumes/GitVault/Local/tmp/sota-live && git show -s --format='%aI' dc2042a; git show dc2042a:README.md | nl -ba | sed -n '129,133p'; jq '{created_at}' /Volumes/GitVault/Username/docxology/Private/audit-sota/sources/github/repo.json; jq -r '.workflow_runs[] | select(.id==46982714685) | [.event,.created_at,.conclusion] | @tsv' /Volumes/GitVault/Username/docxology/Private/audit-sota/sources/github/workflow_runs.json; python3 -c "import json,collections; r=json.load(open('/Volumes/GitVault/Username/docxology/Private/audit-sota/data/records.json')); print(collections.Counter((x['date'], x['publication_history']['first_added_date']) for x in r))"

## Expected vs actual

| | |
|---|---|
| **Expected** | Publication and verification dates map to a recorded commit, tag, release or workflow run/artifact, or the README/site explain that 27 November is an external pre-publication internal date and provide its provenance. |
| **Actual** | The 27 November date has no supporting git object, tag, release or workflow run; the first recorded verification is 2 December 2026, and the initial workflow contains no declaration audit step. |

## Proposed fix

Either correct the first release/record dates (and site/README rows) to 2 December 2026, or add a footnote defining 27 November 2026 as an external pre-release verification date with environment, commands and artifacts, and align README/site/results.js. The initial README's declaration-audit sentence was removed in 99d5fe0; if historical copies are treated as public claims, add an errata/changelog qualification and ensure no current document repeats it.

## Acceptance criteria

- [ ] README, site and record dates are consistent with documented provenance.
- [ ] The 27 November 2026 publication/verification date either maps to a reproducible artifact/run or is explicitly labeled as an external pre-repository event with details.
- [ ] No current public verification claim lacks a reproducible receipt; any historical claim is qualified in an errata/history note.

## Notes / uncertainty

Combines related audit findings. A pre-repository local verification on 27 November is plausible; the issue is missing provenance, not an allegation of falsity. submit_ready=false because the correct historical accounting requires maintainer clarification. The 45 records affected are listed in data/records.json (date 2026-11-27, first_added_commit dc2042a). Current README no longer contains the declaration-audit sentence (removed in 99d5fe0).
