---
id: RNT-012
title: "README says the release gate regenerates statistics, but the gate only verifies the tracked statistics artifact"
severity: minor
priority: P3
category: docs
labels: ["documentation", "reproducibility"]
confidence: high
submit_ready: true
affected: ["README.md:385-389", "scripts/reproduce.py:67-72", "scripts/check_docs.py:891-910,2467-2472", "scripts/generate_stats.py:157-192", "artifacts/provenance-manifest-v2.json:320-321,434-435", "artifacts/release-stats-v1.json", "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"]
source_finding_ids: []
source_candidate_ids: ["FRESH-RNT-W2-03"]
---

## Summary

`README.md:385-389` says the complete release gate "regenerates statistics". `scripts/reproduce.py:67-72` defines the generated-statistics gate as `.venv/bin/python scripts/generate_stats.py --check`, and `scripts/check_docs.py:2467-2472` also invokes `scripts/generate_stats.py --check`. `scripts/generate_stats.py:157-192` implements `--write` to write the artifact; `--check` only compares the tracked `artifacts/release-stats-v1.json` byte-for-byte and exits non-zero if stale. The gate never rewrites the tracked statistics artifact.

## Impact

A reader relying on the README expects a clean-checkout gate run to regenerate the statistics artifact. In fact it verifies the tracked artifact and fails if it is stale, which is a different operation and requires updating hash-bound metadata for any docs edit.

## Evidence

- `README.md:385-389` — "The gate builds and tests the Lean library, compiles the README witnesses, checks the axiom surface, replays the exact and binary64 artifacts, exercises negative controls, regenerates statistics, verifies local documentation, and applies warning-clean static analysis ...".
- `scripts/reproduce.py:67-72` — `python_gate("generated statistics", ".venv/bin/python scripts/generate_stats.py --check", "scripts/generate_stats.py", "--check")`; no gate uses `--write`.
- `scripts/check_docs.py:891-910,2467-2472` — expected reproduction plan includes `generate_stats.py --check`; `run_stats_check` runs `[sys.executable, "scripts/generate_stats.py", "--check"]` with `check=True`.
- `scripts/generate_stats.py:157-192` — `--write` writes expected bytes to `artifacts/release-stats-v1.json`; `--check` compares and returns 1 with a stale-artifact message; default prints expected to stdout.
- `artifacts/provenance-manifest-v2.json:320-321,434-435` — README.md is hash-bound as evidence in the release-evidence-contract and runtime-10000x entries; `scripts/check_provenance.py:1055-1090` validates live evidence digests.
- `artifacts/release-stats-v1.json` — hashes README.md, the provenance manifest, the Technical Validation Note, `scripts/check_docs.py`, and other release files; any README/manifest edit requires regenerating this artifact.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba
nl -ba README.md | sed -n '385,389p'
nl -ba scripts/reproduce.py | sed -n '67,72p'
nl -ba scripts/check_docs.py | sed -n '891,910p;2467,2472p'
nl -ba scripts/generate_stats.py | sed -n '157,192p'

## Expected vs actual

| | |
|---|---|
| **Expected** | README describes the gate as verifying the generated statistics artifact, matching the `--check` command that is actually run. |
| **Actual** | README says the gate "regenerates statistics". |

## Proposed fix

Change `README.md:387` from "regenerates statistics" to "verifies the generated statistics" (or equivalent). Because `README.md` is hash-bound in `artifacts/provenance-manifest-v2.json` at lines 320-321 and 434-435, refresh those SHA-256 entries and regenerate `artifacts/release-stats-v1.json` via `scripts/generate_stats.py --write`. No Lean/Python/C++ behavior change is required.

## Acceptance criteria

- [ ] README describes the statistics gate as verification/checking, not regeneration.
- [ ] `artifacts/provenance-manifest-v2.json` README hashes are refreshed at both evidence entries.
- [ ] `artifacts/release-stats-v1.json` is regenerated and stale-check passes.
- [ ] `scripts/check_docs.py --skip-external` and provenance checks remain consistent.

## Notes / uncertainty

Found in a wave-2 read-only RNT-LIGHT audit; validated independently against `reproduce.py`, `check_docs.py`, and `generate_stats.py`. Distinct from RNT-008 (badge owner) and RNT-009 (manifest generated_at).
