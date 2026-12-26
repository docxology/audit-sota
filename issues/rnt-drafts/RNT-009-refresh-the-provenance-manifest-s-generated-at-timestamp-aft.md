---
id: RNT-009
title: "Refresh the provenance manifest's generated_at timestamp after later hash rebinding"
severity: minor
priority: P3
category: metadata
labels: ["metadata", "provenance", "documentation"]
confidence: high
submit_ready: true
affected: ["artifacts/provenance-manifest-v2.json:469,309,321,369,393,435", "artifacts/star-response-benchmark-v1.json (provenance.generated_at_utc)", "commit 68d59a6 (2026-09-03)", "commit db2a296 (2026-09-07)"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-03"]
---

## Summary

The provenance manifest says generated_at 2026-09-02T19:24:00Z, but its evidence hashes were later rebound in commits 68d59a6 (2026-09-03) and db2a296 (2026-09-07) to files changed in those commits (workflow, README, check_docs.py, test_docs_claims.py). The same manifest's star-response-executable evidence artifact also records generated_at_utc 2026-09-02T21:06:02Z, 1h42m after the manifest timestamp, and the current README/check_docs/test hashes match files changed on 7 September.

## Impact

Readers using generated_at to date the evidence ledger are misled by up to five days; all 49 evidence hashes themselves still verify, so this is metadata trustworthiness rather than hash failure.

## Evidence

- `artifacts/provenance-manifest-v2.json:469` — "generated_at": "2026-09-02T19:24:00Z".
- `artifacts/star-response-benchmark-v1.json provenance` — "generated_at_utc": "2026-09-02T21:06:02.731994+00:00".
- `artifacts/provenance-manifest-v2.json:309,321,369,393,435` — Current hashes f1fe3933... for .github/workflows/lean.yml; 91f231d9... for README.md; 0f8bfbc0... for scripts/check_docs.py; 274f9609... for tests/reference/test_docs_claims.py.
- `commit db2a296 (2026-09-07T13:27:15-07:00)` — Updates README, scripts/check_docs.py and tests/reference/test_docs_claims.py sha256 entries without changing generated_at.
- `commit 68d59a6 (2026-09-03T10:17:32-07:00)` — Updates .github/workflows/lean.yml sha256 entry without changing generated_at.
- `sha256sum and check_provenance.py in clone` — All 49 manifest evidence hashes currently match; `python3 scripts/check_provenance.py` passes.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
grep -n generated_at artifacts/provenance-manifest-v2.json
jq -r .provenance.generated_at_utc artifacts/star-response-benchmark-v1.json
git show -s --format='%h %cI %s' db2a296 68d59a6
git show db2a296 -- artifacts/provenance-manifest-v2.json | head -60
sha256sum README.md scripts/check_docs.py tests/reference/test_docs_claims.py .github/workflows/lean.yml
python3 scripts/check_provenance.py

## Expected vs actual

| | |
|---|---|
| **Expected** | Manifest generated_at (or a separate hashes_rebound_at/last_verified_at field) reflects the latest evidence hash binding, or the manifest documents that only hashes were rebound after generation. |
| **Actual** | generated_at remains 2026-09-02T19:24:00Z while bound evidence files and the star artifact were produced/updated on 2026-09-02T21:06Z, 2026-09-03 and 2026-09-07. |

## Proposed fix

Update generated_at when rebinding hashes, or add hashes_rebound_at and a short rebinding note; add a check_provenance.py warning when an evidence file's last-modifying commit or artifact timestamp is newer than generated_at.

## Acceptance criteria

- [ ] Manifest timestamp/rebind metadata is consistent with commits that last changed its evidence hashes.
- [ ] check_provenance.py checks or documents the timestamp semantics.
- [ ] All 49 current evidence hashes still validate.
