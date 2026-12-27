---
id: ISSUE-156
title: "two-colour-rado README omits Banerjee's a >= 2 hypothesis"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "citations"]
confidence: high
submit_ready: true
affected:
  - "problems/two-colour-rado-numbers/README.md:20,33"
  - "problems/two-colour-rado-numbers/two-colour-rado-numbers.pdf p.1 Remark"
  - "https://www.cs.umd.edu/~gasarch/RADOSTUD/hrid-rado.pdf (Banerjee, Corollary 7)"
  - "https://sotaresearch.org/assets/papers.js (two-colour-rado-numbers scope/result mirror)"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/two-colour-rado-numbers/README.md:33` says: “The statements about the literature, namely the wording of the two conjectures, Theorems 3.5 and 3.6 of the source and the upper bound $`a^3-a^2`$ of Banerjee for $`x+ay=a^2z`$, are cited and lie outside Lean.” It omits the hypothesis $`a\ge2`$ from Banerjee's upper bound. The record's own note at p. 1 records it correctly as “$`R(x+ay=a^2z)\le a^3-a^2`$ for $`a\ge2`$,” and H. Banerjee, *General upper and lower bounds for some Rado numbers* (PDF dated 1 September 2026), Corollary 7 states $`R_2(1,a,-a^2)\le a^3-a^2`$ for $`a\in\mathbb N`$ and $`a\ge2`$.

Without $`a\ge2`$ the printed bound is false: at $`a=1`$ the equation $`x+ay=a^2z`$ becomes $`x+y=z`$, and the bound would read $`R(x+y=z)\le0`$, whereas the two-colour Rado number of $`x+y=z`$ is $`5`$. The README itself notes at line 20 that $`1`$ is not the Rado number of $`x+y=z`$ (because $`x=y=z=1`$ is not a solution); the true value is $`5`$. This is a dropped side condition in a cited literature bound; the Lean theorems are unaffected.

## Impact

A reader applying the cited Banerjee bound to all positive $`a`$ gets a false inequality at $`a=1`$ (and the README's own $`q=1`$ discussion already shows the value $`1`$ is spurious, though the actual Rado number is $`5`$). The note, the original paper, and Lean remain correct; the defect is that the README and its public scope mirror overstate the cited bound by dropping $`a\ge2`$.

## Evidence

- `problems/two-colour-rado-numbers/README.md:33` — “The statements about the literature, namely the wording of the two conjectures, Theorems 3.5 and 3.6 of the source and the upper bound $`a^3-a^2`$ of Banerjee for $`x+ay=a^2z`$, are cited and lie outside Lean.”
- `problems/two-colour-rado-numbers/README.md:20` — “At $`q=1`$ the formula of Conjecture 6.1 gives $`1`$, which is not the Rado number of $`x+y=z`$, because $`x=y=z=1`$ is not a solution; this is why $`q\ge2`$. Pairs $`a\ge2b-1`$ outside the family of Theorem 2 are not treated.”
- `problems/two-colour-rado-numbers/two-colour-rado-numbers.pdf` p. 1, Remark — “Banerjee [1, Corollary 7] gives $`R(x+ay=a^2z)\le a^3-a^2`$ for $`a\ge2`$, which equals the value of Theorem 1 only for $`a=2`$. Statements about the literature were not checked in Lean.”
- `https://www.cs.umd.edu/~gasarch/RADOSTUD/hrid-rado.pdf`, H. Banerjee, Corollary 7 (PDF creation date 1 September 2026) — “Corollary 7. $`R_2(1,a,-a^2)\le a^3-a^2`$ for $`a\in\mathbb N`$ and $`a\ge2`$”; proof: “$`R_2(1,a,-a^2)\le a^3-a^2`$ for every integer $`a\ge2`$.”
- `a=1` counterexample: $`x+ay=a^2z`$ becomes $`x+y=z`$; the two-colour Rado number of $`x+y=z`$ is $`5`$ (for instance $`\{1,2,3,4\}`$ has a colouring avoiding a monochromatic solution, while every colouring of $`\{1,\dots,5\}`$ has one), so $`a^3-a^2=0`$ cannot be an upper bound. The README's line 20 already notes that the conjectured formula's value $`1`$ at $`q=1`$ is not the Rado number.
- `https://sotaresearch.org/assets/papers.js` (`two-colour-rado-numbers`, `scope`) — repeats the README scope sentence including “the upper bound $`a^3-a^2`$ of Banerjee for $`x+ay=a^2z`$” without $`a\ge2`$.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/two-colour-rado-numbers/README.md | sed -n '18,21p;31,34p'
pdftotext problems/two-colour-rado-numbers/two-colour-rado-numbers.pdf - | sed -n '/Remark/,+8p'
curl -sSL https://www.cs.umd.edu/~gasarch/RADOSTUD/hrid-rado.pdf | pdftotext - - | grep -n -A3 'Corollary 7'
curl -sSL https://sotaresearch.org/assets/papers.js | grep -o 'the upper bound[^"]*' | head -2
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:33` states Banerjee's upper bound with the hypothesis $`a\ge2`$, matching the record's note p. 1 Remark and Banerjee's Corollary 7; optionally it hyperlinks the Banerjee PDF. The public `papers.js` scope mirror matches. |
| **Actual** | `README.md:33` states “the upper bound $`a^3-a^2`$ of Banerjee for $`x+ay=a^2z`$” with no $`a\ge2`$ restriction, which is false at $`a=1`$ where the Rado number of $`x+y=z`$ is $`5`$; the public scope mirror repeats the sentence. |

## Proposed fix

Change `README.md:33` to say “the upper bound $`a^3-a^2`$ of Banerjee for $`x+ay=a^2z`$ with $`a\ge2`$” (and optionally add a link to the Banerjee PDF). Update the public `papers.js` scope mirror if it is generated from the README. Do not alter the note, the cited bound, or any Lean theorem; the note's p. 1 Remark already carries the correct hypothesis, and the README's line 20 discussion of $`q=1`$ is consistent with the true Rado number $`5`$.

## Acceptance criteria

- [ ] `README.md:33` includes the $`a\ge2`$ hypothesis in Banerjee's upper bound (and optionally links the paper).
- [ ] The public `papers.js` scope mirror is consistent with the README.
- [ ] No theorem, note, or Lean source is changed.

## Notes / uncertainty

The original paper's PDF metadata gives 1 September 2026; Corollary 7 and its proof both state $`a\ge2`$. The note at p. 1 already includes $`a\ge2`$, so this is a README-only omitted hypothesis. The missing hyperlink is optional; the substantive correction is adding $`a\ge2`$. The README's line 20 says $`1`$ is not the Rado number of $`x+y=z`$ rather than stating the value $`5`$; this issue does not ask to change that discussion, only to use it as evidence that the unqualified $`a=1`$ bound cannot hold.
