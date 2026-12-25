# Fresh ops/governance candidate issues — SOTA RESEARCH catalogue

**Area:** ops-governance (repo operations, governance, security, release/versioning, reproducibility, transparency)
**Target:** `continuable-intelligence/continuable-intelligence-mathematical-results` at fresh clone HEAD `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` and `sotaresearch.org`
**Date:** 2026-12-25 UTC · **No GitHub writes performed**

## BLUF

The technical verification machinery is real and largely sound, but the public *governance* surface is thin. The highest-value concrete issues are: no license/terms; a withdrawn release erased from both public logs; an unverified project (`ExactGapFamilyTwo`) that keeps CI red/cancelled; an unsupported "independent audit" claim in 194/202 guides; an unsubstantiated "autonomous" claim with no method or oversight disclosure; and a site whose generator and data schema are not public. Community/security files (SECURITY.md, templates, CONTRIBUTING) are absent while both README and site invite public issues. No supply-chain exploit was found: actions are SHA-pinned, permissions are read-only, and build jobs have no secrets; `pull_request` builds run untrusted Lean without tokens.

**Candidate count:** 16 (4 major, 9 medium, 3 minor). All have fresh evidence; `submit_ready` is true for all, with one site-only generator item conditional on maintainer intent.

## Candidate table

| ID | Severity | Scope | Issue | Key evidence |
|---|---|---|---|---|
| FRESH-OPS-GOV-01 | major | repo+site | Add license/reuse terms | no LICENSE; `repo.json license=null`; `/terms` 404 |
| FRESH-OPS-GOV-02 | major | repo+site | Restore 21 Dec withdrawal + errata | README diff `b520eda..e18ec6c` deletes `| 21 December 2026 | 13 | 197 |`; site log omits it |
| FRESH-OPS-GOV-03 | medium | repo+site | Correct "18 results" to 9 new + 9 re-releases | tree diff vs `e18ec6c`: 18 new dirs, 9 correspond to withdrawn entries |
| FRESH-OPS-GOV-04 | major | repo | Make ExactGapFamilyTwo CI complete/green | run `51438228280` cancelled; BaseH4 started 04:13Z, canceled 08:28Z at 350-min timeout; badge "failing" |
| FRESH-OPS-GOV-05 | medium | site | Correct "builds every project" + badge wording | `about.html:56`; workflow is changed-only/reuse; 197/210 reused |
| FRESH-OPS-GOV-06 | major | repo | Publish audit evidence or qualify claim | fresh pdftotext: 194/202 guides say "independent audit"; only 45 have SHA-256 detail; no audit artifact |
| FRESH-OPS-GOV-07 | medium | repo+site | Disclose method/model/oversight; dropped "reviewed" | README:16; About:35; `dc2042a` "assembled and reviewed" removed at `99d5fe0` |
| FRESH-OPS-GOV-08 | medium | repo | Add SECURITY.md, issue templates, CONTRIBUTING | `.github` has only `workflows/lean.yml`; issues enabled, 0 templates; security.txt 404 |
| FRESH-OPS-GOV-09 | medium | repo | Add tags/Releases/CITATION.cff | `git tag -l` empty; tags/releases JSON `[]`; no CITATION.cff |
| FRESH-OPS-GOV-10 | medium | site | Publish site generator/schema | `results.js:1`, `papers.js:1` name `build-catalogue.cjs`; no script/package.json in repo |
| FRESH-OPS-GOV-11 | medium | site | Non-endorsement/removal notice for 169 names | invitation.html:35-43; no notice or removal path |
| FRESH-OPS-GOV-12 | medium | site | Standalone privacy/terms, controller, retention, MX | `/privacy`, `/terms` 404; modal lacks controller/contact retention; no MX |
| FRESH-OPS-GOV-13 | medium | repo | Protect main + signed commits | branch `protected=false`; API 404; 15/15 unsigned commits; 1 contributor |
| FRESH-OPS-GOV-14 | minor | repo | Canonical site link + repo metadata | README:18 links `sotaresearch-org.web.app`; homepage null; topics [] |
| FRESH-OPS-GOV-15 | minor | repo | Automated link/citation check | only Lean workflow; 202 internal links currently resolve |
| FRESH-OPS-GOV-16 | minor | repo | Pin README verify commands to commit | README:464-469 lacks `git checkout --detach`; About has it |

## Notable confirmations

- **Fresh audit-phrase counts match the prior audit**: 194/202 `GUIDE.pdf` mention `independent audit`; 45/202 also contain `SHA-256`; 8 lack the phrase: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`. `problems/affine-recovery-gap/GUIDE.pdf` has the detailed footnote; `tetrablock-parrott-four-by-four` and `lieb-thirring-sum-three` do not.
- **Release history**: `e18ec6c` is explicitly "Withdraw the publication of 21 December 2026"; the 21 Dec row exists at `b520eda` and is deleted by `e18ec6c` from README. The site's About release list mirrors the four-row post-withdrawal log.
- **18 entries since withdrawal**: exactly 18 problem dirs added between `e18ec6c` and `fa9259a`; 9 are genuinely new fields/results and 9 restore/consolidate the 13 withdrawn entries. The catalogue total (202) is correct.
- **CI**: all 15 commits unsigned; run 15 `51438228280` is cancelled. Log shows `ExactGapFamilyTwo.BasePackG5` completed at 04:13Z after ~87 min, then `Building ExactGapFamilyTwo.BaseH4` until cancellation at 08:28:53Z. Group 1 job ran 02:38:52–08:28:57Z.
- **Workflow security**: action pins by full SHA (`actions/checkout@11bd...`, `leanprover/lean-action@38fb...`), `permissions: contents: read, actions: read`, `persist-credentials: false`; `GH_TOKEN` is only in the trusted `plan` step, not build jobs; build runs untrusted PR Lean with no secrets. No concrete supply-chain issue; only Node 20 deprecation warnings on `actions/checkout` v4.2.2 in the log.
- **All 202 README internal problem links resolve**; five external URLs plus author list are the only other README links.
- **Site 404s** confirmed live for `/privacy`, `/privacy.html`, `/terms`, `/terms.html`, `/LICENSE`, `/.well-known/security.txt`; legacy `https://sotaresearch-org.web.app/catalogue.html` returns 200 without redirect.

## Method / evidence

- Fresh clone at `/Volumes/GitVault/Local/tmp/sota-live` (HEAD `fa9259a`, clean, 15 commits); git object inspection (`show`, `diff`, `ls-tree`, `log --format=%G?`, `tag -l`).
- `sources/github/*` snapshots and `red-team/live/*` for metadata, branches, tags, releases, issues, contributors, runs, jobs, logs, badge.
- `sources/site/*` captured pages/assets and `network.txt`; live curl probes for policy paths and legacy domain.
- Fresh `pdftotext` scan of all 202 `problems/*/GUIDE.pdf` with whitespace normalization for the audit claim and SHA-256 footnote.
- GitHub API rate-limited at baseline; state was verified from the authenticated snapshot and live baseline copies.

## Limitations

- Tags/releases/issues/branch-protection could not be re-queried live due to API rate limiting (403); 2026-12-25T01:34Z snapshots were used. `git tag -l` and branch status in the fresh clone corroborate.
- No Lean builds were run locally; coverage claims rely on CI receipts/logs.
- The site generator may exist privately; FRESH-OPS-GOV-10 is conditional on non-disclosure.
- Legal items (privacy/terms/license) are framed as disclosure gaps and maintainer decisions, not legal findings.
