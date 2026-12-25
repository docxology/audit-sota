---
id: ISSUE-015
title: "Fix synthetic PDF CreationDate/ModDate timestamps (139 notes dated 2025 and 6 guides)"
severity: minor
priority: P3
category: metadata
labels: ["metadata", "documentation"]
confidence: high
submit_ready: true
affected: ["all 50 research notes dated 2026-12-04 and all 89 notes dated 2026-12-11 (139 notes)", "all 45 research notes dated 2026-11-27", "6 guides: balanced-nyman-positive-gain, exact-query-unbalance-five, harmonic-interval-region, harmonic-interval-second-floor, quadratic-line-coprime-mappings, tree-path-covers"]
source_finding_ids: ["SE-11"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-04"]
---

## Summary

PDF metadata timestamps do not track release dates. 139 of 202 research notes (the 50 dated 4 December and 89 dated 11 December) and 6 guide PDFs carry CreationDate=ModDate 'Mon Nov 24 08:00:00 2025 PST', a year before the catalogue existed and before the repository was created on 2 December 2026. The 45 notes dated 27 November carry the fixed timestamp 'Thu Nov 26 16:00:00 2026 PST'; only the 18 notes dated 23 December have varied real-looking timestamps (22-23 December 2026).

## Impact

PDF metadata contradicts release history and exposes non-reproducible build artifacts. Readers and archivists checking a note's provenance see dates before the project existed.

## Evidence

- `pdfinfo over problems/*/<id>.pdf (202 notes)` — 139 CreationDate=ModDate 'Mon Nov 24 08:00:00 2025 PST'; 45 CreationDate=ModDate 'Thu Nov 26 16:00:00 2026 PST'; 18 with varied 22-23 December 2026 timestamps. All 202 have CreationDate equal ModDate.
- `grouping by record date` — 2026-11-27: 45/45 = 2026-11-26 16:00:00; 2026-12-04: 50/50 = 2025-11-24 08:00:00; 2026-12-11: 89/89 = 2025-11-24 08:00:00; 2026-12-23: 18/18 real timestamps.
- `pdfinfo over problems/*/GUIDE.pdf` — 6 guides carry CreationDate=ModDate 'Mon Nov 24 08:00:00 2025 PST'.
- `git history` — Repository history starts 2026-12-02; 2025-11-24 predates publication by over a year.

## Reproduction

cd /Volumes/GitVault/Local/tmp/sota-live && for f in problems/*/*.pdf; do pdfinfo "$f" | egrep 'CreationDate|ModDate'; done | sort | uniq -c; group by record date.

## Expected vs actual

| | |
|---|---|
| **Expected** | PDF CreationDate/ModDate are omitted or generated reproducibly from the release/build commit timestamp; no PDF carries a fixed date from 2025 or a fixed 16:00:00 timestamp conflicting with release history. |
| **Actual** | 184/202 research notes have fixed synthetic timestamps (139 in 2025, 45 at 16:00:00), and 6 guides share the 2025 date. |

## Proposed fix

Rebuild PDFs with SOURCE_DATE_EPOCH/FORCE_SOURCE_DATE tied to the documented release date or commit, or strip CreationDate/ModDate consistently; dates, if present, must match the retained release chronology (for the 45 notes dated 27 Nov 2026, use 26-27 Nov 2026 only if ISSUE-016 retains that date, not a forced 2 Dec date) and fall in the relevant release window; add a reproducibility check preventing regressions.

## Acceptance criteria

- [ ] pdfinfo shows either no CreationDate/ModDate or dates consistent with the documented release chronology/build for all notes and guides.
- [ ] No PDF carries the unexplained 2025-11-24 placeholder or the fixed 2026-11-26 16:00:00 placeholder; any fixed timestamp is documented as derived from SOURCE_DATE_EPOCH.
- [ ] A reproducibility check detects future timestamp regressions.

## Notes / uncertainty

Corrects prior SE-11 wording: the 45 notes dated 27 November carry 'Thu Nov 26 16:00:00 2026 PST', not 2025. Fresh pdfinfo confirms 139 2025-dated notes and 6 2025-dated guides. All 202 note CreationDate values equal ModDate. No falsification is alleged. Red-team RT-SITE-OSINT-05 harmonized fixed note-PDF timestamps to low severity.
