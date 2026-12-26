---
id: ISSUE-107
title: "chowla-cosine-doubling omits Jeremy Barreto from the arXiv:2610.17160 author list"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected: ["problems/chowla-cosine-doubling/README.md:37", "problems/chowla-cosine-doubling/lean/README.md:58-60", "https://arxiv.org/abs/2610.17160", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The chowla-cosine-doubling record cites arXiv:2610.17160 as "Bu, Khan, Yi, Jha, Chandupatla and Nagpal" at `problems/chowla-cosine-doubling/README.md:37` and at `problems/chowla-cosine-doubling/lean/README.md:58-60`. The live arXiv abstract page for 2610.17160 lists seven authors: Bryan Bu, Fayzan Khan, Hyunjun Yi, Jeremy Barreto, Atharv Jha, Ishaan Chandupatla and Madhav Nagpal. The third author list omits Jeremy Barreto between Hyunjun Yi and Atharv Jha. The paper's identity, the cited Proposition 9.7 and Remark 9.8, and the record's theorem claims are unaffected; only the author attribution is incomplete.

## Impact

Readers of the research note summary in `README.md:37` and the formalization literature list in `lean/README.md:58-60` receive an incomplete author attribution for arXiv:2610.17160, omitting one of the seven authors. Bibliographies and downstream citations copied from these lines will propagate the omission.

## Evidence

- `problems/chowla-cosine-doubling/README.md:37` — "Outside Lean, cited from the literature read: Theorems 1.1 and 1.3 of Shankar, Proposition 9.7 and Remark 9.8 of Bu, Khan, Yi, Jha, Chandupatla and Nagpal, Theorem 2 of Kolountzakis, ..." The author list has six names.
- `problems/chowla-cosine-doubling/lean/README.md:58-60` — "Theorems 1.1 and 1.3 of Shankar (arXiv:2611.11144), Proposition 9.7 and Remark 9.8 of Bu, Khan, Yi, Jha, Chandupatla and Nagpal (arXiv:2610.17160), Theorem 2 of Kolountzakis, ..." The author list has six names.
- `https://arxiv.org/abs/2610.17160` — title "A Half-Constant Upper Bound for Chowla's Cosine Problem"; authors "Bryan Bu, Fayzan Khan, Hyunjun Yi, Jeremy Barreto, Atharv Jha, Ishaan Chandupatla, Madhav Nagpal"; arXiv:2610.17160v4 [math.NT], submitted 12 October 2026 (v1), last revised 2 December 2026 (v4), DOI 10.48550/arXiv.2610.17160. The citation_author metadata on the page lists all seven authors in that order, including "Barreto, Jeremy".

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/chowla-cosine-doubling/README.md" | nl -ba | sed -n '37p'
curl -sL "$RAW/problems/chowla-cosine-doubling/lean/README.md" | nl -ba | sed -n '58,60p'
curl -sL https://arxiv.org/abs/2610.17160 | grep -oE '<meta name="citation_author" content="[^"]+"'
curl -sL https://arxiv.org/abs/2610.17160 | grep -oE '<div class="authors">.*</div>'
```

The first two commands show the six-author citation in both files. The last two list all seven arXiv authors, with Jeremy Barreto between Hyunjun Yi and Atharv Jha.

## Expected vs actual

| | |
|---|---|
| **Expected** | Both cited files list all seven authors of arXiv:2610.17160 in arXiv order: Bryan Bu, Fayzan Khan, Hyunjun Yi, Jeremy Barreto, Atharv Jha, Ishaan Chandupatla and Madhav Nagpal. |
| **Actual** | Both lines cite "Bu, Khan, Yi, Jha, Chandupatla and Nagpal", omitting Jeremy Barreto. |

## Proposed fix

In `problems/chowla-cosine-doubling/README.md:37`, replace:

> Proposition 9.7 and Remark 9.8 of Bu, Khan, Yi, Jha, Chandupatla and Nagpal

with:

> Proposition 9.7 and Remark 9.8 of Bu, Khan, Yi, Barreto, Jha, Chandupatla and Nagpal

In `problems/chowla-cosine-doubling/lean/README.md:59`, replace:

> Proposition 9.7 and Remark 9.8 of Bu, Khan, Yi, Jha, Chandupatla and Nagpal (arXiv:2610.17160)

with:

> Proposition 9.7 and Remark 9.8 of Bu, Khan, Yi, Barreto, Jha, Chandupatla and Nagpal (arXiv:2610.17160)

Keep the cited proposition/remark numbers, the arXiv identifier, the Shankar and Kolountzakis citations, and every theorem claim and proof claim unchanged.

## Acceptance criteria

- [ ] `problems/chowla-cosine-doubling/README.md:37` credits "Bu, Khan, Yi, Barreto, Jha, Chandupatla and Nagpal" for Proposition 9.7 and Remark 9.8 of arXiv:2610.17160.
- [ ] `problems/chowla-cosine-doubling/lean/README.md:58-60` credits "Bu, Khan, Yi, Barreto, Jha, Chandupatla and Nagpal" for Proposition 9.7 and Remark 9.8 of arXiv:2610.17160.
- [ ] The cited statements (Proposition 9.7, Remark 9.8), the arXiv identifier, and all theorem and formalization claims remain unchanged.
