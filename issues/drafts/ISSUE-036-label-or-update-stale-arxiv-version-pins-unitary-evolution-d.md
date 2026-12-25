---
id: ISSUE-036
title: "Label or update stale arXiv version pins (unitary-evolution-dilations v4; golomb v1)"
severity: minor
priority: P3
category: citations
labels: ["documentation", "citations"]
confidence: high
submit_ready: true
affected: ["problems/unitary-evolution-dilations/README.md:3", "problems/unitary-evolution-dilations/lean/README.md:27,45", "problems/golomb-ruler-distribution/README.md:3", "problems/golomb-ruler-distribution/lean/README.md:51", "https://arxiv.org/abs/2501.16314v4", "https://arxiv.org/abs/2501.16314v6", "https://arxiv.org/abs/2610.36207v1", "https://arxiv.org/abs/2610.36207v2", "problems/tridisc-tetrablock-least-size-three/README.md:20 (intentional v1; do not change)"]
source_finding_ids: ["CP-02"]
source_candidate_ids: ["FRESH-CITATIONS-05"]
---

## Summary

Three records have pinned arXiv versions older than the latest: unitary-evolution-dilations v4 (latest v6, 27 January 2026; v6 §7.2 is 'Partition systems' and the cited Problem 7.4 is absent), golomb-ruler-distribution v1 (latest v2; cited Conjecture 4.1 and Theorems 2.4/2.5 remain present), and the deliberate historical v1 reference in tridisc-tetrablock-least-size-three (do not change). The stale versions also occur in the corresponding lean/README.md notes (unitary lines 27 and 45; golomb line 51), which must be updated or qualified with the top-level README.

## Impact

Readers following the unitary-evolution-dilations link find a different section and no Problem 7.4, so the source citation is misleading; the golomb pin is minor drift.

## Evidence

- `fresh README scan + data/citation_cache.json latest_version` — stale pins: unitary-evolution-dilations v4 (latest v6), golomb-ruler-distribution v1 (latest v2), tridisc-tetrablock-least-size-three v1 (latest v3, deliberate); stale sites: unitary README:3, unitary lean/README.md:27,45, golomb README:3, golomb lean/README.md:51, tridisc README:20. Counts: 221 versioned arXiv URL mentions across record+lean READMEs (219 record; 212 unique record/id/version); 3 stale records.
- `problems/unitary-evolution-dilations/README.md:3` — '[Source paper, §7.2](https://arxiv.org/abs/2501.16314v4)'.
- `pdftotext of arXiv:2501.16314v4 and v6` — v4 §7.2 'Non-autonomous systems' contains 'Problem 7.4 (Dilation of evolution famlies)... Does there exist a unitary dilation...'; v6 §7.2 is 'Partition systems' and has 0 occurrences of Problem 7.4 / Dilation of evolution / Does there exist a unitary dilation.
- `problems/tridisc-tetrablock-least-size-three/README.md:20` — Explicitly discusses version 1 and explains versions 2 and 3 differences.
- `pdftotext of arXiv:2610.36207v1 and v2` — Both contain Conjecture 4.1 and Theorems 2.4/2.5; v2 is a minor revision.

## Reproduction

Query arXiv API for id_list=2501.16314,2610.36207,1712.05707; download 2501.16314 v4 and v6 and grep for 'Problem 7.4' / 'Non-autonomous systems' / 'Partition systems'.

## Expected vs actual

| | |
|---|---|
| **Expected** | Citations point to the latest arXiv version when the cited statement is there, or explicitly note that an older version is cited for a statement that moved/was removed; version-specific locators match that version. |
| **Actual** | unitary-evolution-dilations cites v4 §7.2 for a problem no longer present in v6 with §7.2 now a different section; golomb-ruler-distribution pins v1 where v2 retains the statement. |

## Proposed fix

For unitary-evolution-dilations, label README.md:3 and lean/README.md:27,45 as 'arXiv:2501.16314v4, §7.2 (Problem 7.4; removed in v6)' or move to the current source. For golomb-ruler-distribution update README.md:3 and lean/README.md:51 to v2 after confirming the quoted constants are unchanged. Do not change the intentional tridisc v1 reference.

## Acceptance criteria

- [ ] No record or lean README cites an older arXiv version without saying so, or stale pins are updated to versions containing the cited statement.
- [ ] The tridisc historical v1 reference remains intact.

## Notes / uncertainty

Confirms prior CP-02 with the correction that tridisc's v1 pin is deliberate and that lean/README.md copies are also stale. Only unitary-evolution-dilations shows material content/section drift; golomb's v1->v2 change does not affect the cited conjecture. The '226' denominator is not reproducible; use the stated count/method.
