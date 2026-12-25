# Private itemized issues — SOTA RESEARCH repository

**Status:** private drafts only — **nothing has been submitted to GitHub**.
Target: `continuable-intelligence/continuable-intelligence-mathematical-results` (open issues: 0 as of 2026-12-25).

Issues: **57** · severity: major=8, medium=21, minor=28 · submit-ready: 51 · held: 6 · merged: 1

All 58 drafts were independently red-teamed against fresh clone/site evidence; corrections applied: {'CONFIRMED': 41, 'HOLD': 2, 'CORRECTED': 14}. See `issues/red-team/README.md` and `ERRATA.md`.

Canonical guide-claim count: 195/202 mention independent audit; 45 detailed SHA-256+axiom footnote; 150 generic-only; 7 absent.

## How to use

1. Review `issues/issues.json` and drafts in `issues/drafts/`.
2. Independent review results: `issues/red-team/review-*.md`.
3. When explicitly approved: `python3 scripts/submit_issues.py --dry-run` then `--submit --confirm-submit --execute`. No live writes have been made.

## Issues by severity

### MAJOR (8)

| ID | Title | Category | Priority | Submit-ready | Review | Candidate(s) |
|---|---|---|---|---|---|---|
| [ISSUE-001](drafts/ISSUE-001-publish-the-independent-audit-evidence-or-qualify-the-audit.md) | Publish the independent-audit evidence or qualify the audit claim in the guides | verification | P0 | yes | CONFIRMED | FRESH-OPS-GOV-06 |
| [ISSUE-002](drafts/ISSUE-002-disclose-the-method-model-and-human-oversight-boundary-behin.md) | Disclose the method, model, and human-oversight boundary behind the autonomy claim | docs | P1 | yes | CONFIRMED | FRESH-OPS-GOV-07 |
| [ISSUE-003](drafts/ISSUE-003-add-a-license-and-state-reuse-terms-for-the-lean-code-papers.md) | Add a LICENSE and state reuse terms for the Lean code, papers, and catalogue data | governance | P1 | yes | CONFIRMED | FRESH-OPS-GOV-01 |
| [ISSUE-004](drafts/ISSUE-004-restore-the-withdrawn-21-december-release-and-distinguish-9.md) | Restore the withdrawn 21 December release and distinguish 9 new results from 9 re-released results | release-history | P1 | yes | CONFIRMED | FRESH-CATALOGUE-DOCS-01, FRESH-OPS-GOV-02, FRESH-OPS-GOV-03 |
| [ISSUE-005](drafts/ISSUE-005-exactgapfamilytwo-cannot-finish-in-the-hosted-lean-job-leavi.md) | ExactGapFamilyTwo cannot finish in the hosted Lean job, leaving one of 210 roots unbuilt and its README kernel-checked wording unqualified | verification | P1 | yes | CONFIRMED | FRESH-LEAN-CI-01, FRESH-OPS-GOV-04, FRESH-MATH-01 |
| [ISSUE-006](drafts/ISSUE-006-published-head-has-no-green-lean-run-the-live-badge-says-fai.md) | Published HEAD has no green Lean run, the live badge says failing, and the About page says the workflow builds every project | verification | P1 | yes | CONFIRMED | FRESH-LEAN-CI-02, FRESH-OPS-GOV-05 |
| [ISSUE-007](drafts/ISSUE-007-release-log-updates-are-not-gated-on-green-lean-verification.md) | Release-log updates are not gated on green Lean verification and main has no required status check | release-history | P2 | yes | CONFIRMED | FRESH-LEAN-CI-03 |
| [ISSUE-008](drafts/ISSUE-008-ci-has-no-axiom-sorry-or-native-decide-gate-and-no-independe.md) | CI has no axiom, sorry, or native_decide gate and no independent kernel re-check | verification | P2 | yes | CONFIRMED | FRESH-LEAN-CI-06 |

### MEDIUM (21)

| ID | Title | Category | Priority | Submit-ready | Review | Candidate(s) |
|---|---|---|---|---|---|---|
| [ISSUE-009](drafts/ISSUE-009-define-or-replace-the-placeholder-sota-project-author-name-a.md) | Define or replace the placeholder 'SOTA PROJECT' author name across citations, PDFs and metadata | attribution | P2 | no | HOLD | FRESH-CATALOGUE-DOCS-05, FRESH-CITATIONS-08, FRESH-SITE-FRONTEND-09 |
| [ISSUE-010](drafts/ISSUE-010-add-credited-coauthors-missing-from-record-readmes-and-regen.md) | Add credited coauthors missing from record READMEs and regenerate the 169-name author index | attribution | P2 | yes | CORRECTED | FRESH-CATALOGUE-DOCS-11, FRESH-CITATIONS-01 |
| [ISSUE-011](drafts/ISSUE-011-restore-dropped-ownership-precise-form-caveats-in-seven-re-p.md) | Restore dropped ownership/'precise form' caveats in seven re-published records | attribution | P2 | yes | CORRECTED | FRESH-CATALOGUE-DOCS-07 |
| [ISSUE-012](drafts/ISSUE-012-retain-the-precise-form-stated-by-us-hedge-in-68-catalogue-s.md) | Retain the 'precise form / stated by us' hedge in 68 catalogue summaries | attribution | P2 | yes | CORRECTED | FRESH-CATALOGUE-DOCS-08 |
| [ISSUE-013](drafts/ISSUE-013-fifty-seven-problem-lean-readmes-and-44-site-commands-omit-t.md) | Fifty-seven problem/Lean READMEs and 44 site commands omit the required `lake exe cache get` build step | docs | P2 | yes | CONFIRMED | FRESH-LEAN-CI-08, FRESH-CATALOGUE-DOCS-03 |
| [ISSUE-014](drafts/ISSUE-014-enable-branch-protection-and-signed-commits-for-main.md) | Enable branch protection and signed commits for main | governance | P2 | yes | CORRECTED | FRESH-OPS-GOV-13 |
| [ISSUE-016](drafts/ISSUE-016-27-november-2026-release-verification-date-predates-the-repo.md) | 27 November 2026 release/verification date predates the repository and its first workflow run | release-history | P2 | no | CORRECTED | FRESH-CATALOGUE-DOCS-02, FRESH-LEAN-CI-17 |
| [ISSUE-017](drafts/ISSUE-017-add-release-tags-github-releases-and-citation-cff-for-citabl.md) | Add release tags, GitHub Releases and CITATION.cff for citable catalogue snapshots | release-history | P2 | yes | CONFIRMED | FRESH-OPS-GOV-09, FRESH-LEAN-CI-16 |
| [ISSUE-018](drafts/ISSUE-018-add-security-md-issue-templates-and-contributing-guidance.md) | Add SECURITY.md, issue templates, and contributing guidance | security | P2 | yes | CONFIRMED | FRESH-OPS-GOV-08 |
| [ISSUE-019](drafts/ISSUE-019-add-csp-frame-ancestors-x-frame-options-and-permissions-poli.md) | Add CSP, frame-ancestors/X-Frame-Options and Permissions-Policy headers | security | P2 | yes | CONFIRMED | FRESH-SITE-FRONTEND-04 |
| [ISSUE-020](drafts/ISSUE-020-manual-mathlib-cache-download-is-an-unverified-binary-trust.md) | Manual Mathlib cache download is an unverified binary trust boundary | security | P2 | yes | CONFIRMED | FRESH-LEAN-CI-12 |
| [ISSUE-021](drafts/ISSUE-021-pull-request-runs-untrusted-lean-lake-code-and-pr-workflow-e.md) | pull_request runs untrusted Lean/lake code and PR workflow edits on hosted runners | security | P2 | yes | CONFIRMED | FRESH-LEAN-CI-13 |
| [ISSUE-023](drafts/ISSUE-023-publish-a-standalone-privacy-policy-and-terms-page-with-cont.md) | Publish a standalone privacy policy and terms page with controller, retention, and contact details | site | P2 | yes | CONFIRMED | FRESH-OPS-GOV-12 |
| [ISSUE-024](drafts/ISSUE-024-retire-or-redirect-the-duplicate-sotaresearch-org-web-app-or.md) | Retire or redirect the duplicate web.app origin and align repository links/metadata to sotaresearch.org | site | P2 | yes | CORRECTED | FRESH-SITE-FRONTEND-02, FRESH-CATALOGUE-DOCS-12, FRESH-OPS-GOV-14 |
| [ISSUE-025](drafts/ISSUE-025-make-summaries-and-the-exact-query-h1-stop-overstating-what.md) | Make the binary-rota rank-five summary state its conditionality on two unproved occupancy statements | statement-fidelity | P2 | yes | CORRECTED | FRESH-CATALOGUE-DOCS-09 |
| [ISSUE-026](drafts/ISSUE-026-thrackle-table-lists-conway-s-conjecture-as-a-proved-theorem.md) | Thrackle table lists Conway's conjecture as a proved Theorem 1 via an unproved `def Statement` | statement-fidelity | P2 | yes | CONFIRMED | FRESH-LEAN-CI-18, FRESH-MATH-02 |
| [ISSUE-027](drafts/ISSUE-027-main-statement-lacks-the-fixed-level-in-two-copositive-six-r.md) | Main `Statement` lacks the fixed level in two copositive-six README theorems | statement-fidelity | P2 | yes | CONFIRMED | FRESH-MATH-03 |
| [ISSUE-028](drafts/ISSUE-028-six-main-statement-declarations-omit-explicit-witnesses-uniq.md) | Six main `Statement` declarations omit explicit witnesses, uniqueness, or crossing-equality clauses stated in their README theorems | statement-fidelity | P2 | yes | CONFIRMED | FRESH-MATH-04 |
| [ISSUE-029](drafts/ISSUE-029-publish-the-site-catalogue-generator-and-data-schema-so-the.md) | Publish the site catalogue generator and data schema so the site can be rebuilt from the repository | workflow | P2 | yes | CONFIRMED | FRESH-OPS-GOV-10 |
| [ISSUE-030](drafts/ISSUE-030-verification-reuse-trusts-whole-base-trees-and-omits-the-wor.md) | Verification reuse trusts whole base trees and omits the workflow/checker version from the reuse key | workflow | P2 | yes | CONFIRMED | FRESH-LEAN-CI-04 |
| [ISSUE-031](drafts/ISSUE-031-single-concurrency-group-serializes-every-main-push-behind-t.md) | Single concurrency group serializes every main push behind the multi-hour heavy job | workflow | P2 | yes | CONFIRMED | FRESH-LEAN-CI-14 |

### MINOR (28)

| ID | Title | Category | Priority | Submit-ready | Review | Candidate(s) |
|---|---|---|---|---|---|---|
| [ISSUE-015](drafts/ISSUE-015-fix-synthetic-pdf-creationdate-moddate-timestamps-139-notes.md) | Fix synthetic PDF CreationDate/ModDate timestamps (139 notes dated 2025 and 6 guides) | metadata | P3 | yes | CORRECTED | FRESH-CATALOGUE-DOCS-04 |
| [ISSUE-022](drafts/ISSUE-022-add-a-non-endorsement-and-correction-removal-notice-to-the-1.md) | Add a non-endorsement and correction/removal notice to the 169-name author index | site | P3 | yes | CORRECTED | FRESH-OPS-GOV-11 |
| [ISSUE-032](drafts/ISSUE-032-identify-or-qualify-the-unnamed-list-of-open-problems-cited.md) | Identify or qualify the unnamed 'list of open problems' cited by 50 READMEs | attribution | P3 | no | CORRECTED | FRESH-CITATIONS-07 |
| [ISSUE-033](drafts/ISSUE-033-align-the-site-author-evidence-map-with-readme-citations-32.md) | Align the site author-evidence map with README citations (32 links; 7 author pairs absent from README) | attribution | P3 | no | CORRECTED | FRESH-CITATIONS-02 |
| [ISSUE-034](drafts/ISSUE-034-hyperlink-plain-text-arxiv-doi-and-journal-citations-in-reco.md) | Hyperlink plain-text arXiv, DOI and journal citations in record READMEs | citations | P3 | yes | CONFIRMED | FRESH-CITATIONS-03 |
| [ISSUE-035](drafts/ISSUE-035-cite-the-13-december-version-doi-for-the-goel-zenodo-priorit.md) | Cite the 13 December version DOI for the Goel Zenodo priority claim | citations | P3 | yes | CONFIRMED | FRESH-CITATIONS-04 |
| [ISSUE-036](drafts/ISSUE-036-label-or-update-stale-arxiv-version-pins-unitary-evolution-d.md) | Label or update stale arXiv version pins (unitary-evolution-dilations v4; golomb v1) | citations | P3 | yes | CORRECTED | FRESH-CITATIONS-05 |
| [ISSUE-037](drafts/ISSUE-037-fix-off-by-one-slide-citation-for-morris-s-ucla-talk-slide-5.md) | Fix off-by-one slide citation for Morris's UCLA talk (slide 5, not 6) | citations | P3 | yes | CONFIRMED | FRESH-CITATIONS-06 |
| [ISSUE-038](drafts/ISSUE-038-add-omitted-main-theorems-to-11-catalogue-summaries.md) | Add omitted main theorems to 11 catalogue summaries | docs | P3 | yes | CONFIRMED | FRESH-CATALOGUE-DOCS-10 |
| [ISSUE-039](drafts/ISSUE-039-pin-readme-local-verification-commands-to-the-cited-commit.md) | Pin README local-verification commands to the cited commit | docs | P3 | yes | CONFIRMED | FRESH-OPS-GOV-16 |
| [ISSUE-040](drafts/ISSUE-040-g1odd-and-g1window-lake-roots-lack-per-root-readme-md-files.md) | G1Odd and G1Window lake roots lack per-root README.md files | docs | P3 | yes | CONFIRMED | FRESH-LEAN-CI-15 |
| [ISSUE-041](drafts/ISSUE-041-root-readme-proof-links-point-to-supporting-or-partial-decla.md) | Root README proof links point to supporting or partial declarations instead of the headline theorems in three projects | docs | P3 | yes | CONFIRMED | FRESH-MATH-05 |
| [ISSUE-042](drafts/ISSUE-042-define-one-canonical-title-per-record-across-catalogue-readm.md) | Define one canonical title per record across catalogue, README H1 and PDF metadata | metadata | P3 | yes | CONFIRMED | FRESH-CATALOGUE-DOCS-06, FRESH-MATH-06 |
| [ISSUE-044](drafts/ISSUE-044-twenty-five-lakefiles-declare-mathlib-by-mutable-tag-v4-33-1.md) | Twenty-five lakefiles declare Mathlib by mutable tag v4.33.1 instead of its pinned commit | metadata | P3 | yes | CONFIRMED | FRESH-LEAN-CI-09 |
| [ISSUE-045](drafts/ISSUE-045-publish-well-known-security-txt.md) | Publish /.well-known/security.txt | security | P3 | no | HOLD | FRESH-SITE-FRONTEND-06 |
| [ISSUE-046](drafts/ISSUE-046-fix-cross-paper-links-in-the-compare-view-so-they-open-site.md) | Fix cross-paper links in the Compare view so they open site pages, not GitHub | site | P3 | yes | CORRECTED | FRESH-SITE-FRONTEND-01 |
| [ISSUE-047](drafts/ISSUE-047-add-canonical-and-social-metadata-to-catalogue-about-invitat.md) | Add canonical and social metadata to catalogue, about, invitation and contact pages | site | P3 | yes | CONFIRMED | FRESH-SITE-FRONTEND-03 |
| [ISSUE-048](drafts/ISSUE-048-provide-a-valid-favicon-ico-fallback.md) | Provide a valid /favicon.ico fallback | site | P3 | yes | CONFIRMED | FRESH-SITE-FRONTEND-05 |
| [ISSUE-049](drafts/ISSUE-049-give-inline-prose-links-a-non-color-visual-cue.md) | Give inline prose links a non-color visual cue | site | P3 | yes | CONFIRMED | FRESH-SITE-FRONTEND-07 |
| [ISSUE-050](drafts/ISSUE-050-restore-a-visible-focus-indicator-on-compare-columns.md) | Restore a visible focus indicator on compare columns | site | P3 | yes | CONFIRMED | FRESH-SITE-FRONTEND-08 |
| [ISSUE-051](drafts/ISSUE-051-keep-the-reader-copy-button-label-from-sticking-after-rapid.md) | Keep the reader Copy button label from sticking after rapid clicks | site | P3 | yes | CONFIRMED | FRESH-SITE-FRONTEND-10 |
| [ISSUE-052](drafts/ISSUE-052-use-a-logical-heading-hierarchy-on-static-research-pages.md) | Use a logical heading hierarchy on static research pages | site | P3 | yes | CONFIRMED | FRESH-SITE-FRONTEND-11 |
| [ISSUE-053](drafts/ISSUE-053-document-or-uniformize-statement-lean-per-root-notes-and-lit.md) | Document or uniformize Statement.lean, per-root notes and literature sections across Lean projects | verification | P3 | no | CORRECTED | FRESH-CATALOGUE-DOCS-13 |
| [ISSUE-054](drafts/ISSUE-054-widespread-linter-suppression-and-very-high-heartbeat-limits.md) | Widespread linter suppression and very high heartbeat limits weaken CI checks and hide build cost | verification | P3 | yes | CONFIRMED | FRESH-LEAN-CI-07 |
| [ISSUE-055](drafts/ISSUE-055-add-an-automated-link-and-citation-integrity-check.md) | Add an automated link and citation integrity check | workflow | P3 | yes | CONFIRMED | FRESH-OPS-GOV-15 |
| [ISSUE-056](drafts/ISSUE-056-group-recovery-ignores-cancelled-and-timed-out-runs-discardi.md) | Group recovery ignores cancelled and timed-out runs, discarding successful groups | workflow | P3 | yes | CONFIRMED | FRESH-LEAN-CI-05 |
| [ISSUE-057](drafts/ISSUE-057-ten-lean-lib-targets-in-nine-lakefiles-refer-to-non-existent.md) | Ten lean_lib targets in nine lakefiles refer to non-existent root modules | workflow | P3 | yes | CONFIRMED | FRESH-LEAN-CI-10 |
| [ISSUE-058](drafts/ISSUE-058-workflow-keeps-stale-g1-path-conditions-and-hardcoded-heavy.md) | Workflow keeps stale G1 path conditions and hardcoded heavy-project keys | workflow | P3 | yes | CONFIRMED | FRESH-LEAN-CI-11 |

## Merged issues

- ISSUE-043 → ISSUE-024: same root cause: duplicate origin/README canonical link; unique repository homepage/topics metadata folded into ISSUE-024

## Labels used

`documentation` (31), `lean` (13), `ci` (12), `site` (12), `verification` (10), `metadata` (9), `attribution` (7), `bug` (6), `security` (6), `workflow` (6), `governance` (5), `citations` (5), `release-history` (4), `statement-fidelity` (4), `transparency` (3), `accessibility` (3), `legal` (2), `privacy` (2), `seo` (2), `reproducibility` (2), `maintainability` (2), `timeout` (1), `build-instructions` (1), `provenance` (1), `supply-chain` (1), `pull-request` (1), `latency` (1), `pinning` (1), `build` (1)

## Files

- `issues/issues.json` — manifest + counts + review verdicts
- `issues/drafts/ISSUE-NNN-*.md` — issue drafts
- `issues/COVERAGE.md` — candidate → issue map
- `issues/red-team/` — independent reviews and summary
- `ERRATA.md`, `red-team/` — prior-audit errata and adversarial re-verification
