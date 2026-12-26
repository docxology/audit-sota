---
id: ISSUE-060
title: "root-lines-grothendieck claims to prove the Fishburn-Reeds conjecture although Pokutta's Lemmata note proved the exact values and ratio on 22-29 November 2026"
severity: major
priority: P1
category: attribution
labels: ["attribution", "citations", "provenance", "documentation"]
confidence: high
submit_ready: true
affected: ["problems/root-lines-grothendieck/README.md:3,9-19,33", "problems/root-lines-grothendieck/GUIDE.pdf", "problems/root-lines-grothendieck/root-lines-grothendieck.pdf", "problems/root-lines-grothendieck/lean/README.md:24-29,31-46", "README.md:356-357", "https://lemmata.iol.berlin/fishburn-reeds-classical-bound (Pokutta, v1 2026-11-22, last 2026-11-29; Lean fixed_shift; checked at commit 3c18a81)", "https://lemmata.iol.berlin/fishburn-reeds-classical-bound/shifts", "https://github.com/ZIB-IOL/lemmata/blob/7ef78a67b09046bc2adc6dd978eeb8e3f29efe0a/lean/Lemmata/FishburnReedsClassicalBound/Main.lean", "commit 13e636ec9a7e695b98db112f79be6d94654793c5 (first added 2026-12-11)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2 (snapshot checked; defect survives)"]
source_finding_ids: []
source_candidate_ids: ["DEEP-PRIO-01"]
---

## Summary

The record (first added 11 December 2026) says 'We prove the conjecture on the Fishburn-Reeds family recorded by Marton, Divianszky, Bene and Vertesi exactly as they posed it' and proves the exact classical and vector values and ratio (3k-5)/(2k-3) for every k>=3. Pokutta's Lemmata note 'The exact classical value of the Fishburn-Reeds matrices' (v1 22 November 2026, last 29 November 2026) already proves the same exact values and ratio for every d>=2, with a kernel-checked Lean theorem fixed_shift, and its companion shifts page proves P-I improves on P-(2/3)I for every d>=7 with explicit d=7,8 values and optimal shifts in dimensions 7-10. The record cites only arXiv:2611.22893v1, arXiv:2409.03739v4 and Fishburn-Reeds; it nowhere cites the Lemmata note, and its Theorem 2 (k>=8) and d=8 contradiction observation are weaker than or already covered by the prior 22-29 November result.

## Impact

Readers and citers may attribute the all-k proof of the Fishburn-Reeds ratio to this record when a kernel-checked proof and earlier note existed 19 days before its first commit, and may treat the d=8 contradiction with Designolle-Vertesi-Pokutta as new when the prior companion page already shows the standard shift is suboptimal for every d>=7. The record's independent Lean formalization can still be presented as such once reframed.

## Evidence

- `problems/root-lines-grothendieck/README.md:3` — States 'We prove the conjecture on the Fishburn-Reeds family recorded by Marton, Divianszky, Bene and Vertesi exactly as they posed it ... for every k>=3, the ratio ... is (3k-5)/(2k-3)' and adds 'for d=8 this contradicts a statement of Designolle, Vertesi and Pokutta, Section III.B'; it cites only arXiv:2611.22893v1, arXiv:2409.03739v4 and Fishburn-Reeds, with no Lemmata citation.
- `problems/root-lines-grothendieck/README.md:9-19,33` — Theorem 1 states L_1(P-(2/3)I)=k(k-1)(2k-3)/3 and Q_k(P-(2/3)I)=k(k-1)(3k-5)/3 for k>=3; Theorem 2 states for k>=8 there is t>2/3 with larger ratio; line 19 says cases k<=7 are not treated; line 33 literature paragraph cites Marton et al., Designolle et al. and Fishburn-Reeds, no Lemmata.
- `problems/root-lines-grothendieck/lean/README.md:24-29` — Scope says 'This answers, as posed, the sentence of arXiv:2611.22893v1, Section 4.1' and 'for k = 8 it negates a sentence of arXiv:2409.03739v4, Section III.B'; grep for lemmata/iol.berlin/ZIB in problems/root-lines-grothendieck returns no hits (the only Pokutta mentions are the coauthored Designolle-Vertesi-Pokutta paper).
- `https://lemmata.iol.berlin/fishburn-reeds-classical-bound (fetched 2026-12-26T00:13:28Z, HTTP 200)` — Sebastian Pokutta, 'The exact classical value of the Fishburn-Reeds matrices', v1 2026-11-22, last 2026-11-29. Abstract: 'For the Fishburn-Reeds matrix of order d(d-1) we prove that the exact classical value is 2d(d-1)(2d-3). This establishes the conjectured vector-to-classical ratio (3d-5)/(2d-3) in every dimension d>=2. ... the standard shift is strictly suboptimal for every d>=7. Two explicit sign strategies and an integer upper certificate determine the global optimal uniform shifts in dimensions seven through ten.' Theorem 1: C(4)=2N(2d-3), Q_d(4)=2N(3d-5), Q_d(4)/C(4)=(3d-5)/(2d-3). Formal verification: all 8 results kernel-checked (Lean v4.35.0), theorem Lemmata.FishburnReedsClassicalBound.fixed_shift; checked at commit 3c18a81cda48.
- `formula alignment (Pokutta page and problems/root-lines-grothendieck/README.md:7-17)` — Pokutta writes G=VV^T with rows e_i +/- e_j, P=G/2, F_t=3G-tI=6(P-(t/6)I). The record's P is the Gram matrix of v_l=(e_i +/- e_j)/sqrt(2), so F_4=6(P-(2/3)I), C(4)/6=2N(2k-3)/6=k(k-1)(2k-3)/3 and Q_k(4)/6=k(k-1)(3k-5)/3, matching the record's Theorem 1 and ratio.
- `https://lemmata.iol.berlin/fishburn-reeds-classical-bound/shifts (fetched 2026-12-26T00:13:31Z, HTTP 200) and https://arxiv.org/pdf/2409.03739v4 (fetched 2026-12-26T00:14:11Z, HTTP 200)` — Shifts page: 'P-I itself improves upon P-(2/3)I for every d>=7, and gives 35/24 and 28/19 in dimensions seven and eight. Table 1 of Designolle et al. (2026) gives 16/11 and 19/13 at the fixed shift.' Designolle et al. Section III.B extends the optimality claim to d in {6,7,8}; thus the prior pages already show the standard 2/3 shift is suboptimal for d=7 and 8.
- `https://api.github.com/repos/ZIB-IOL/lemmata/commits/7ef78a67b09046bc2adc6dd978eeb8e3f29efe0a and raw Main.lean (fetched 2026-12-26T00:14:32Z, HTTP 200)` — Commit 7ef78a6 dated 2026-11-29T15:31:34Z; Main.lean at that commit contains 'theorem fixed_shift (d : Nat) (hd : 2 <= d) : FixedShift d' (line 172); GitHub API lists Main.lean commits dated 2026-11-22.
- `commit 13e636ec9a7e695b98db112f79be6d94654793c5 (public URL HTTP 200; API fetched 2026-12-26T00:24:48Z)` — author date 2026-12-11T18:25:38Z, subject 'Prepare 89 mathematical results for publication'; 19 days after Pokutta v1 2026-11-22 and 12 days after last 2026-11-29.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '3p;9,19p;33p' problems/root-lines-grothendieck/README.md
grep -rniE 'lemmata|iol\.berlin|fixed_shift|ZIB' problems/root-lines-grothendieck README.md || echo 'no Lemmata citation'
pdftotext -raw problems/root-lines-grothendieck/GUIDE.pdf - | grep -n -A4 'What the result settles'
git log --diff-filter=A --format='%H %ad %s' --date=iso -- problems/root-lines-grothendieck/README.md
curl -sSL 'https://lemmata.iol.berlin/fishburn-reeds-classical-bound' | sed 's/<[^>]*>/ /g' | tr -s ' \n' ' ' | grep -oE 'v1 2026-11-22[^.]{0,30}last 2026-11-29|2d\(d-1\)\(2d-3\)|fixed_shift|kernel-checked \(Lean v4\.35\.0\)' | sort -u
curl -sSL 'https://lemmata.iol.berlin/fishburn-reeds-classical-bound/shifts' | sed 's/<[^>]*>/ /g' | tr -s ' \n' ' ' | grep -oE 'P−I[^.]{0,160}|35/24[^.]{0,90}|16/11[^.]{0,50}' | head
curl -sSL 'https://raw.githubusercontent.com/ZIB-IOL/lemmata/7ef78a67b09046bc2adc6dd978eeb8e3f29efe0a/lean/Lemmata/FishburnReedsClassicalBound/Main.lean' | grep -n 'theorem fixed_shift'

## Expected vs actual

| | |
|---|---|
| **Expected** | problems/root-lines-grothendieck/README.md, GUIDE/note sources and lean/README.md cite Pokutta's Lemmata note (22-29 November 2026) and the companion shifts page as prior proofs of the exact classical and vector values and ratio for every k>=3 and of the d>=7 suboptimality/optimal shifts; the record presents its work as an independent proof/Lean formalization, and compares its Theorem 2 and d=8 contradiction observation with the prior results. |
| **Actual** | The record opens 'We prove the conjecture ... exactly as they posed it', repeats Theorems 1-2 without citing Pokutta's Lemmata note or shifts page, and presents the d=8 contradiction with Designolle-Vertesi-Pokutta as its own observation although the prior companion page already shows P-I beats P-(2/3)I for every d>=7 and Designolle's Section III.B claim was already contradicted for d=7 and 8. The only Pokutta reference is the coauthored Designolle-Vertesi-Pokutta paper. |

## Proposed fix

Add Pokutta, 'The exact classical value of the Fishburn-Reeds matrices' (Lemmata, v1 2026-11-22, last 2026-11-29, https://lemmata.iol.berlin/fishburn-reeds-classical-bound; Lean Lemmata.FishburnReedsClassicalBound.fixed_shift, ZIB-IOL/lemmata) and the companion page https://lemmata.iol.berlin/fishburn-reeds-classical-bound/shifts to problems/root-lines-grothendieck/README.md, its lean/README.md, GUIDE/note sources and any catalogue summary. Reframe 'We prove the conjecture ...' as an independent proof or Lean formalization of an already established theorem, state that Theorem 2 (k>=8) is weaker than the prior d>=7 non-optimality and d=7..10 optimal-shift results, and qualify the Designolle Section III.B contradiction as already known from the prior shift page. Regenerate the guides/note and result summary.

## Acceptance criteria

- [ ] problems/root-lines-grothendieck/README.md, GUIDE.pdf, root-lines-grothendieck.pdf and lean/README.md cite Pokutta's 22-29 November 2026 Lemmata note and shifts page with URLs/Lean declaration.
- [ ] The 'We prove the conjecture ... exactly as they posed it' framing is qualified as an independent proof/formalization of a result already established before the record's 11 December 2026 first commit.
- [ ] Theorem 2 and the literature note acknowledge the prior d>=7 non-optimality, d=7..10 optimal shifts, and that the Designolle Section III.B contradiction for d=7 and 8 was already shown there.
- [ ] grep -rniE 'lemmata|iol\.berlin|fixed_shift' problems/root-lines-grothendieck README.md returns the new citations.
