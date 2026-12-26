---
id: ISSUE-070
title: "Credit erdosproblemaday's 20 October 2026 exact certificate in the borsuk-projectors-eleven opening"
severity: medium
priority: P2
category: attribution
labels: ["priority", "headline", "provenance", "catalog-summary"]
confidence: high
submit_ready: true
affected: ["problems/borsuk-projectors-eleven/README.md:3,32", "https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-PRIO-03"]
---

## Summary

The 4 December 2026 record opens 'We settle the case of the upper bound, for one set, of the question that OpenAI leave open about their counterexample to Borsuk's covering assertion'. The same paragraph later states the value eleven had been certified before the note by erdosproblemaday.com day entry 505, closed 20 October 2026, and line 32 cites that exact certificate and SAT check. The day 505 page states an exact certificate that eleven sets cover X and that with OpenAI's theorem the Borsuk number is exactly 11. Thus the question OpenAI left open was already settled 45 days earlier; the record's new contribution is an explicit Lean-checked cover by different cells.

## Impact

Readers relying on the opening sentence may overstate the record's priority and miss that b(X)=11 had already been exactly certified on 20 October 2026.

## Evidence

- `problems/borsuk-projectors-eleven/README.md:3` — Opening says 'We settle the case of the upper bound, for one set, of the question that OpenAI leave open...'; later in the same paragraph says 'The value eleven ... had been reported numerically in two public repositories and certified before this note by a computer-assisted exact computation (erdosproblemaday.com, day entry 505, closed 20 October 2026)'.
- `problems/borsuk-projectors-eleven/README.md:32` — Cites the earlier exact certificate of erdosproblemaday.com and its SAT check of the finite obstruction (verification bundle commit fc14c82).
- `https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed` — Page title includes 'an exact certificate here that eleven pieces suffice, so with OpenAI's theorem that set's Borsuk number is 11'; marked 'CLOSED OCT 20, 2026'; body says 'Ours: an exact certificate that eleven sets do cover X, which with OpenAI's theorem makes its Borsuk number exactly 11 (reported numerically, without a certificate, on 10 October)'.
- `README.md:316` — Root summary already says this is an upper bound for one set, not a resolution of Borsuk's problem, and the value eleven had been certified earlier by exact computer-assisted computation.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/borsuk-projectors-eleven/README.md" | nl -ba | sed -n '3p;32p'; curl -sL "$RAW/README.md" | nl -ba | sed -n '316p'; curl -sL https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed | grep -oE 'CLOSED OCT 20, 2026|Ours: an exact certificate[^<]*' | head -5

## Expected vs actual

| | |
|---|---|
| **Expected** | The opening should present the record as an explicit Lean-checked eleven-set cover/recertification of the value b(X)=11 already certified by erdosproblemaday.com on 20 October 2026, not as settling an open question; keep the upper-bound-only caveat and the open smallest-dimension question. |
| **Actual** | The first sentence says 'We settle the case ... of the question that OpenAI leave open' and only later in the same paragraph discloses the prior 20 October certificate; the root summary is more careful. |

## Proposed fix

Rewrite problems/borsuk-projectors-eleven/README.md:3 to say the record gives an explicit Lean-checked cover of X by eleven sets of smaller diameter; with OpenAI's b(X)>=11 this recertifies b(X)=11, already certified by erdosproblemaday.com on 20 October 2026, and the smallest failing dimension remains open. Cite day 505 in the first sentence. No Lean changes are needed.

## Acceptance criteria

- [ ] problems/borsuk-projectors-eleven/README.md:3 does not claim to settle a question OpenAI left open without stating the prior 20 October 2026 exact certification.
- [ ] The opening distinguishes the new contribution (explicit Lean-checked cells) from the prior certificate.
- [ ] The upper-bound-only and smallest-dimension caveats remain.
