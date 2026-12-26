---
id: ISSUE-095
title: "thrackle state of the question omits intervening October-December 2026 bounds beyond Filkovic"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "citations"]
confidence: high
submit_ready: true
affected: ["problems/thrackle-pattern-laws-even-eight/README.md:14-17", "https://arxiv.org/abs/2610.17508", "https://arxiv.org/abs/2610.31589", "https://arxiv.org/abs/2612.06932", "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/25", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The 23 December 2026 thrackle-pattern-laws-even-eight record's state of the question (lines 14-17) reports only the best refereed bound $|E|\le1.393(|V|-1)$ (Xu, 2021) and A. Houlberg's 17 December 2026 unreferenced claim $24|E|\le29|V|-30$ for $|V|\ge6$. It omits three earlier unrefereed arXiv bounds posted between October and December 2026: Truman Scoppetto, arXiv:2610.17508 (13 October 2026), $m\le1.385(n-1)$ for $n\ge4$; Dániel Gábor Simon, arXiv:2610.31589 (v1 22 October 2026, v2 4 November 2026), $m\le\lfloor4(n-1)/3\rfloor$ for $n\ge4$; and Xidan Song, arXiv:2612.06932 (4 December 2026), $m\le\lfloor(87n-90)/70\rfloor$ for $n\ge6$. All three are weaker than Houlberg's 29/24 claim but improve on the 2021 refereed bound; they are the intervening unreferenced improvements that the state of the question currently skips. Public issue #25 already covers Filkovic's $5n/4$ and $6n/5$ omissions; this draft addresses the separate remaining omission.

## Impact

Readers see a jump from the 2021 refereed bound to the 17 December 2026 Houlberg claim, missing the October-December 2026 improvements that were available before the record date and form part of the chronology. The record's own new laws are not questioned.

## Evidence

- `problems/thrackle-pattern-laws-even-eight/README.md:14-17` — "State of the question: Conway's conjecture holds for every graph with at most 16 vertices (Filković, Theorem 1.1); the best refereed bound is $|E|\le1.393(|V|-1)$ (Y. Xu, Appl. Math. Comput. 389 (2021) 125573); $24|E|\le29|V|-30$ for $|V|\ge6$ is claimed without refereeing (A. Houlberg, Zenodo, doi:10.5281/zenodo.25348903, 17 December 2026)."
- `https://arxiv.org/abs/2610.17508` — Truman Scoppetto, "Another Brick in the Wall: A Computationally Assisted Proof of an Improved Upper Bound for Thrackles", submitted 13 October 2026. The abstract states: "we improve the known upper bound toward this conjecture to $m\le1.385(n-1)$ for $n\ge4$."
- `https://arxiv.org/abs/2610.31589` — Dániel Gábor Simon, "Conway's thrackle conjecture: a new upper bound of $\frac43n$", submitted 22 October 2026 (v2 4 November 2026). The abstract proves that "every thrackle on $n\ge4$ vertices has at most $\lfloor4(n-1)/3\rfloor$ edges."
- `https://arxiv.org/abs/2612.06932` — Xidan Song, "Decagon pairs and an improved upper bound for thrackleable graphs", submitted 4 December 2026. The abstract proves that "a thrackleable graph with $n\ge6$ vertices has at most $\lfloor(87n-90)/70\rfloor$ edges"; it also notes that the leading coefficient improves Filković's $5/4$ by $1/140$.
- All three preprints predate the record's 23 December 2026 date. Houlberg's 17 December 2026 claim $29/24\approx1.2083$ is numerically stronger, so the fix is to add the intervening bounds, not to claim they supersede Houlberg.
- Public issue #25 in the record's GitHub tracker already raises the Filkovic $5n/4$ and $6n/5$ omissions; the Scoppetto, Simon and Song bounds are not covered there and are the remaining state-of-question gap.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/thrackle-pattern-laws-even-eight/README.md" | nl -ba | sed -n '14,17p'; for id in 2610.17508 2610.31589 2612.06932; do echo "== $id"; curl -sL https://arxiv.org/abs/$id | tr '\n' ' ' | grep -oE '<title>[^<]*|Submitted on [^<]*|m\\le1\.385\(n-1\)|lfloor4\(n-1\)/3\\rfloor|lfloor\(87n-90\)/70\\rfloor' | head -6; done

## Expected vs actual

| | |
|---|---|
| **Expected** | Lines 14-17 should list the unreferenced Scoppetto, Simon and Song bounds with arXiv identifiers, dates and stated ranges, between the 2021 refereed 1.393 bound and the 17 December 2026 Houlberg claim, and mark them as unrefereed preprints. |
| **Actual** | Lines 14-17 cite only Xu's refereed 1.393 bound and Houlberg's 29/24 claim, omitting the October-December 2026 bounds from Scoppetto, Simon and Song. |

## Proposed fix

Extend the State of the question in `problems/thrackle-pattern-laws-even-eight/README.md:14-17` to cite Truman Scoppetto, arXiv:2610.17508 (13 October 2026), Dániel Gábor Simon, arXiv:2610.31589 (22 October 2026; v2 4 November 2026), and Xidan Song, arXiv:2612.06932 (4 December 2026), with their stated bounds and an unrefereed label. Keep Houlberg's 29/24 claim as the latest and numerically strongest unreferenced bound, and leave Filkovic's $5n/4$ and $6n/5$ to public issue #25 unless the two are combined in one revision.

## Acceptance criteria

- [ ] `problems/thrackle-pattern-laws-even-eight/README.md:14-17` cite arXiv:2610.17508, arXiv:2610.31589 and arXiv:2612.06932 with dates and their stated bounds, identified as unreferenced.
- [ ] The state of the question no longer jumps from the 2021 refereed 1.393 bound to the 17 December 2026 Houlberg claim without the intervening October-December bounds.
- [ ] The wording does not imply that Scoppetto, Simon or Song supersede Houlberg's 29/24 claim; Filkovic's $5n/4$ and $6n/5$ remain covered by public issue #25.
