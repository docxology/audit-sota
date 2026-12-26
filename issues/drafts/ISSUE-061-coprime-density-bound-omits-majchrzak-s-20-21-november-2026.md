---
id: ISSUE-061
title: "coprime-density-bound omits Majchrzak's 20-21 November 2026 complete-covering negative answer to Problem 4 and repeats its Theorem 3 conclusion"
severity: major
priority: P2
category: attribution
labels: ["attribution", "citations", "provenance", "documentation"]
confidence: high
submit_ready: true
affected: ["problems/coprime-density-bound/README.md:3,9-15,23,27", "problems/coprime-density-bound/GUIDE.pdf", "problems/coprime-density-bound/coprime-density-bound.pdf", "problems/coprime-density-bound/lean/README.md:26,53-60", "README.md:377-378", "https://zenodo.org/records/24408596 (Majchrzak, DOI 10.5281/zenodo.24408596; PDF dated 20 November 2026 UTC revision 2; published 2026-11-21)", "https://zenodo.org/records/24408596/files/Majchrzak_HKLT_Problem4.pdf", "commit 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee (first added 2026-12-04 17:06:13 -0800 / 2026-12-05 01:06:13 UTC)", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2 (snapshot checked; defect survives)"]
source_finding_ids: []
source_candidate_ids: ["DEEP-PRIO-02"]
---

## Summary

The record (first added 4 December 2026) says 'We settle the case of Problem 4 ... that concerns the number of prime factors of the moduli', proves Theorem 1 (at most seven prime factors), Theorem 2 (eight-prime counterexample over 2..19) and Theorem 3 (for every c there are complete coverings with B(M)<c), and says 'Other sets of eight primes, and conditions of other kinds, are the remaining part of the question.' It credits Schroeder's 75-modulus system as showing some condition is needed, but does not cite Majchrzak's preprint (PDF dated 20 November 2026 UTC revision 2; Zenodo published 2026-11-21), which already gives a negative answer to Problem 4, constructs complete coverings with F(M)->-infinity (including a 210-modulus example with F=0.991607913... and density one), proves ten distinct prime factors suffice (4<=r<=10), and gives a chordal-coprime-graph positive condition. Theorem 3 therefore matches an already-proved conclusion via an independent construction, while the sharp seven-vs-eight prime threshold and explicit eight-prime counterexample remain a genuine new sharpening.

## Impact

Readers and citers may treat Problem 4's complete negative answer and the F(M)->-infinity complete-covering result as new here, and may miss Majchrzak's prior ten-prime bound and chordal condition. The record's new contribution is the exact 7-vs-8 prime-factor threshold and the explicit {2,3,5,7,11,13,17,19} counterexample; the issue should preserve and foreground that while crediting and comparing the prior negative result.

## Evidence

- `problems/coprime-density-bound/README.md:3` — States 'We settle the case of Problem 4 ... that concerns the number of prime factors of the moduli', cites Schroeder's 75-modulus system as showing 'some condition is needed', and says 'Other sets of eight primes, and conditions of other kinds, are the remaining part of the question.' The only external link in the README is arXiv:2605.18644v1; no Majchrzak or Zenodo 24408596 appears.
- `problems/coprime-density-bound/README.md:9-15,23,27` — Theorems 1-3 are as quoted; line 15 says Theorem 3 concerns the last sentence of Theorem 1.9 (B(M)<1 does not cover); line 23 gives the classes 0 mod 2, 0 mod 3, 1 mod 4, 5 mod 6, 7 mod 12 plus 5(6i+1) with B(M)=1+(1/12)(1-W), W->infinity; line 27 cites Schroeder's Proposition 3.7 and Theorem 3.2 and Shearer/Scott-Sokal but no Majchrzak.
- `problems/coprime-density-bound/GUIDE.pdf, coprime-density-bound.pdf and lean/README.md:53-60` — GUIDE section 13 says Schroeder answered the first sentence with 75 moduli; note Remark says 'The first sentence of Problem 4 was answered by Schroeder [2, Proposition 3.7]' and 'Theorem 2 shows that seven cannot be replaced by eight; other sets of eight primes are the next question.' lean/README.md lines 53-57 cite only HKLT and Schroeder, and line 60 says other sets of eight primes are the next question. A full-text search finds no Majchrzak or 24408596 mention in the record PDFs or READMEs (the note does cite Schroeder's separate Zenodo DOI 10.5281/zenodo.22874487).
- `https://zenodo.org/api/records/24408596 (fetched 2026-12-26T00:14:37Z, HTTP 200; PDF fetched 2026-12-26T00:14:46Z, HTTP 200)` — Title 'Complete coverings for which a coprime-triple density bound tends to minus infinity', creator Majchrzak, Filip, DOI 10.5281/zenodo.24408596, publication_date 2026-11-21, created 2026-11-21T00:01:03Z, files Majchrzak_HKLT_Problem4.pdf and .zip. PDF header: '20 November 2026 (UTC), revision 2'. Abstract: 'We give a negative answer. A fixed set of ten even moduli covers every integer. Adjoining suitable odd moduli preserves that covering while sending the proposed upper bound to minus infinity. A finite instance with 210 distinct moduli has upper-bound expression below 0.992 and actual density one. A second full cover uses only ten distinct prime factors. For a positive condition beyond the original prime restriction, the chordal graph sieve of Dohmen applies whenever the graph of coprime pairs is chordal.'
- `Majchrzak PDF sections 1-3 (pdftotext, fetched 2026-12-26)` — Section 1 Theorem: sequence of finite systems of distinct congruence classes, each covering all integers, with F(M)->-infinity. Section 2: 200 odd moduli B={3k:1<=k<=500,(k,10)=1} added to the 10 moduli A={2^i,5*2^i:1<=i<=5}; direct rational summation gives F=0.991607913... and covered density exactly one. Section 3: r = least number of distinct prime factors of the common period among complete-covering counterexamples satisfies 4<=r<=10; upper bound uses A'={2^i,29*2^i:1<=i<=29} and P={5,7,11,13,17,19,23}, ten primes.
- `https://arxiv.org/pdf/2605.18644v1 (fetched 2026-12-26T00:19:14Z, HTTP 200)` — HKLT Theorem 1.9 bounds covered density when L=2^a 3^b 5^c and says if the bound is less than 1 then the classes do not cover the integers; Problem 4 asks 'Determine whether Theorem 1.9 holds without the condition L=2^a 3^b 5^c. If not, find less restrictive conditions for the theorem to hold.' Majchrzak's complete coverings with F(M)->-infinity directly answer the first sentence negatively and go beyond the record's Theorem 3 framing.
- `commit 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee (public URL HTTP 200; API fetched 2026-12-26T00:24:48Z) and README.md:377-378` — Record first added 2026-12-04 17:06:13 -0800 (2026-12-05T01:06:13Z), 13 days after Zenodo publication 2026-11-21; root summary says the result 'settles the case of the number of primes in Problem 4' and 'coverings of all integers can have arbitrarily small bound' without mentioning Majchrzak.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '3p;9,15p;23p;27p' problems/coprime-density-bound/README.md
grep -rniE 'Majchrzak|24408596|minus infinity|chordal' problems/coprime-density-bound README.md || echo 'no Majchrzak citation'
pdftotext -raw problems/coprime-density-bound/coprime-density-bound.pdf - | grep -n -A4 'first sentence of Problem 4\|other sets of eight primes'
pdftotext -raw problems/coprime-density-bound/GUIDE.pdf - | grep -n -A4 'Schroeder\|Further questions'
git log --diff-filter=A --format='%H %ad %s' --date=iso -- problems/coprime-density-bound/README.md
curl -sSL 'https://zenodo.org/api/records/24408596' | jq '{title: .metadata.title, creators: [.metadata.creators[].person_or_org.name], publication_date: .metadata.publication_date, created, doi, files: [.files[].key]}'
curl -sSL 'https://zenodo.org/records/24408596/files/Majchrzak_HKLT_Problem4.pdf' -o /tmp/Majchrzak_HKLT_Problem4.pdf
pdftotext /tmp/Majchrzak_HKLT_Problem4.pdf - | sed -n '1,30p;115,140p'
curl -sSL 'https://arxiv.org/pdf/2605.18644v1' -o /tmp/hklt.pdf && pdftotext /tmp/hklt.pdf - | grep -n -A4 'Problem 4'

## Expected vs actual

| | |
|---|---|
| **Expected** | The record README, GUIDE, research note, Lean notes and catalogue summary cite Majchrzak's 20-21 November 2026 preprint (Zenodo DOI 10.5281/zenodo.24408596) as the prior negative answer to Problem 4 and the prior complete-covering construction with F(M)->-infinity and ten prime factors; Theorem 3 is presented as matching/compared with Majchrzak's result (with the independent construction), and the remaining question is stated accurately while foregrounding the new sharp 7-vs-8 prime threshold and explicit eight-prime counterexample. |
| **Actual** | The record cites Schroeder's partial 75-modulus negative example but not Majchrzak; it presents Theorem 3 as one of the theorems proved here and says other sets of eight primes and conditions of other kinds are the remaining part of the question. Majchrzak's 20-21 November preprint already gives a complete negative answer to Problem 4, complete coverings with F(M)->-infinity, a 210-modulus example with F=0.991607913... and density one, ten-prime sufficiency (4<=r<=10) and a chordal condition. |

## Proposed fix

Add Majchrzak, 'Complete coverings for which a coprime-triple density bound tends to minus infinity' (Zenodo DOI 10.5281/zenodo.24408596, PDF dated 20 November 2026 UTC revision 2, published 2026-11-21; PDF https://zenodo.org/records/24408596/files/Majchrzak_HKLT_Problem4.pdf) to problems/coprime-density-bound/README.md, GUIDE/note sources, lean/README.md and root README summary. State that Problem 4 was already answered negatively by Majchrzak and compare Theorems 1-2 as sharpening the prime-count threshold (Majchrzak had 4<=r<=10 and ten primes suffice; the record gives 7 works and 8 fails with explicit 2..19). Compare Theorem 3 with Majchrzak's complete-covering/210-modulus construction (independent explicit construction) and mention the chordal condition when describing remaining conditions. Regenerate the guide/note and site result summary.

## Acceptance criteria

- [ ] problems/coprime-density-bound/README.md, GUIDE.pdf, coprime-density-bound.pdf, lean/README.md and README.md:377-378 cite Majchrzak's Zenodo DOI 10.5281/zenodo.24408596 with the 20-21 November 2026 dates.
- [ ] The record acknowledges Majchrzak's negative answer to Problem 4, complete coverings with F(M)->-infinity and ten-prime sufficiency, and positions Theorems 1-2 as the new sharp 7-vs-8 threshold.
- [ ] Theorem 3 is compared with or marked as matching Majchrzak's prior conclusion and independent construction; the 'remaining part of the question' sentence no longer omits the prior complete negative answer.
- [ ] grep -rniE 'Majchrzak|24408596' problems/coprime-density-bound README.md returns the new citations.
