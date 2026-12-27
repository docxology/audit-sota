---
id: ISSUE-166
title: "commuting-dilation-lower-bound omits Dhang-Mukherjee's 18 December 2026 C_2 <= pi/2 upper bound and still calls upper bounds beyond 2d open"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/commuting-dilation-lower-bound/README.md:23"
  - "problems/commuting-dilation-lower-bound/lean/README.md:64-70,85"
  - "problems/commuting-dilation-lower-bound/GUIDE.pdf p.2 §3 and p.5 §8(i),(iii)"
  - "https://arxiv.org/abs/2612.30405"
  - "https://arxiv.org/abs/2606.12506"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record's literature remark and Scope bullets present Thompson's `C_2 ≤ 2/√φ = 1.572...` as the `C_2` upper-bound frontier and list upper bounds other than `2 d` as a next question. On 18 December 2026 Dhang and Mukherjee posted arXiv:2612.30405v1 proving `C_2 ≤ π/2 ≈ 1.5708`, improving Thompson's bound, and `C_3 ≤ 2.0243` via Thompson's recursion. Moreover Thompson's own Theorem B(i) (arXiv:2606.12506v1) already gives `√d < C_d < √(2d)` for every `d ≥ 2`, so the Scope bullet is stale against the record's cited source even before the new preprint. The record's rigorous lower bounds, certificates, proofs and Lean declarations are unaffected.

## Impact

Readers and citers see an outdated `C_2` upper bound and a statement that upper bounds other than `2d` remain open, missing both Thompson's general `√(2d)` bound and the 18 December improvement. This is a literature/state-of-question update only; no theorem, proof or Lean declaration is challenged.

## Evidence

- `problems/commuting-dilation-lower-bound/README.md:23` — “These are lower bounds only. Gerhold and Shalit obtain $`C_2\ge4/\varphi^2=1.527\dots`$ from the almost Mathieu operator at $`\theta=4\pi/5`$, and Thompson shows $`C_2\le2/\sqrt\varphi=1.572\dots`$.”
- `problems/commuting-dilation-lower-bound/lean/README.md:66-69` — cites Thompson (arXiv:2606.12506) and “his upper bound `C_2 ≤ 2 / √φ = 1.572...`”.
- `problems/commuting-dilation-lower-bound/lean/README.md:85` — “* Upper bounds other than `2 d` are the next question.”
- `problems/commuting-dilation-lower-bound/GUIDE.pdf` p.2 §3 — “Thompson (arXiv:2606.12506) proves … and shows `C_2 ≤ 2/√φ = 1.572...`”; p.5 §8(i),(iii) — “Further questions. (i) The value of `C_d` for `d ≥ 2`; for `C_2` Theorem 3 and Thompson's upper bound give `4/2.591046794 ≤ C_2 ≤ 2/√φ`. … (iii) Upper bounds for `C_d` other than `2d`.”
- `https://arxiv.org/abs/2612.30405` — Atanu Dhang and Mithun Mukherjee, “The universal commuting dilation constant for pairs is at most `π/2`”, arXiv:2612.30405v1, submitted 2026-12-18: abstract and Section 1 prove `C_2 ≤ π/2`, explicitly improving Thompson's `2/√φ`; Section 1 gives “1.5438 ≈ `c_{θ_s}` ≤ `C_2` ≤ `π/2` ≈ 1.5708” and “To the best of our knowledge, the bound `π/2` is new”; Remark 3.3 gives `C_3 ≤ 2.0243`.
- `https://arxiv.org/abs/2606.12506` — Ian Thompson, “On the universal commuting dilation constant”, arXiv:2606.12506v1, submitted 2026-06-10: Theorem A gives `C_2 ≤ 2/√φ`; Theorem B(i) gives `√d < C_d < √(2d)` for every `d ≥ 2`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/commuting-dilation-lower-bound/README.md | sed -n '23p'
nl -ba problems/commuting-dilation-lower-bound/lean/README.md | sed -n '64,70p;82,85p'
pdftotext -layout problems/commuting-dilation-lower-bound/GUIDE.pdf - | grep -n -A6 'Further questions'
curl -sSL https://arxiv.org/abs/2612.30405 | grep -E 'citation_title|citation_author|citation_date'
curl -sSL https://arxiv.org/pdf/2612.30405 | pdftotext -layout - - | grep -n -E '1\.5708|is new|2\.0243'
curl -sSL https://arxiv.org/pdf/2606.12506 | pdftotext -layout - - | grep -n -E 'Theorem A|Theorem B|2d'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The literature remark and Scope/GUIDE bullets state the current upper-bound frontier: Thompson's `C_d < √(2d)` for every `d ≥ 2` and `C_2 ≤ 2/√φ`, plus Dhang-Mukherjee's 18 December 2026 `C_2 ≤ π/2` and `C_3 ≤ 2.0243`; residual open questions concern sharper bounds for `d ≥ 3` and closing the `C_2` interval, not “upper bounds other than `2d`”. |
| **Actual** | `README.md:23` and `GUIDE.pdf` §3/§8(i) quote only Thompson's `C_2 ≤ 2/√φ`; `lean/README.md:68-69` does the same; `lean/README.md:85` and `GUIDE.pdf` p.5 §8(iii) still say upper bounds other than `2d` are the next question. Neither document mentions Dhang-Mukherjee or Thompson's `C_d < √(2d)`. |

## Proposed fix

Update literature/status prose only. In `problems/commuting-dilation-lower-bound/README.md:23`, add that Dhang and Mukherjee (arXiv:2612.30405v1, 18 December 2026) prove `C_2 ≤ π/2 ≈ 1.5708`, improving Thompson's `2/√φ ≈ 1.5723`, and `C_3 ≤ 2.0243`, so the record's rigorous lower bound gives `1.5437775995... < C_2 ≤ π/2`. In `problems/commuting-dilation-lower-bound/lean/README.md:64-70`, cite Dhang-Mukherjee and Thompson's `C_d < √(2d)` (already in the cited source); at line 85 replace “Upper bounds other than `2 d` are the next question” with the remaining question of sharper upper bounds for `d ≥ 3` and closing the `C_2` gap. Update `GUIDE.pdf` p.2 §3 and p.5 §8(i),(iii) consistently (and the note PDF p.2 remark if regenerated). Do not change the lower-bound theorems, certificates, note proof outline, proofs or Lean declarations.

## Acceptance criteria

- [ ] `README.md:23`, `lean/README.md:64-70,85`, and `GUIDE.pdf` §3/§8 state Dhang-Mukherjee arXiv:2612.30405v1 (18 December 2026), `C_2 ≤ π/2`, `C_3 ≤ 2.0243`, and Thompson's `C_d < √(2d)` for `d ≥ 2`.
- [ ] No document still presents “upper bounds other than 2d” or `C_2 ≤ 2/√φ` as the complete `C_2` upper-bound frontier.
- [ ] Lower-bound theorems, certificates, proof text and all Lean declarations are unchanged.

## Notes / uncertainty

The Dhang-Mukherjee preprint postdates the record's 11 December 2026 first release but predates the 25 December snapshot; this is a post-record literature/status disclosure, not a priority finding against the record's lower bounds. The arXiv record shows only v1 as of 2026-12-27.
