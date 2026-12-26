---
id: ISSUE-097
title: "binary-rota rank-five status omits Petkov's 13 December 2026 partial rank-five result and a Correia companion"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "citations"]
confidence: high
submit_ready: true
affected: ["problems/binary-rota-basis-ranks-four-five/README.md:20,69", "https://hexagonmath.org/2612.01721", "https://hexagonmath.org/pdf/2612.01721v1", "https://doi.org/10.5281/zenodo.24866983", "https://doi.org/10.5281/zenodo.24865975", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) states the binary rank-five literature status at README.md:20 only through T. Correia's Zenodo record 10.5281/zenodo.24865975 (the online form over F_2^5) and A. Uyar's 10.5281/zenodo.25128724 (claiming every rank-five matroid), adding that Theorem 6 is a reduction independent of both. It omits Samuil Petkov's Hexagon preprint hexagon:2612.01721v1, dated 11 December 2026 and published 13 December 2026, which proves in Lean 4.27, with pure-RUP LRAT certificates for the rank-four bridge, that the conjecture holds for all 2-sums of rank at most four matroids in ranks 5, 6 and 7, and proves unconditionally in Lean 4.27 that it holds for every rank-five matroid whose simplification is not 3-connected; combined with Kirchweger-Scheucher-Szeider (2022), this reduces rank five to 3-connected simple rank-five matroids of girth 3. Petkov does not settle all rank-five matroids, so the record's Theorem 6 reduction remains distinct; the literature status and credits should nevertheless cite Petkov. The record also cites only one of Correia's two 5 December 2026 Zenodo preprints and omits the companion on rank-five matroids with at most eight nonloop parallel classes (10.5281/zenodo.24866983).

## Impact

Readers may believe the December 2026 partial rank-five results are limited to Correia's binary/online work and Uyar's all-rank-five claim, missing Petkov's Lean/LRAT proof covering non-3-connected rank-five matroids and rank-5, 6 and 7 2-sums, and missing the companion Correia preprint delimiting the parallel-class case. This is a literature-status and attribution issue only; the record's theorems and its independent Theorem 6 reduction are unaffected.

## Evidence

- `problems/binary-rota-basis-ranks-four-five/README.md:20` — 'Binary rank five is claimed by T. Correia (Zenodo 10.5281/zenodo.24865975, 2026, the online form over F_2^5, which gives R_2'(4)) and by A. Uyar (Zenodo 10.5281/zenodo.25128724, 2026, every matroid of rank five); Theorem 6 is a reduction independent of both.' Petkov and the second Correia preprint are absent.
- `problems/binary-rota-basis-ranks-four-five/README.md:69` — Credits list T. Y. Chow and A. Uyar among read sources, with Uyar described as claiming every matroid of rank five; Petkov is not listed.
- `https://hexagonmath.org/2612.01721` and `https://hexagonmath.org/pdf/2612.01721v1` — Samuil Petkov, 'Rota's Basis Conjecture for Two-Sums of Rank at Most Four Matroids and All Rank-Five Matroids Without Three-Connected Simplification', hexagon:2612.01721v1; manuscript 'Date: 11 December 2026'; page metadata article:published_time 2026-12-13T16:30:49Z. Abstract items (iii) and (iv): all 2-sums of rank <=4 matroids in ranks 5, 6, 7 via Lean 4.27 plus zero-symmetry-breaking pure-RUP LRAT refutations; every rank-five matroid (finite or infinite, simple or non-simple) whose simplification is not 3-connected, proving in Lean 4.27 that restricting to the union of the five bases preserves non-3-connectivity and combining with finite Seymour/Oxley 2-sum decomposition.
- `https://doi.org/10.5281/zenodo.24866983` — resolves to Zenodo record 24866984: Tomás Correia, 'Five transversal bases in rank five with at most eight nonloop parallel classes, via universal fifth-row completion', publication date 2026-12-05; Petkov's bibliography lists it beside 10.5281/zenodo.24865974 (which redirects to the already-cited record 24865975).
- `https://doi.org/10.5281/zenodo.24865975` — Tomás Correia, 'Five sequential bases of F_2^5 admit irrevocable row assignments with five basis columns', publication date 2026-12-05, matching the record's existing Correia citation.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/binary-rota-basis-ranks-four-five/README.md" | nl -ba | sed -n '20p;69p'; curl -sL https://hexagonmath.org/2612.01721 | grep -oE '<meta property="article:published_time" content="[^"]+"|"citation_title" content="[^"]+"'; curl -sL https://hexagonmath.org/pdf/2612.01721v1 | pdftotext - - | grep -E 'Date: 11 December 2026|in ranks 5, 6, 7|whose simplification is not|Lean 4\.27' | head -12; curl -sL 'https://zenodo.org/api/records/24866984' | jq -r '.metadata.title, .metadata.publication_date, .metadata.creators[0].name, .metadata.doi'; curl -sIL 'https://doi.org/10.5281/zenodo.24866983' | grep -i '^location'; curl -sIL 'https://doi.org/10.5281/zenodo.24865974' | grep -i '^location'

## Expected vs actual

| | |
|---|---|
| **Expected** | README.md:20 and :69 should cite Petkov's Hexagon preprint hexagon:2612.01721v1 (manuscript 11 December 2026, published 13 December 2026) with its scope: all 2-sums of rank <=4 matroids in ranks 5-7 and all rank-five matroids whose simplification is not 3-connected, reducing rank five to 3-connected simple girth-3 matroids. The status should also cite Correia's companion 5 December 2026 preprint on at most eight nonloop parallel classes and keep the scope distinction from Uyar's all-rank-five claim and from the record's independent Theorem 6 reduction. |
| **Actual** | README.md:20 names only Correia 10.5281/zenodo.24865975 and Uyar 10.5281/zenodo.25128724; README.md:69 credits only Uyar. Petkov and the companion Correia preprint are omitted, so the December 2026 status is incomplete. |

## Proposed fix

Add Petkov's Hexagon preprint and its verified scope to problems/binary-rota-basis-ranks-four-five/README.md:20 and the credits at line 69, stating explicitly that it does not settle all rank-five matroids and that Theorem 6's reduction remains independent. Add Correia's companion preprint 10.5281/zenodo.24866983 beside 10.5281/zenodo.24865975 and update reference/citation data if generated. Do not change Theorem 6 or the record's own claims.

## Acceptance criteria

- [ ] README.md:20 and :69 cite Petkov's hexagon:2612.01721v1 (11 December 2026 manuscript, 13 December 2026 publication) and summarize its scope accurately.
- [ ] The status distinguishes Petkov's partial result from Uyar's all-rank-five claim and from the record's independent Theorem 6 reduction.
- [ ] Correia's 5 December 2026 companion preprint 10.5281/zenodo.24866983 is cited beside 10.5281/zenodo.24865975.
- [ ] The record's theorems, existing credits and Theorem 6 statement remain otherwise unchanged.
