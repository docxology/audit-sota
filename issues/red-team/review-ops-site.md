# Adversarial review — ops-site (19 issues)

Reviewer: `ops-site` · Evidence: fresh clone at `fa9259a`, live `sotaresearch.org` / `sotaresearch-org.web.app`, archived site/GitHub snapshots, and `red-team/` canonical probes. No live GitHub writes.

| Issue | Verdict | Confidence | Final | Key result |
|---|---|---|---|---|
| ISSUE-001 | CONFIRMED | high | approve | 195/45/150/7 guide claims reproduced; no audit artifact in tree/workflow; example PDFs verified |
| ISSUE-002 | CONFIRMED | high | approve | README line 16 / About lines 35-36 / commit 99d5fe0 confirmed; minor wording: og:title not a visible headline |
| ISSUE-003 | CONFIRMED | high | approve | No license anywhere, GitHub `license:null`, live `/terms` etc. 404; minor: tree has 404 PDFs, not 202 |
| ISSUE-014 | CORRECTED | high | revise | main unprotected, 15 unsigned commits; range `dc2042a..fa9259a` is 14 (15 total) |
| ISSUE-018 | CONFIRMED | high | approve | `.github` has only `workflows/lean.yml`; issues enabled; README/invitation invite reports; security.txt 404 |
| ISSUE-019 | CONFIRMED | high | approve | Both origins only send Referrer-Policy/HSTS/X-Content-Type-Options; no CSP/XFO/Permissions-Policy |
| ISSUE-022 | CORRECTED | high | revise | Non-endorsement gap real; severity must be minor/P3 per canonical SE-09 low |
| ISSUE-023 | CONFIRMED | high | approve | No standalone privacy/terms pages; JS modal facts and empty MX verified |
| ISSUE-024 | CONFIRMED | high | approve | Alias 200 with identical ETag/hashes and no redirect; README links alias; analytics inert |
| ISSUE-029 | CONFIRMED | high | approve | Generator/package/site source absent; assets at fa9259a; 18/202 `contribution` |
| ISSUE-045 | HOLD | high | hold | Both security.txt paths 404; submit_ready:false justified pending a monitored contact |
| ISSUE-046 | CORRECTED | high | revise | Bug real, but only 2 crossrefs are rendered in Compare; 2 others are in unrendered `contribution` |
| ISSUE-047 | CONFIRMED | high | approve | Canonical/social gaps confirmed on static pages; research page lacks `twitter:description` |
| ISSUE-048 | CONFIRMED | high | approve | `/favicon.ico` 404 HTML; `ring.svg` 200; only SVG icon declared |
| ISSUE-049 | CONFIRMED | high | approve | `a{text-decoration:none}`, accent vs body contrast 1.177/1.173:1; only hover underline |
| ISSUE-050 | CONFIRMED | high | approve | `jump()` focuses tabIndex=-1 column; `.cmp-column:focus{outline:none}` overrides global ring |
| ISSUE-051 | CONFIRMED | high | approve | Span passed to `copy()`; rapid double click leaves “Copied” stuck (simulation reproduced) |
| ISSUE-052 | CONFIRMED | high | approve | Live research page 1 h1 / 8 h3 / 0 h2; `Publication.panel` always emits h3 |
| ISSUE-055 | CONFIRMED | high | approve | Only Lean workflow; 202 README links resolve; 169 authors; 306 arXiv/DOI occurrences across 187 READMEs |

## Blockers / required fixes

1. **ISSUE-022 (severity):** change `medium`/`P2` to `minor`/`P3` per red-team correction RT-SITE-OSINT-05 and corrected SE-09 (medium→low). Content confirmed.
2. **ISSUE-046 (compare crossrefs):** correct “Four current cross-references” to **two** Compare-visible crossrefs (both in `g1-absolute-stability-interval` result). The other two stored crossrefs live in `g1-stability-and-zames-falb`'s `contribution` field, which `compare.js` does not render, so that compare URL does not reproduce. Update affected/reproduction/acceptance criteria accordingly.
3. **ISSUE-014 (count):** change `15 commits dc2042a..fa9259a` to `15 commits through fa9259a (14 after dc2042a)`.

## Non-blocking observations

- ISSUE-002: the string “Autonomous mathematical research” is `og:title` metadata, not a visible headline; replace “headlines” with “social title/metadata”.
- ISSUE-003: impact says “202 PDFs” but the tree has 404 PDFs (202 note + 202 GUIDE). Severity `major` is above red-team canonical medium for all five source findings; defensible under the schema’s legal-gap rule but should be justified or lowered.
- Several drafts cite internal curator temp IDs (`OPS-xx`, `SITE-xx`); map to final `ISSUE-xxx` IDs before posting.
- No duplicate requires a merge; overlaps are already cross-referenced: 003↔023, 018↔045, 024↔047, 049/050/052.
- No intent accusations, PII, or secrets found.

## Coverage

Assigned 19 · reviewed 19 · confirmed 15 · corrected 3 · refuted 0 · hold 1 · merge 0.
