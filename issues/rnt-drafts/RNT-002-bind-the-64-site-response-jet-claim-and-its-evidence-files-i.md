---
id: RNT-002
title: "Bind the 64-site response-jet claim and its evidence files in the provenance manifest"
severity: medium
priority: P2
category: verification
labels: ["verification", "provenance", "documentation"]
confidence: high
submit_ready: true
affected: ["artifacts/provenance-manifest-v2.json (claims/evidence; no response-jet paths)", "README.md:357,491", "docs/PROVENANCE.md:124-129", "scripts/check_provenance.py:349 (EXPECTED_EVIDENCE_PATHS)", "artifacts/response-jet-observation-v1.json", "benchmarks/response_jet_reference.py", "benchmarks/schema/response-jet-benchmark-v1.schema.json", "tests/reference/test_response_jet.py"]
source_finding_ids: []
source_candidate_ids: ["W2-EXTRA-RNT-01"]
---

## Summary

README's claim ledger assigns the 'Fixed 64-site response calculation with tangent, finite-difference, iterative, and canary checks' claim the evidence class Executable validation with evidence 'response artifact, schema, reference tests' (README.md:357,491), and docs/PROVENANCE.md:124-129 calls provenance-manifest-v2.json the ledger of falsifiable claims and artifact anchors. None of the manifest's eight claims lists artifacts/response-jet-observation-v1.json, benchmarks/response_jet_reference.py, benchmarks/schema/response-jet-benchmark-v1.schema.json or tests/reference/test_response_jet.py in its evidence; scripts/check_provenance.py:349 enforces exact per-claim evidence path sets, so the manifest has no claim or evidence-hash anchor for the 64-site result (the four files appear only in release-stats-v1.json's hash map).

## Impact

A verifier relying on the provenance manifest cannot map a promoted Executable-validation claim in README to its artifact, runner, schema or reference test, and cannot see its per-claim evidence set; the manifest's claim ledger is incomplete relative to README's claim ledger.

## Evidence

- `README.md:357,491` — Claim ledger row: Fixed 64-site response calculation with tangent, finite-difference, iterative, and canary checks | response artifact, schema, reference tests | **Executable validation**. Scope row repeats 'the independent 64-site response case'.
- `docs/PROVENANCE.md:124-129` — provenance-manifest-v2.json is an identity-free ledger of ... falsifiable claims, theorem and artifact anchors, source hashes, and open external-review gates ... check_provenance.py validates the ledger.
- `artifacts/provenance-manifest-v2.json claims` — 8 claim ids: canonical-rnt-facade, permutation-occupation-algebra, equivariant-star-compliance, star-radial-center-compliance, star-response-executable, release-evidence-contract, operator-specific-novelty, runtime-10000x. Evidence paths for none of these include response-jet files.
- `scripts/check_provenance.py:349` — EXPECTED_EVIDENCE_PATHS is a claim_id -> exact path set map; line 1136 requires evidence_paths == EXPECTED_EVIDENCE_PATHS[claim_id].
- `artifacts/release-stats-v1.json` — release_artifact_sha256 includes artifacts/response-jet-observation-v1.json, benchmarks/response_jet_reference.py, benchmarks/schema/response-jet-benchmark-v1.schema.json and tests/reference/test_response_jet.py (so files are hash-bound elsewhere, not in the manifest).

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
python3 - <<'PY'
import json
m=json.load(open('artifacts/provenance-manifest-v2.json'))
paths={e['path'] for c in m['claims'] for e in c['evidence']}
want=['artifacts/response-jet-observation-v1.json','benchmarks/response_jet_reference.py','benchmarks/schema/response-jet-benchmark-v1.schema.json','tests/reference/test_response_jet.py']
print('claim_ids:', [c['id'] for c in m['claims']])
for p in want: print(p, p in paths)
PY
grep -n 'Fixed 64-site' README.md
grep -n 'response-jet\|response_jet' artifacts/provenance-manifest-v2.json || echo 'no response-jet evidence paths in manifest'

## Expected vs actual

| | |
|---|---|
| **Expected** | The manifest contains a claim (or extends release-evidence-contract) whose evidence list includes the 64-site response artifact, runner, schema and reference test, with matching EXPECTED_EVIDENCE_PATHS and hashes; README ledger row maps to it. |
| **Actual** | All eight manifest claims omit the response-jet files; `grep response-jet provenance-manifest-v2.json` finds no match, while README lists the 64-site result as an Executable-validation claim. |

## Proposed fix

Add a `response-jet-executable` claim (or extend `release-evidence-contract`) with evidence paths artifacts/response-jet-observation-v1.json, benchmarks/response_jet_reference.py, benchmarks/schema/response-jet-benchmark-v1.schema.json, tests/reference/test_response_jet.py and a validation_command such as `.venv/bin/python -m unittest tests.reference.test_response_jet` (or the check_docs gate); update EXPECTED_EVIDENCE_PATHS and expected claim/evidence hashes in scripts/check_provenance.py, regenerate manifest/release-stats and re-run the gate.

## Acceptance criteria

- [ ] provenance-manifest-v2.json lists a claim covering the 64-site response calculation with all four evidence paths and hashes.
- [ ] scripts/check_provenance.py passes with the updated expected claim/evidence sets.
- [ ] README's 64-site claim ledger row maps to a manifest claim id.
