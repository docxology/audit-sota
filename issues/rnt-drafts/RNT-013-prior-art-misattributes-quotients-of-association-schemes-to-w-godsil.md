---
id: RNT-013
title: "PRIOR_ART misattributes 'Quotients of association schemes' to W. Godsil; the author is C. D. Godsil"
severity: minor
priority: P3
category: citations
labels: ["citations", "documentation"]
confidence: high
submit_ready: true
affected: ["docs/PRIOR_ART.md:80-81", "scripts/check_docs.py:62-65,32-34,591-597", "artifacts/provenance-manifest-v2.json:324-325,419-420,464-465", "artifacts/release-stats-v1.json", "commit db2a296f6ef853bbe250fe3136a0d1a35d7607ba"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`docs/PRIOR_ART.md:80` correctly attributes `Generalized Hamming schemes` to `C. Godsil`, but line 81 attributes `Quotients of association schemes` (DOI `10.1016/0097-3165(95)90050-0`) to `W. Godsil and W. Martin`. The Crossref author metadata for that DOI gives **C. D. Godsil** and **W. J. Martin**; the surname initial is `C.`, not `W.`. The same erroneous author string is pinned verbatim in `scripts/check_docs.py:62` in `EXPECTED_PRIOR_ART_SOURCES`, so the documentation checker treats the misattribution as expected content.

## Impact

The prior-art ledger misidentifies the first author of a cited paper, and the automated documentation check enforces the incorrect string. This is a bibliographic citation defect, not a mathematical or theorem-verification error: the cited work, DOI, year, and stated overlap/difference remain unchanged. Because `docs/PRIOR_ART.md` and `scripts/check_docs.py` are hash-bound in the provenance manifest and release statistics, a future correct edit must update the checker and hashes in lockstep or the release gates will report digest drift.

## Evidence

- `docs/PRIOR_ART.md:80` — `| C. Godsil, [*Generalized Hamming schemes*](https://arxiv.org/abs/1011.1044), 2010 | ... |`, which uses the correct initial.
- `docs/PRIOR_ART.md:81` — `| W. Godsil and W. Martin, [*Quotients of association schemes*](https://doi.org/10.1016/0097-3165%2895%2990050-0), 1995 | Equitable partitions and quotients for matrix algebras | ... |`. Crossref metadata for DOI `10.1016/0097-3165(95)90050-0` lists authors `C. D. Godsil` and `W. J. Martin`.
- `scripts/check_docs.py:62-65` — `EXPECTED_PRIOR_ART_SOURCES` contains the tuple `("W. Godsil and W. Martin", "Quotients of association schemes", "https://doi.org/10.1016/0097-3165%2895%2990050-0", "1995")`, pinning the wrong author string as expected.
- `scripts/check_docs.py:32-34,591-597` — `EXPECTED_PRIOR_ART_SHA256` pins the file digest, and `validate_prior_art` compares `hashlib.sha256(PRIOR_ART.read_bytes()).hexdigest()` against it and checks the source tuple list.
- `artifacts/provenance-manifest-v2.json:324-325,419-420,464-465` — `docs/PRIOR_ART.md` appears as hash-bound evidence in two evidence entries and as `scope.source` with `source_sha256`; `scripts/check_provenance.py:1199` requires `sha256(PRIOR_ART) == digest`.
- `artifacts/release-stats-v1.json:54,62` — records SHA-256 digests for `docs/PRIOR_ART.md` and `scripts/check_docs.py`; both must be regenerated after the fix.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git checkout db2a296f6ef853bbe250fe3136a0d1a35d7607ba
nl -ba docs/PRIOR_ART.md | sed -n '80,81p'
nl -ba scripts/check_docs.py | sed -n '32,34p;60,66p;591,597p'
nl -ba artifacts/provenance-manifest-v2.json | sed -n '323,326p;418,421p;463,466p'
curl -s https://api.crossref.org/works/10.1016/0097-3165%2895%2990050-0 | jq '.message.author[] | {given, family, sequence}'

## Expected vs actual

| | |
|---|---|
| **Expected** | The prior-art ledger cites `Quotients of association schemes` as `C. Godsil and W. Martin` (Crossref: C. D. Godsil and W. J. Martin), matching the correct `C. Godsil` attribution on line 80. |
| **Actual** | Line 81 says `W. Godsil and W. Martin`, and `EXPECTED_PRIOR_ART_SOURCES` at `scripts/check_docs.py:62` repeats the incorrect initial. |

## Proposed fix

1. Change `docs/PRIOR_ART.md:81` from `W. Godsil and W. Martin` to `C. Godsil and W. Martin`.
2. Update the matching tuple in `scripts/check_docs.py:62` from `"W. Godsil and W. Martin"` to `"C. Godsil and W. Martin"`.
3. Update `EXPECTED_PRIOR_ART_SHA256` at `scripts/check_docs.py:32-34` to the new digest of `docs/PRIOR_ART.md`.
4. Refresh the `docs/PRIOR_ART.md` SHA-256 values in `artifacts/provenance-manifest-v2.json` at lines 324-325, 419-420, and 464-465, keeping `scripts/check_provenance.py:1199` consistent.
5. Regenerate `artifacts/release-stats-v1.json` via `scripts/generate_stats.py --write` so the tracked digests for `docs/PRIOR_ART.md` and `scripts/check_docs.py` match.

No Lean/Python/C++ behavior change is required; this is a citation and hash-refresh change.

## Acceptance criteria

- [ ] `docs/PRIOR_ART.md:81` credits `C. Godsil and W. Martin`.
- [ ] `EXPECTED_PRIOR_ART_SOURCES` in `scripts/check_docs.py` uses `C. Godsil and W. Martin`.
- [ ] `EXPECTED_PRIOR_ART_SHA256`, the manifest `docs/PRIOR_ART.md` digests, and `artifacts/release-stats-v1.json` are refreshed consistently.
- [ ] `scripts/check_docs.py --skip-external` and the provenance prior-art-scope check pass.

## Notes / uncertainty

Confirmed by reading the pinned commit and Crossref author metadata. The misattribution is confined to the author initial; the title, DOI, year, overlap summary, and decisive-difference text are not disputed. This issue is distinct from RNT-009 (manifest timestamp) and RNT-012 (README statistics gate wording).
