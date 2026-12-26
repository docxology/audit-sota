---
id: ISSUE-071
title: "Disclose embedded and shared Lean projects and repeated headline declarations in the catalogue"
severity: medium
priority: P2
category: duplication
labels: ["documentation", "provenance", "duplication", "lean"]
confidence: high
submit_ready: true
affected: ["README.md:16", "problems/exact-query-all-gaps (107 .lean; embeds all 25 files of exact-query-unbalance-eight)", "problems/harmonic-interval-value-two-count (18 .lean; embeds all 9 of harmonic-interval-value-two)", "problems/qubit-mub-blocks (28 .lean) / qubit-mub-incompatibility (25 .lean): 21 shared files", "problems/g1-stability-and-zames-falb (84 .lean) / g1-absolute-stability-interval (30 .lean): 18 shared content hashes (18 vs 29 files)", "problems/two-column-equality (15 .lean) / seidel-volume-sampling (12 .lean): 7 shared files", "problems/g1-absolute-stability-interval/lean/G1AbsStability/StrictLMI.lean:207 and problems/g1-stability-and-zames-falb/lean/G1Window/G1AbsStability/StrictLMI.lean:207 (G1AbsStability.robustlyStable_of_cert9)", "problems/hamiltonian-cayley-p-times-two/lean/CayleyPGroupTimesTwo/Witte.lean:465 and problems/witte-pgroup-hamiltonian/lean/CayleyPGroupTimesTwo/Witte.lean:466 (CayleyPGroupTimesTwo.layer_hamiltonian)", "problems/exact-query-all-gaps/lean/ExactUnbalanceEight/ExactUnbalanceEight/Main.lean:79 and problems/exact-query-unbalance-eight/lean/ExactUnbalanceEight/Main.lean:79 (ExactUnbalanceEight.main)"]
source_finding_ids: ["XR-04", "XR-05"]
source_candidate_ids: ["W2-MATH-05"]
---

## Summary

The catalogue's 202 entries include projects that embed or copy another record's Lean project and three headline declarations repeated under two record ids each, while root/record summaries generally do not tell readers which entries share a proof base. A fresh-clone hash scan finds 177 cross-record identical-.lean hash groups covering 428 files across 43 records; exact-query-all-gaps contains all 25 files of exact-query-unbalance-eight, harmonic-interval-value-two-count contains all 9 files of harmonic-interval-value-two, and the other four named pairs share 21, 18, 7 files; three documented headline declarations are duplicated.

## Impact

Readers and citers may assume 202 independent proofs and count repeated declarations or shared support libraries as separate results; maintainers lack a visible reuse map for provenance and review.

## Evidence

- `README.md:16` — Each entry includes a guide, a research note and one or more standalone Lean projects.
- `fresh-clone sha256 scan on d4a06d4` — 202 problem dirs; 177 cross-record identical-.lean groups covering 428 files; 43 records share at least one file. Named pairs: exact-query-all-gaps (107) / exact-query-unbalance-eight (25): all 25 shared; harmonic-interval-value-two-count (18) / harmonic-interval-value-two (9): all 9; qubit-mub-blocks (28) / qubit-mub-incompatibility (25): 21; g1-stability-and-zames-falb (84) / g1-absolute-stability-interval (30): 18 shared hashes (18 files in smaller, 29 in larger due to internal duplication); two-column-equality (15) / seidel-volume-sampling (12): 7.
- `declaration scan on d4a06d4` — robustlyStable_of_cert9 at StrictLMI.lean:207 in both g1 records; layer_hamiltonian at Witte.lean:465/466 in hamiltonian-cayley-p-times-two and witte-pgroup-hamiltonian; main at Main.lean:79 in exact-query-all-gaps and exact-query-unbalance-eight.
- `problems/exact-query-all-gaps/README.md:17,25` — Credits the earlier note and reproduces Theorem 3, but the embedding is not disclosed in the root/site summary layer.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
python3 - <<'PY'
import hashlib, pathlib, collections
root=pathlib.Path('problems')
by=collections.defaultdict(set); files=collections.defaultdict(int)
for p in root.rglob('*.lean'):
    rid=p.relative_to(root).parts[0]; h=hashlib.sha256(p.read_bytes()).hexdigest(); by[h].add(rid); files[h]+=1
cross=[h for h,v in by.items() if len(v)>1]
print('groups',len(cross),'files',sum(files[h] for h in cross),'records',len(set().union(*[by[h] for h in cross])))
for a,b in [('exact-query-all-gaps','exact-query-unbalance-eight'),('harmonic-interval-value-two-count','harmonic-interval-value-two'),('qubit-mub-blocks','qubit-mub-incompatibility'),('g1-stability-and-zames-falb','g1-absolute-stability-interval'),('two-column-equality','seidel-volume-sampling')]:
    ha={hashlib.sha256(p.read_bytes()).hexdigest() for p in (root/a/'lean').rglob('*.lean')}
    hb={hashlib.sha256(p.read_bytes()).hexdigest() for p in (root/b/'lean').rglob('*.lean')}
    print(a,b,'shared hashes',len(ha&hb))
PY
rg -n 'theorem robustlyStable_of_cert9|theorem layer_hamiltonian |theorem main ' problems --glob '*.lean'

## Expected vs actual

| | |
|---|---|
| **Expected** | Root/record summaries or a published reuse map disclose embedded/shared Lean projects and repeated headline declarations, so readers see which entries share a proof base; copied support libraries are ideally deduplicated or linked to one canonical package. |
| **Actual** | Catalogue presents 202 entries with only occasional README-level credit; root/summary surfaces do not disclose shared/embedded projects or the three repeated headline declarations. |

## Proposed fix

Add a short reuse/companion note to root and record summaries (or a reuse map in catalogue metadata) for each embedded/shared project, disclose the three repeated declarations, and add a reproducible check reporting the shared-file graph; optionally deduplicate copied support libraries.

## Acceptance criteria

- [ ] Every record that embeds all files of another record or shares a documented headline declaration has a visible cross-reference in summary/README.
- [ ] A reproducible check reports the shared-file graph and the three repeated declarations.
- [ ] Repeated declarations are confirmed intentional and explicitly disclosed.
