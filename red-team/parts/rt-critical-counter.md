# Red-team: critical-review + counterintelligence (33 findings)

## BLUF

All 33 assigned findings were re-probed against the fresh clone (HEAD `fa9259a`) and the live/snapshot evidence. **21 CONFIRMED, 11 CORRECTED, 1 DUPLICATE (CT-01), 0 REFUTED.** The core transparency findings hold: the pinned Lean run is not green, the site's "builds every project" claim overstates the mechanism, the 21 Dec release was withdrawn and its README row removed, the 23 Dec "+18" includes re-releases, and several republished READMEs dropped "ours" caveats. Corrections are mostly count/wording errors; the largest substantive correction is **CT-06's arithmetic** (9 re-releases / 9 net new, not 8 / 10) and **CT-11's "no data-handling statement"** (one exists in `visits.js`).

## Top errors / corrections

1. **CR-01 (RT-CRIT-01):** "13 of 210 built" contradicts its own timeout evidence. The log says 13 *selected*; jobs show **12 direct builds + 1 cancelled**, plus 197 reused.
2. **CT-06 (RT-CRIT-03):** "+18" is **9 new + 9 re-releases** (5 restorations, 3 consolidations covering 7, 1 restructured), so net new is **9**, not 10. Distinct IDs ever published = **210**, not 215 (the 5 restored IDs were double-counted).
3. **CT-11 (RT-CRIT-06):** A data-handling statement **does exist** in `visits.js:106-112` (Google Forms disclosure, 30-day logs); `contact.js` exists live (HTTP 200) though not captured. "No data-handling statement" is false.
4. **CR-04 / CT-03 (RT-CRIT-02):** The README row was deleted and the current site has four releases, but **no pre-withdrawal site capture exists**; "erased from both public release surfaces" overstates the site evidence. CR-04 severity lowered high→medium.
5. **CR-14 / CR-18 (RT-CRIT-04):** 13 records say "we did not find", but only **7** carry a 24/26 Nov search date; 6 are undated.
6. **CT-05 (RT-CRIT-07):** The old priority claim is preserved in public git history and the new README cites Schubr's stronger prior bound; "without a public record" overstates. Three of the four other restorations changed title; harmonic-interval kept its title.
7. **CR-18 (RT-CRIT-05):** "70 READMEs 'cited, not read'" is wrong: **47** exact (55 with "not read" + "cited"; 79 occurrences). arXiv sample: 10/10 re-sampled 200; prior evidence itself said 36/36 not 30/30.
8. **CT-10 / CT-12 (RT-CRIT-08/09):** "0 PRs/issues ever" only establishes zero *open* items; invitation offers private contact and "your own results" but does not explicitly invite unpublished work.

## Non-CONFIRMED claims

| ID | Verdict | Correction |
|---|---|---|
| CR-01 | CORRECTED | 13 selected → 12 built, 197 reused, 1 cancelled |
| CR-04 | CORRECTED | Site erasure unproven; 13→9 mapping and caveat loss confirmed |
| CR-12 | CORRECTED | Counts 76/8/68 confirmed; borcea caveat was in `lean/README.md` |
| CR-13 | CORRECTED | Counts confirmed; "no result independently checked" unverifiable, restate as no visible review |
| CR-14 | CORRECTED | 13 phrases, only 7 dated; no protocol |
| CR-18 | CORRECTED | 47 not 70 "cited, not read"; 7 of 13 dated; 10/10 arXiv sample |
| CT-01 | DUPLICATE | Same claim as CR-01; canonical CR-01 |
| CT-05 | CORRECTED | Public git history retains old claim; 3 of 4 other titles changed |
| CT-06 | CORRECTED | 9 re-releases, 9 net new, 210 distinct IDs |
| CT-10 | CORRECTED | "0 PRs/issues ever" only established as zero open |
| CT-11 | CORRECTED | Privacy panel discloses Google Forms data handling |
| CT-12 | CORRECTED | Page does not explicitly invite unpublished work |

## Notable confirmations

- **CR-02:** Run `50964215943` on `e18ec6c` is green with the build job skipped (`count=0`).
- **CR-03:** 23 Dec sequence: lint failure (3× 100-char errors), two cancelled repair runs, pinned run cancelled.
- **CT-02:** Run 15 group 1 ran `02:38:52→08:28:57Z` (350m05s); run 14 group 1 ~350m; run 12 group 1 exit 143 runner shutdown; `exact-query-all-gaps` among 23 Dec additions.
- **CT-05 core:** `b520eda` "We settle the case of degree four…" replaced at HEAD with "We give an independent Lean proof…" citing Schubr Thm 1.3.
- **CT-13:** `casas-alvero-support-f1` summary has `abc\ne0` where README has `a,b,c\ne0`; equivalent over a field, single instance.
- **CR-08:** Live headers for both origins lack CSP/XFO/Permissions-Policy and share an ETag.
- **CR-10:** PDF metadata counts exact (139/45/10/8); all 202 author "SOTA PROJECT".
- **CR-16:** 210/210 Lake roots pin `v4.33.1` and Mathlib `0df444a…`; local elan lacks that toolchain.
- **CR-18 Lean counts:** 0 sorry, 0 axiom decls, 0 code `native_decide` (44 doc-comment mentions), 583 `decide +kernel`, 230 `#print axioms`.
- **CT-14:** Exact 10 AI-crawler disallows and opt-in/ads-denied analytics.
- **CT-09/CT-15:** Domain/repo dates confirmed; bounded-null no-coordinated-deception assessment stands.

## Method / evidence

- Fresh clone `/Volumes/GitVault/Local/tmp/sota-live` (clean, HEAD `fa9259a`): git tree/diff forensics (`ls-tree`, `show`, `diff`, per-commit ID sets), grep/find counts over 202 records and 4,232 Lean files, Python metadata scans of 210 manifests and 404 PDFs.
- Private audit snapshots: `sources/github/*`, `sources/site/*`, `red-team/live/*`.
- Live probes: `curl -sI` both site origins and `security.txt`; 10 arXiv HEAD checks; `contact.js` HEAD.
- No target repo/site writes; scratch files in `/tmp`.

## Limitations

- GitHub API rate-limited; repo metadata from authenticated snapshots.
- No pre-withdrawal site archive; site "erasure" remains inferential.
- arXiv sample was 10 IDs, not the prior full list (30 vs 36 unresolved).
- Intent/risk assessments (CT-12, CT-15) are analytic.
- No independent Lean rebuild or mathematical correctness check.
