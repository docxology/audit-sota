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

PDF metadata timestamps do not track release dates. 139 of 202 research notes (the 50 dated 4 December and 89 dated 11 December) and 6 guide PDFs carry CreationDate 'Mon Nov 24 08:00:00 2025 PST' (the guides have no ModDate field), a year before the catalogue existed and before the repository was created on 2 December 2026. The 45 notes dated 27 November carry the fixed timestamp 'Thu Nov 26 16:00:00 2026 PST'; only the 18 notes dated 23 December have varied real-looking timestamps (22-23 December 2026).

## Impact

PDF metadata contradicts release history and exposes non-reproducible build artifacts. Readers and archivists checking a note's provenance see dates before the project existed.

## Evidence

- `pdfinfo over problems/*/<id>.pdf (202 notes)` — 139 CreationDate=ModDate 'Mon Nov 24 08:00:00 2025 PST'; 45 CreationDate=ModDate 'Thu Nov 26 16:00:00 2026 PST'; 18 with varied 22-23 December 2026 timestamps. All 202 notes have CreationDate equal ModDate.
- `grouping by record date` — 2026-11-27: 45/45 = 2026-11-26 16:00:00; 2026-12-04: 50/50 = 2025-11-24 08:00:00; 2026-12-11: 89/89 = 2025-11-24 08:00:00; 2026-12-23: 18/18 real timestamps.
- `pdfinfo over problems/*/GUIDE.pdf` — 6 guides carry CreationDate 'Mon Nov 24 08:00:00 2025 PST'; none of the 202 guides has a ModDate field.
- `git history` — Repository history starts 2026-12-02; 2025-11-24 predates publication by over a year.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
for f in problems/*/*.pdf; do
  case "$f" in */GUIDE.pdf) k=guide;; *) k=note;; esac
  printf '%s\t' "$k"
  pdfinfo "$f" | grep -E 'CreationDate|ModDate' | tr '\n' ' '
  echo
done | sort | uniq -c
```

Group the notes by release date (publication log in README.md or record dates) to compare the fixed timestamps with the 27 November, 4 December, 11 December and 23 December 2026 waves.

## Expected vs actual

| | |
|---|---|
| **Expected** | PDF CreationDate/ModDate are omitted or generated reproducibly from the release/build commit timestamp; no PDF carries a fixed date from 2025 or a fixed 16:00:00 timestamp conflicting with release history. |
| **Actual** | 184/202 research notes have fixed synthetic timestamps (139 in 2025, 45 at 16:00:00), and 6 guides share the 2025 date. |

## Proposed fix

Rebuild PDFs with SOURCE_DATE_EPOCH/FORCE_SOURCE_DATE tied to the documented release date or commit, or strip CreationDate/ModDate consistently; dates, if present, must match the retained release chronology (for the 45 notes dated 27 Nov 2026, use 26-27 Nov 2026 only if the release chronology retains that date, not a forced 2 Dec date) and fall in the relevant release window; add a reproducibility check preventing regressions.

## Acceptance criteria

- [ ] pdfinfo shows either no CreationDate/ModDate or dates consistent with the documented release chronology/build for all notes and guides.
- [ ] No PDF carries the unexplained 2025-11-24 placeholder or the fixed 2026-11-26 16:00:00 placeholder; any fixed timestamp is documented as derived from SOURCE_DATE_EPOCH.
- [ ] A reproducibility check detects future timestamp regressions.

## Notes / uncertainty

Correction to an earlier reading: the 45 notes dated 27 November carry 'Thu Nov 26 16:00:00 2026 PST', not 2025. Fresh pdfinfo confirms 139 2025-dated notes and 6 2025-dated guides; guides carry CreationDate only. All 202 note CreationDate values equal ModDate. No falsification is alleged. Fixed note-PDF timestamps are low severity.
