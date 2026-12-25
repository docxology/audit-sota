# Adversarial review — `verify` (20 issues)

Fresh-clone HEAD: `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (`/Volumes/GitVault/Local/tmp/sota-live`).
Every assigned draft was re-probed against the clone, `sources/github` logs/jobs, live badge, and site capture.

Coverage: **20 assigned · 20 reviewed · 19 confirmed · 1 corrected · 0 refuted/hold/merge**

| Issue | Verdict | Conf. | Final | One-line outcome |
|---|---|---|---|---|
| ISSUE-005 | CONFIRMED | high | approve | HEAD/run 15: 13 selected, 12 built (groups 2-5), 197 reused; group 1 cancelled at 350 min after BasePackG5 (5096 s), BaseH4 never completed; README kernel/every-statement claims unqualified. |
| ISSUE-006 | CONFIRMED | high | approve | Live badge `Lean checked - failing`; HEAD run cancelled; e18ec6c success plan-only (build skipped); last substantive success e7d8a14 (197 results); About:56 says “builds every project”. |
| ISSUE-007 | CONFIRMED | high | approve | main `protected=false`; no publish gate; dc2042a has `skip-checks: true` and only a workflow_dispatch run; 3 of 4 release rows land on cancelled/failed runs. |
| ISSUE-008 | CONFIRMED | high | approve | Checker flags false; scan clean (0 code sorry/axiom/native_decide/ofReduceBool/unsafe; 44 raw native_decide in comments; 230 `#print axioms` in 68 files); single 9-decl `run_cmd`. |
| ISSUE-013 | CONFIRMED | high | approve | 44 root + 13 nested READMEs = 57 without `cache get`; headings 18/8/18; papers.js 44/158 of 202; token-sliding-distances contradicts root example. |
| ISSUE-020 | CONFIRMED | high | approve | Cache flags false but manual `lake exe cache get`; log 637-638 shows 8,690 files; Mathlib Requests.lean:445-464 downloads by source-derived hash and renames without digest check. |
| ISSUE-021 | CONFIRMED | high | approve | `pull_request` triggers untrusted Lean/lake on hosted runners; read-only perms, GH_TOKEN in plan shell; up to five 300/350-min jobs; same-repo PR can edit workflow. |
| ISSUE-026 | CONFIRMED | high | approve | README:61 every-numbered claim; row 67 labels Conway conjecture Theorem 1 -> `def Statement` at :55; real Theorem 1 (a)-(c) at rows 68-70 / README:36 / PDF line 54. |
| ISSUE-027 | CONFIRMED | high | approve | Circulant `Statement` existential over r (main proof returns 2); Extras:58 has level 2. BorderedHorn existential (main proof returns 1); Main:17 has level 1. READMEs display fixed levels. |
| ISSUE-028 | CONFIRMED | high | approve | All six records verified: main Statement types omit explicit witnesses/distinctness/uniqueness/crossing equality; stronger declarations exist in each project. All cited lines match. |
| ISSUE-030 | CONFIRMED | high | approve | Inventory hashes only `problems/`; base accepted wholesale; e18ec6c success run was plan-only; fa9259a reused 197 from that base. Protocol version absent from key. |
| ISSUE-031 | CONFIRMED | high | approve | Single concurrency group, cancel-in-progress false; run 15 created 21:06:59Z, plan started 02:38:30Z (5h31m), four seconds after run 14 group 1 ended; total >11h. |
| ISSUE-040 | CONFIRMED | high | approve | 210 roots, exactly G1Odd and G1Window lack README; shared lean/README.md exists; 13 other multi-root roots have READMEs; repro works (find 0.8.0). |
| ISSUE-041 | CONFIRMED | high | approve | README links target smaller_than_algorithm/obstruction_and_bypass/measuredInterval_iff; headline declarations at Minimum:264/273, Direct:194, IntervalMeasured:139/145 (Closure:39/78). |
| ISSUE-044 | CONFIRMED | high | approve | 25 lakefiles tag `v4.33.1` (24 TOML + isoholonomic lakefile.lean:12); 185 lakefiles and all 210 manifests use 0df444a. All line refs match. |
| ISSUE-053 | **CORRECTED** | high | **revise** | 45/202 no Statement.lean and 2 G1 READMEs confirmed, but “165 have at least one” is wrong (157 records / 192 files), repro `find -path '*/lean/Statement.lean'` returns 0, and the 6-file literature list is not reproducible (13 lack literature/outside; 5 lack cited/arXiv). Overlaps ISSUE-040. |
| ISSUE-054 | CONFIRMED | high | approve | 282 longLine in 74 files; 444 linter-false in 121; 442 maxHeartbeats in 134; 10 files ≥20M (BaseH4 40M); 208 TOML lakefiles set weak.linter, 2 leanfiles omit. |
| ISSUE-056 | CONFIRMED | high | approve | Recovery queries only `status=failure` and requires conclusion failure; run 14 cancelled with groups 2-5 success; history analysis notes 7 projects rebuilt (inference as labeled). |
| ISSUE-057 | CONFIRMED | medium | approve | Static scan: 10 lean_lib targets in 9 lakefiles lack root modules; line refs match; defaultTargets are other existing libraries. Target-mode behavior from candidate's Lake 4.35 repro, not re-run. |
| ISSUE-058 | CONFIRMED | high | approve | Stale G1 paths at workflow 232-242, 289-290; exact-string timeout at 221; e18ec6c deleted both old bundles; both absent now; G1Window is current root. |

## Blockers / required revisions

### ISSUE-053 (CORRECTED — revise before any submission; already `submit_ready: false`)
1. **Wrong count:** “45 records with no Statement.lean; 165 have at least one” — there are 202 records, so 157 records have at least one (192 `Statement.lean` files). Fix Summary/Evidence/affected.
2. **Broken reproduction:** `find problems -path '*/lean/Statement.lean' | wc -l` returns **0** (files are nested deeper). Use `find problems -name 'Statement.lean' | wc -l` → 192 plus a record-level scan → 45 missing.
3. **Non-reproducible literature list:** stated grep yields 16 files case-sensitively, **13** case-insensitive for `literature|outside`, and **5** for `literature|outside|cited|arxiv`. The named six include exact-query-all-gaps, qubit-mub-blocks and spider-path-covers, which cite arXiv; harmonic-valence-quadratic-pencils and pair-mortality-rational-parameters are omitted. Replace with the actual grep results or name the exact selection criterion.
4. **Overlap:** G1Odd/G1Window missing local README duplicates ISSUE-040; cross-reference it and keep ISSUE-053 focused on Statement.lean/literature notes.

## Overlap / dedupe assessment (no merges required)
- CI cluster 005/006/007/008/020/030/031/056/058: distinct root causes (timeout, status/badge, release gate, missing gate, cache trust, reuse key, concurrency, cancelled-run recovery, stale paths); cross-links are present or appropriate.
- Statement cluster 026/027/028/053: distinct (Conway row; fixed-level; witnesses/uniqueness; convention/literature). Thrackle appears in 026 and 053 at different levels.
- 040/053: real overlap in the G1 README item only — link/dedupe on revision.
- 044/054: both lakefile/linter metadata; distinct pinning vs suppression.
- 021/008/020: security hardening themes; distinct trust boundaries.

## Cross-cutting probes that support the table
- `README.md` build recipe lines 466-471 (`lake exe cache get` then `lake build`), line 460 incremental wording.
- `sources/github/branches.json` main `protected: false`.
- `red-team/live/badge.svg:2` `<title>Lean checked - failing</title>`.
- `sources/github/workflow_runs.json` run history and `sources/github/jobs/{50964215943,50927171072,51434650475,51438228280}.json`.
- `sources/github/logs/run-51438228280.log` lines 144, 309-310, 459-462, 637-638, 2639, 2667-2669, 2690.
- Fresh-clone scans: 210 Lake roots, 202 record READMEs, 210 manifests, 68 files with `#print axioms`, 282/74 and 444/121 linter suppressions, 442/134 heartbeats, 25 lakefiles with `v4.33.1`.

No PII, secrets, or intent accusations were found in the assigned drafts. No material omitted defect was identified beyond the ISSUE-053 corrections.
