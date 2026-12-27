# Wave-20 verification-trust and deep-math audit (2026-12-27)

Target: `continuable-intelligence/continuable-intelligence-mathematical-results` at
`38b971e11fa04f4d496cd4f1a75a38e418550178` (workflow commit `38b971e`;
parent `a6b1f8c`).

## Scope

Two read-only slices:

1. Latest workflow/commit and documentation audit: `.github/workflows/lean.yml`
   (plan/build/verify), live branch ruleset `30655988`, `CORRECTIONS.md`, `README.md`,
   202 guide-text files, and prior issues.
2. Deep statement/proof audit of ten previously low-audit records:
   `arborescence-exchange-distances`, `low-rank-kalman-bucy`,
   `metzler-reachable-reduction`, `oja-subspace-tracking`,
   `passive-projection-products`, `prescribed-unobservable-kernel`,
   `projected-competitive-spectral-radius`, `psd-tar-hamilton-cycle`,
   `reachable-predecessors`, and `scalar-target-sdp`.

## Findings

### W20-SCI-001 (major/P1, submitted live #256 / ISSUE-197)

The new required status-check context `Lean verification` is generated from the
PR-editable workflow file. `.github/workflows/lean.yml` triggers on `pull_request`
with no workflow/path restriction; lines 231-233 emit `matrix` and `count`, line
235-238 skips `build` when `count=0`, and lines 358-381 make `verify` accept
`count=0` with `BUILD=skipped` as success. The active ruleset `30655988`
requires the context `Lean verification` (integration 15368) but has
`required_approving_review_count: 0`, `require_code_owner_review: false`, and no
CODEOWNERS file exists under `.github/`.

PR #255 run `52176706496` at head `3338a82ef32d09d1e654533492c5744d5f622880`
produced the `Lean verification` check-run with conclusion `success`; the parent
workflow at `a6b1f8c` has no `verify` job. Thus the required check name can be
supplied by a PR-modified workflow, and a PR can make the required gate pass
while changed Lean proofs are skipped.

### W20-SCI-002 (minor/P3, submitted live #257 / ISSUE-198)

`README.md:476` says “On each push, the Lean checked workflow builds new and
changed Lean projects…” but commit `38b971e` changed `on.push` to
`branches: [main]`; non-main pushes do not trigger the workflow, and the
sentence omits the `pull_request` trigger.

## Clean results

- The new verify job's result/count logic itself is sound across plan/build
  outcomes; the finding is check provenance, not the truth table.
- Live ruleset `30655988` is active for `refs/heads/main`, requires context
  `Lean verification` with strict policy, has no bypass actors, and supersedes
  the older “no required check” state in existing issue records.
- `CORRECTIONS.md` links, commit/PR/run references, guide counts, and the
  documented contributor changes all checked out.
- 202/202 new guide-text files contain the Lean verification sentence; the
  first-45 footnote count and sampled PDF link annotation checked clean.
- All ten deep-math records matched their Lean declarations and independently
  recomputed headline constants/witnesses; **zero net-new candidates**.
- No additional critical or major mathematical theorem error was found.

## PR

- Opened **#258** (`fix/wave20-check-trust-readme`): adds
  `.github/CODEOWNERS` for `.github/workflows/` and fixes the README trigger
  wording. The ruleset still needs the maintainer-side
  `require_code_owner_review`/approval setting; no theorem statement, proof, or
  workflow logic was changed.

## Verification

- Candidate archive: `red-team/candidates/wave20-sci/workflow-corrections.json`
  and `deep-math.json`.
- Live issues: `#256` and `#257`; PR #258.
- `validate_audit.py`: 108/108 PASS.
- `validate_dataset.py`: 45/45 PASS.
- Deep validator: 54/54 PASS.
