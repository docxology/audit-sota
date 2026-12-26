---
id: ISSUE-093
title: "depolarizing-threshold-bracket states positive-capacity lower bound up to 0.2029161, omitting December improvements to 0.2196699"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "citations", "priority"]
confidence: high
submit_ready: true
affected: ["problems/depolarizing-threshold-bracket/README.md:3,13", "https://doi.org/10.5281/zenodo.25136213", "https://arxiv.org/abs/2612.35474", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The 23 December 2026 depolarizing-threshold-bracket record presents 0.2029161 as the published lower end of the threshold bracket: line 3 says Ahmed et al. (arXiv:2609.39747v3) "prove $p_{\mathrm{th}}\ge0.2029161$", and line 13 calls the record's positive-capacity interval "a weaker form of ... the later lower ends up to $0.2029161$". Before the record date, Yi Yu's 12 December 2026 Zenodo preprint proves positive unassisted quantum capacity for $0\le p<3(1-1/\sqrt2)/4=0.2196699\ldots$, and Ahmed et al., arXiv:2612.35474v1 (21 December 2026), explicitly reports improving the best known approximate lower bound for the depolarizing channel from 0.2029161 to 0.2196699. The record already cites Yu on line 13 for the value $\eta=1/\sqrt2$ but not for the capacity threshold, and does not cite arXiv:2612.35474. This is a state-of-the-question attribution issue, not a Lean theorem defect.

## Impact

Readers may think 0.2029161 is still the strongest published or preprint positive-capacity lower bound and that the record's $8/100$ lower end is close to the current state of the art. The record's own Lean results and its valid bracket $8/100\le p_{\mathrm{th}}\le1/4$ are unaffected; the framing and attribution are stale.

## Evidence

- `problems/depolarizing-threshold-bracket/README.md:3` — "they prove $p_{\mathrm{th}}\ge0.2029161$" and "so $8/100\le p_{\mathrm{th}}\le1/4$, a bracket that contains the published one."
- `problems/depolarizing-threshold-bracket/README.md:13` — "and of the later lower ends up to $0.2029161$"; the same line cites Yu, Zenodo 10.5281/zenodo.25136213, only parenthetically for "the value $\eta=1/\sqrt2$ also in Yu". The record's own constant on line 7, $p_\ast=3(2-\sqrt2)/8\approx0.2197$, has the same numerical value as Yu's threshold.
- `https://doi.org/10.5281/zenodo.25136213` (version record 25136214; publication date 2026-12-12) — Yi Yu, "The qubit depolarizing channel has positive quantum capacity whenever its Bloch contraction exceeds 1/sqrt(2)". The abstract states: "We prove that the qubit depolarizing channel has strictly positive unassisted quantum capacity, and private capacity, whenever its Bloch contraction exceeds 1/sqrt(2), i.e. for total Pauli error probability $p<3(1-1/\sqrt(2))/4=0.2196699\ldots$".
- `https://arxiv.org/abs/2612.35474` — Rabsan Galib Ahmed, Sujeet Bhalerao, Sungjai Lee, Felix Leditzky, Debbie Leung, Luke Schaeffer and Graeme Smith, "Quantum capacity of qubit channels in Gaussian-land", submitted 21 December 2026. The abstract reports "the improvement of the best known approximate lower bounds for noise thresholds: from 0.2029161 to 0.2196699 for the depolarizing channel".
- The record's catalogue date is 2026-12-23, after both 12 and 21 December 2026.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/depolarizing-threshold-bracket/README.md" | nl -ba | sed -n '3p;13p' | grep -oE '0\.2029161|published one|25136213|eta=1/\\sqrt2' | sort -u; curl -sL https://zenodo.org/api/records/25136213 | jq -r '.id, .conceptdoi, .metadata.publication_date, .metadata.title, .metadata.description' | grep -E '2513621|2026-12-12|positive quantum capacity|0\.2196699'; curl -sL https://arxiv.org/abs/2612.35474 | tr '\n' ' ' | grep -oE '<title>[^<]*|Submitted on[^<]*|from 0\.2029161 to 0\.2196699' | head -3

## Expected vs actual

| | |
|---|---|
| **Expected** | The record should cite Yu (Zenodo 10.5281/zenodo.25136213, 12 December 2026) for positive capacity up to $0.2196699\ldots$ and Ahmed et al. (arXiv:2612.35474v1, 21 December 2026) for the improvement from 0.2029161 to 0.2196699, and should date or qualify 0.2029161 as the earlier, superseded lower bound rather than the latest one. |
| **Actual** | Lines 3 and 13 present 0.2029161 as the published/later lower end, cite Yu only for $\eta=1/\sqrt2$, and omit arXiv:2612.35474 and the 0.2196699 threshold entirely. |

## Proposed fix

Update `problems/depolarizing-threshold-bracket/README.md` lines 3 and 13 to cite Yu's positive-capacity threshold and Ahmed et al., arXiv:2612.35474v1, and replace the unqualified "later lower ends up to 0.2029161" and "bracket that contains the published one" wording with a dated statement: the 0.2029161 bound was later improved to 0.2196699. Keep the record's own $8/100\le p_{\mathrm{th}}\le1/4$ result and Lean claims as stated, noting that the lower end is weaker than the current preprint lower bound. Add the two references to the credits list if the record maintains one.

## Acceptance criteria

- [ ] `problems/depolarizing-threshold-bracket/README.md:3,13` cite Yu (Zenodo 10.5281/zenodo.25136213, 12 December 2026) for positive capacity below 0.2196699 and Ahmed et al. (arXiv:2612.35474v1, 21 December 2026) for the improvement from 0.2029161 to 0.2196699.
- [ ] The text no longer presents 0.2029161 as the latest published lower end or describes the record's bracket without noting the later lower bound.
- [ ] The record's Lean theorems and its own bracket remain unchanged; only the literature framing and citations are revised.
