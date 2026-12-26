---
id: ISSUE-082
title: "Add explicit supersession and companion cross-links for replaced harmonic records and copied statements"
severity: minor
priority: P3
category: docs
labels: ["documentation", "metadata", "citation"]
confidence: high
submit_ready: true
affected: ["problems/harmonic-interval-second-floor/README.md:13", "problems/harmonic-interval-unit-fraction/README.md:1-17", "README.md:387-392", "https://sotaresearch.org/assets/results.js:1211-1228", "problems/harmonic-valence-quadratic-pencils/README.md:11", "problems/harmonic-valence-quadratic-pencils/lean/LundbergFamilyCap/WilmshurstColumnTwo/{Main,Statement}.lean", "problems/harmonic-valence-quadratic-pencils/lean/LundbergFamilyCap/HarmonicValenceTwo/Statement.lean", "problems/harmonic-valence-quadratic-pencils/lean/ColumnTwoPencil/HarmonicValenceTwo/Statement.lean", "problems/wilmshurst-column-two-excess/lean/WilmshurstColumnTwo/{Main,Statement}.lean", "problems/harmonic-valence-column-two/lean/HarmonicValenceTwo/Statement.lean"]
source_finding_ids: ["XR-06"]
source_candidate_ids: ["W2-MATH-04"]
---

## Summary

Explicit replacement/companion relationships are not surfaced consistently. harmonic-interval-second-floor says its Theorem 2 replaces the earlier O(sqrt(log X/loglog X)) bound, but harmonic-interval-unit-fraction's README and both catalogue summaries present the old bound with no supersession link. harmonic-valence-quadratic-pencils copies Statement/Main files byte-identically from the two earlier harmonic-valence records and credits only 'SOTA PROJECT' with no record links, and none of the three carries a companion marker.

## Impact

Readers and citers can treat a superseded bound as current and cannot tell that the quadratic-pencils formalization reuses two prior records' statements.

## Evidence

- `problems/harmonic-interval-second-floor/README.md:13` — An earlier note ... proved ... the bound O(sqrt(log X/loglog X)); Theorem 2 replaces that bound.
- `problems/harmonic-interval-unit-fraction/README.md:1-17` — States Theorem 2 with C sqrt(log X/loglog X) and contains no replace/supersede/second-floor notice.
- `README.md:387-392 and results.js:1211-1228` — Both summaries list harmonic-interval-second-floor and harmonic-interval-unit-fraction separately, the latter with the old O(sqrt) bound, and neither gives a supersession/companion link.
- `problems/harmonic-valence-quadratic-pencils/README.md:11` — The constructions giving 3n and ... are due to SOTA PROJECT. The upper bound in Part I proves their optimality within this family. No record links or IDs.
- `sha256 comparison on clone` — quadratic-pencils LundbergFamilyCap/WilmshurstColumnTwo/{Statement,Main}.lean are byte-identical to wilmshurst-column-two-excess WilmshurstColumnTwo/{Statement,Main}.lean; both quadratic-pencils HarmonicValenceTwo/Statement.lean copies are byte-identical to harmonic-valence-column-two HarmonicValenceTwo/Statement.lean.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
sed -n '13p' problems/harmonic-interval-second-floor/README.md
sed -n '1,17p' problems/harmonic-interval-unit-fraction/README.md
sed -n '11p' problems/harmonic-valence-quadratic-pencils/README.md
python3 - <<'PY'
import hashlib, pathlib
root=pathlib.Path('problems')
for a,b in [('harmonic-valence-column-two','harmonic-valence-quadratic-pencils'),('wilmshurst-column-two-excess','harmonic-valence-quadratic-pencils')]:
    ha={hashlib.sha256(p.read_bytes()).hexdigest():str(p.relative_to(root/a/'lean')) for p in (root/a/'lean').rglob('*.lean')}
    for p in (root/b/'lean').rglob('*.lean'):
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        if h in ha: print('match', p.relative_to(root/b/'lean'), '==', a+'/'+ha[h])
PY
curl -s https://sotaresearch.org/assets/results.js | sed -n '1211,1228p'

## Expected vs actual

| | |
|---|---|
| **Expected** | Harmonic-interval-unit-fraction and its catalogue summary link to harmonic-interval-second-floor and note the old bound is superseded; quadratic-pencils credits and links both source records; catalogue displays companion/supersession relations. |
| **Actual** | No supersession notice in the old record/summaries; copied Statement/Main reuse is unlinked and credited only to SOTA PROJECT. |

## Proposed fix

Add relative cross-links and short supersession/companion notes in the affected READMEs and root/site summaries; optionally add companion/supersedes metadata once the catalogue generator is published.

## Acceptance criteria

- [ ] harmonic-interval-unit-fraction README and summary link to harmonic-interval-second-floor and disclose the replacement.
- [ ] harmonic-valence-quadratic-pencils credits and links harmonic-valence-column-two and wilmshurst-column-two-excess.
- [ ] Root/site summaries surface the companion/supersession relation.
