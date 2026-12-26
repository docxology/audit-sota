# Itemized issues — wave-5 scientific audit integrated

**Status:** **108 validated issues submitted live** (93 math-results #1–35 and #37–83 plus #96–99 and #115–121; 15 RNT-LIGHT #1–9 plus #11–13 and #16–18), recorded in `issues/submission-result.json`; **4 drafts resolved/withdrawn and not submitted** (ISSUE-005, ISSUE-006, ISSUE-056 fixed at d4a06d4; ISSUE-037 withdrawn false positive). All 98 previously ready drafts plus 10 newly validated issues were public-sanitized and submitted. Open docs/governance PRs: math-results #36, #84–#95, #100–#114, #122–#125; RNT-LIGHT #15 (tracked in `issues/issues.json` and `audits/wave5-scientific-audit.md`).
Target repos: `continuable-intelligence/continuable-intelligence-mathematical-results` and `continuable-intelligence/RNT-LIGHT`.

Issues: **112** · severity: major=11, medium=47, minor=54 · submit-ready: 108 · held/resolved: 4 · **submitted: 108**

Wave-5 scientific audit (2026-12-26): six read-only scouts covered proof disclosure, boundary cases, RNT-LIGHT claims, and priority/literature status; seven net-new math priority/citation issues (2 medium, 5 minor) and three RNT-LIGHT issues (3 minor) were validated and submitted live. New docs PRs #114 and #122–#125 open; PR #102 and RNT-LIGHT PR #15 updated. No false/vacuous Lean theorem was found; the MUB Butson-matrix candidate was rejected as a normalization false positive.

Fresh wave-2 (2026-12-26): 202 root-summary comparisons yielded 4 validated math findings; a read-only RNT-LIGHT Lean/docs/artifact audit yielded 3 validated minor findings; post-pin re-audit found no new critical/scientific issue and no new mathematical error. New docs/governance PRs were opened for all feasible fixes.

## How to use

1. Review `issues/issues.json` and drafts in `issues/drafts/` and `issues/rnt-drafts/`.
2. Validate selected drafts read-only: `python3 scripts/submit_issues.py --preflight --repo <repo> --only ISSUE-...`.
3. Submit only explicitly approved validated issues: `python3 scripts/submit_issues.py --submit --confirm-submit --execute --repo <repo> --only ...`.

## Math-results issues

| ID | Title | Severity | Priority | Submit-ready | Review | Target |
|---|---|---|---|---|---|---|
| [ISSUE-001](drafts/ISSUE-001-publish-the-independent-audit-evidence-or-qualify-the-audit.md) | Publish the independent-audit evidence or qualify the audit claim in the guides | major | P0 | yes | CONFIRMED | math-results |
| [ISSUE-002](drafts/ISSUE-002-disclose-the-method-model-and-human-oversight-boundary-behin.md) | Disclose the method, model, and human-oversight boundary behind the autonomy claim | major | P1 | yes | CONFIRMED | math-results |
| [ISSUE-003](drafts/ISSUE-003-add-a-license-and-state-reuse-terms-for-the-lean-code-papers.md) | Add a LICENSE and state reuse terms for the Lean code, papers, and catalogue data | major | P1 | yes | CONFIRMED | math-results |
| [ISSUE-004](drafts/ISSUE-004-restore-the-withdrawn-21-december-release-and-distinguish-9.md) | Restore the withdrawn 21 December release and distinguish 9 new results from 9 re-released results | major | P1 | yes | CONFIRMED | math-results |
| [ISSUE-005](drafts/ISSUE-005-exactgapfamilytwo-cannot-finish-in-the-hosted-lean-job-leavi.md) | ExactGapFamilyTwo cannot finish in the hosted Lean job, leaving one of 210 roots unbuilt and its README kernel-checked wording unqualified | major | P1 | no | CONFIRMED | math-results |
| [ISSUE-006](drafts/ISSUE-006-published-head-has-no-green-lean-run-the-live-badge-says-fai.md) | Published HEAD has no green Lean run, the live badge says failing, and the About page says the workflow builds every project | major | P1 | no | CONFIRMED | math-results |
| [ISSUE-007](drafts/ISSUE-007-release-log-updates-are-not-gated-on-green-lean-verification.md) | Release-log updates are not gated on green Lean verification and main has no required status check | major | P2 | yes | CONFIRMED | math-results |
| [ISSUE-008](drafts/ISSUE-008-ci-has-no-axiom-sorry-or-native-decide-gate-and-no-independe.md) | CI has no axiom, sorry, or native_decide gate and no independent kernel re-check | major | P2 | yes | CORRECTED | math-results |
| [ISSUE-009](drafts/ISSUE-009-define-or-replace-the-placeholder-sota-project-author-name-a.md) | Define or replace the placeholder 'SOTA PROJECT' author name across citations, PDFs and metadata | medium | P2 | yes | HOLD | math-results |
| [ISSUE-010](drafts/ISSUE-010-add-credited-coauthors-missing-from-record-readmes-and-regen.md) | Add credited coauthors missing from record READMEs and regenerate the 169-name author index | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-011](drafts/ISSUE-011-restore-dropped-ownership-precise-form-caveats-in-seven-re-p.md) | Restore dropped ownership/'precise form' caveats in seven re-published records | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-012](drafts/ISSUE-012-retain-the-precise-form-stated-by-us-hedge-in-68-catalogue-s.md) | Retain the 'precise form / stated by us' hedge in 68 catalogue summaries | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-013](drafts/ISSUE-013-fifty-seven-problem-lean-readmes-and-44-site-commands-omit-t.md) | Fifty-seven problem/Lean READMEs and 44 site commands omit the required `lake exe cache get` build step | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-014](drafts/ISSUE-014-enable-branch-protection-and-signed-commits-for-main.md) | Enable branch protection and signed commits for main | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-015](drafts/ISSUE-015-fix-synthetic-pdf-creationdate-moddate-timestamps-139-notes.md) | Fix synthetic PDF CreationDate/ModDate timestamps (139 notes dated 2025 and 6 guides) | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-016](drafts/ISSUE-016-27-november-2026-release-verification-date-predates-the-repo.md) | 27 November 2026 release/verification date predates the repository and its first workflow run | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-017](drafts/ISSUE-017-add-release-tags-github-releases-and-citation-cff-for-citabl.md) | Add release tags, GitHub Releases and CITATION.cff for citable catalogue snapshots | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-018](drafts/ISSUE-018-add-security-md-issue-templates-and-contributing-guidance.md) | Add SECURITY.md, issue templates, and contributing guidance | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-019](drafts/ISSUE-019-add-csp-frame-ancestors-x-frame-options-and-permissions-poli.md) | Add CSP, frame-ancestors/X-Frame-Options and Permissions-Policy headers | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-020](drafts/ISSUE-020-manual-mathlib-cache-download-is-an-unverified-binary-trust.md) | Manual Mathlib cache download is an unverified binary trust boundary | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-021](drafts/ISSUE-021-pull-request-runs-untrusted-lean-lake-code-and-pr-workflow-e.md) | pull_request runs untrusted Lean/lake code and PR workflow edits on hosted runners | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-022](drafts/ISSUE-022-add-a-non-endorsement-and-correction-removal-notice-to-the-1.md) | Add a non-endorsement and correction/removal notice to the 169-name author index | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-023](drafts/ISSUE-023-publish-a-standalone-privacy-policy-and-terms-page-with-cont.md) | Publish a standalone privacy policy and terms page with controller, retention, and contact details | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-024](drafts/ISSUE-024-retire-or-redirect-the-duplicate-sotaresearch-org-web-app-or.md) | Retire or redirect the duplicate web.app origin and align repository links/metadata to sotaresearch.org | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-025](drafts/ISSUE-025-make-summaries-and-the-exact-query-h1-stop-overstating-what.md) | Make the binary-rota rank-five summary state its conditionality on two unproved occupancy statements | medium | P2 | yes | CORRECTED | math-results |
| [ISSUE-026](drafts/ISSUE-026-thrackle-table-lists-conway-s-conjecture-as-a-proved-theorem.md) | Thrackle table lists Conway's conjecture as a proved Theorem 1 via an unproved `def Statement` | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-027](drafts/ISSUE-027-main-statement-lacks-the-fixed-level-in-two-copositive-six-r.md) | Main `Statement` lacks the fixed level in two copositive-six README theorems | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-028](drafts/ISSUE-028-six-main-statement-declarations-omit-explicit-witnesses-uniq.md) | Six main `Statement` declarations omit explicit witnesses, uniqueness, or crossing-equality clauses stated in their README theorems | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-029](drafts/ISSUE-029-publish-the-site-catalogue-generator-and-data-schema-so-the.md) | Publish the site catalogue generator and data schema so the site can be rebuilt from the repository | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-030](drafts/ISSUE-030-verification-reuse-trusts-whole-base-trees-and-omits-the-wor.md) | Verification reuse trusts whole base trees and omits the workflow/checker version from the reuse key | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-031](drafts/ISSUE-031-single-concurrency-group-serializes-every-main-push-behind-t.md) | Single concurrency group serializes every main push behind the multi-hour heavy job | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-032](drafts/ISSUE-032-identify-or-qualify-the-unnamed-list-of-open-problems-cited.md) | Identify or qualify the unnamed 'list of open problems' cited by 50 READMEs | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-033](drafts/ISSUE-033-align-the-site-author-evidence-map-with-readme-citations-32.md) | Align the site author-evidence map with README citations (32 links; 7 author pairs absent from README) | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-034](drafts/ISSUE-034-hyperlink-plain-text-arxiv-doi-and-journal-citations-in-reco.md) | Hyperlink plain-text arXiv, DOI and journal citations in record READMEs | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-035](drafts/ISSUE-035-cite-the-13-december-version-doi-for-the-goel-zenodo-priorit.md) | Cite the 13 December version DOI for the Goel Zenodo priority claim | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-036](drafts/ISSUE-036-label-or-update-stale-arxiv-version-pins-unitary-evolution-d.md) | Label or update stale arXiv version pins (unitary-evolution-dilations v4; golomb v1) | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-037](drafts/ISSUE-037-fix-off-by-one-slide-citation-for-morris-s-ucla-talk-slide-5.md) | Withdrawn: Morris UCLA talk open-problem citation to slide 6 is correct | minor | P3 | no | WITHDRAWN | math-results |
| [ISSUE-038](drafts/ISSUE-038-add-omitted-main-theorems-to-11-catalogue-summaries.md) | Add omitted main theorems to 11 catalogue summaries | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-039](drafts/ISSUE-039-pin-readme-local-verification-commands-to-the-cited-commit.md) | Pin README local-verification commands to the cited commit | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-040](drafts/ISSUE-040-g1odd-and-g1window-lake-roots-lack-per-root-readme-md-files.md) | G1Odd and G1Window lake roots lack per-root README.md files | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-041](drafts/ISSUE-041-root-readme-proof-links-point-to-supporting-or-partial-decla.md) | Root README proof links point to supporting or partial declarations instead of the headline theorems in three projects | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-042](drafts/ISSUE-042-define-one-canonical-title-per-record-across-catalogue-readm.md) | Define one canonical title per record across catalogue, README H1 and PDF metadata | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-044](drafts/ISSUE-044-twenty-five-lakefiles-declare-mathlib-by-mutable-tag-v4-33-1.md) | Twenty-five lakefiles declare Mathlib by mutable tag v4.33.1 instead of its pinned commit | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-045](drafts/ISSUE-045-publish-well-known-security-txt.md) | Publish /.well-known/security.txt | minor | P3 | yes | HOLD | math-results |
| [ISSUE-046](drafts/ISSUE-046-fix-cross-paper-links-in-the-compare-view-so-they-open-site.md) | Fix cross-paper links in the Compare view so they open site pages, not GitHub | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-047](drafts/ISSUE-047-add-canonical-and-social-metadata-to-catalogue-about-invitat.md) | Add canonical and social metadata to catalogue, about, invitation and contact pages | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-048](drafts/ISSUE-048-provide-a-valid-favicon-ico-fallback.md) | Provide a valid /favicon.ico fallback | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-049](drafts/ISSUE-049-give-inline-prose-links-a-non-color-visual-cue.md) | Give inline prose links a non-color visual cue | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-050](drafts/ISSUE-050-restore-a-visible-focus-indicator-on-compare-columns.md) | Restore a visible focus indicator on compare columns | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-051](drafts/ISSUE-051-keep-the-reader-copy-button-label-from-sticking-after-rapid.md) | Keep the reader Copy button label from sticking after rapid clicks | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-052](drafts/ISSUE-052-use-a-logical-heading-hierarchy-on-static-research-pages.md) | Use a logical heading hierarchy on static research pages | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-053](drafts/ISSUE-053-document-or-uniformize-statement-lean-per-root-notes-and-lit.md) | Document or uniformize Statement.lean, per-root notes and literature sections across Lean projects | minor | P3 | yes | CORRECTED | math-results |
| [ISSUE-054](drafts/ISSUE-054-widespread-linter-suppression-and-very-high-heartbeat-limits.md) | Widespread linter suppression and very high heartbeat limits weaken CI checks and hide build cost | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-055](drafts/ISSUE-055-add-an-automated-link-and-citation-integrity-check.md) | Add an automated link and citation integrity check | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-056](drafts/ISSUE-056-group-recovery-ignores-cancelled-and-timed-out-runs-discardi.md) | Group recovery ignores cancelled and timed-out runs, discarding successful groups | minor | P3 | no | CONFIRMED | math-results |
| [ISSUE-057](drafts/ISSUE-057-ten-lean-lib-targets-in-nine-lakefiles-refer-to-non-existent.md) | Ten lean_lib targets in nine lakefiles refer to non-existent root modules | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-058](drafts/ISSUE-058-workflow-keeps-stale-g1-path-conditions-and-hardcoded-heavy.md) | Workflow keeps stale G1 path conditions and hardcoded heavy-project keys | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-059](drafts/ISSUE-059-golomb-ruler-distribution-claims-a-fixed-triple-conjecture-4.md) | golomb-ruler-distribution claims a fixed-triple Conjecture 4.1 proof and calls uniformity open after Cintioli's 1 December 2026 uniform proof and Bado's prior bounds | major | P1 | yes | CONFIRMED | math-results |
| [ISSUE-060](drafts/ISSUE-060-root-lines-grothendieck-claims-to-prove-the-fishburn-reeds-c.md) | root-lines-grothendieck claims to prove the Fishburn-Reeds conjecture although Pokutta's Lemmata note proved the exact values and ratio on 22-29 November 2026 | major | P1 | yes | CONFIRMED | math-results |
| [ISSUE-061](drafts/ISSUE-061-coprime-density-bound-omits-majchrzak-s-20-21-november-2026.md) | coprime-density-bound omits Majchrzak's 20-21 November 2026 complete-covering negative answer to Problem 4 and repeats its Theorem 3 conclusion | major | P2 | yes | CONFIRMED | math-results |
| [ISSUE-062](drafts/ISSUE-062-add-the-missing-non-degeneracy-hypotheses-to-hadwiger-matchi.md) | Add the missing non-degeneracy hypotheses to hadwiger-matching-reduction-plane-seven Theorems 9 and 10 | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-063](drafts/ISSUE-063-attribute-the-december-2026-left-to-solve-notes-in-harmonic.md) | Attribute the December 2026 Left to Solve notes in harmonic-interval-unit-fraction and qualify its priority wording | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-064](drafts/ISSUE-064-cite-zixuan-he-s-10-december-2026-ternary-cubic-proof-in-har.md) | Cite Zixuan He's 10 December 2026 ternary-cubic proof in harmonic-cubic-chebyshev-ratio | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-065](drafts/ISSUE-065-clarify-that-prescribed-rates-range-quantifies-over-positive.md) | Clarify that prescribed-rates-range quantifies over positive integer coefficients, not arbitrary positive coefficients | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-066](drafts/ISSUE-066-contact-form-reports-message-submitted-and-clears-the-messag.md) | Contact form reports 'Message submitted' and clears the message on opaque HTTP errors | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-067](drafts/ISSUE-067-correct-foguel-hankel-car-bound-summary-from-row-bounded-to.md) | Correct foguel-hankel-car-bound summary from 'row-bounded' to an l2-contractive family | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-068](drafts/ISSUE-068-correct-the-trivial-case-d-2-one-basis-taken-twice-claim-in.md) | Correct the 'trivial case d=2 (one basis taken twice)' claim in orthonormal-bases-dimensions | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-069](drafts/ISSUE-069-credit-holden-s-14-september-2026-derivation-in-the-graph-co.md) | Credit Holden's 14 September 2026 derivation in the graph-complement-nu opening | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-070](drafts/ISSUE-070-credit-erdosproblemaday-s-20-october-2026-exact-certificate.md) | Credit erdosproblemaday's 20 October 2026 exact certificate in the borsuk-projectors-eleven opening | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-071](drafts/ISSUE-071-disclose-embedded-and-shared-lean-projects-and-repeated-head.md) | Disclose embedded and shared Lean projects and repeated headline declarations in the catalogue | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-072](drafts/ISSUE-072-five-more-linked-main-statement-declarations-omit-explicit-w.md) | Five more linked main `Statement` declarations omit explicit witnesses, attainment, or a displayed one-parameter clause from their README theorems | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-073](drafts/ISSUE-073-qualify-every-numbered-statement-is-lean-checked-in-zaremba.md) | Qualify 'every numbered statement is Lean-checked' in zaremba Corollary 2 and hadwiger Theorem 7(c) | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-074](drafts/ISSUE-074-qualify-the-binary-rota-readme-claim-that-lean-proves-the-bi.md) | Qualify the binary-rota README claim that Lean proves the binary matroid rank-at-most-four case | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-075](drafts/ISSUE-075-restore-theorem-2-s-scaled-projection-condition-in-the-cheby.md) | Restore Theorem 2's scaled-projection condition in the chebyshev-center-regularization summary | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-076](drafts/ISSUE-076-update-hadwiger-matching-reduction-plane-seven-introduction.md) | Update hadwiger-matching-reduction-plane-seven introduction to the post-23-September-2026 status | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-077](drafts/ISSUE-077-update-thrackle-pattern-laws-even-eight-state-of-the-questio.md) | Update thrackle-pattern-laws-even-eight state of the question with Filkovic's 5n/4 and 6n/5 bounds | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-078](drafts/ISSUE-078-add-dependabot-configuration-for-sha-pinned-github-actions.md) | Add Dependabot configuration for SHA-pinned GitHub Actions | minor | P2 | yes | CONFIRMED | math-results |
| [ISSUE-079](drafts/ISSUE-079-align-the-formal-status-and-lean-link-of-the-explicit-rank-f.md) | Align the formal status and Lean link of the explicit rank-four mass witness in matrix-moments-least-rank across README, note PDF and GUIDE.pdf | minor | P2 | yes | CONFIRMED | math-results |
| [ISSUE-080](drafts/ISSUE-080-extend-hsts-to-www-sotaresearch-org-and-include-subdomains.md) | Extend HSTS to www.sotaresearch.org and include subdomains | minor | P2 | yes | CONFIRMED | math-results |
| [ISSUE-081](drafts/ISSUE-081-replace-the-default-firebase-404-page-that-exposes-deploymen.md) | Replace the default Firebase 404 page that exposes deployment troubleshooting and loads Google Fonts | minor | P2 | yes | CONFIRMED | math-results |
| [ISSUE-082](drafts/ISSUE-082-add-explicit-supersession-and-companion-cross-links-for-repl.md) | Add explicit supersession and companion cross-links for replaced harmonic records and copied statements | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-083](drafts/ISSUE-083-align-the-casas-alvero-catalogue-summary-notation-with-the-r.md) | Align the Casas-Alvero catalogue summary notation with the record README (`a,b,c\ne0`) | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-084](drafts/ISSUE-084-fix-the-tree-path-covers-summary-calling-the-earlier-cubic-n.md) | Fix the tree-path-covers summary calling the earlier cubic note 'subsequent' | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-085](drafts/ISSUE-085-harden-the-site-reader-degrade-on-malformed-tex-and-validate.md) | Harden the site reader: degrade on malformed TeX and validate external link schemes | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-086](drafts/ISSUE-086-restore-positive-in-the-sectorial-product-eigenvalues-summar.md) | Restore 'positive' in the sectorial-product-eigenvalues summary: no upper constant and no positive lower constant | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-087](drafts/ISSUE-087-state-on-the-site-and-in-citations-that-the-research-notes-a.md) | State on the site and in citations that the research notes are not peer reviewed | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-088](drafts/ISSUE-088-correct-aliquot-smooth-totients-summary-bound-prime-factors-of-m.md) | Correct aliquot-smooth-totients summary: bound prime factors of M, not phi(M) | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-089](drafts/ISSUE-089-restore-nonnegativity-and-iff-condition-in-cone-filtrations-general.md) | Restore the nonnegativity and iff condition in the cone-filtrations-general summary | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-090](drafts/ISSUE-090-fix-orthonormal-bases-sharpness-summary-count-lm-prescribed-vectors.md) | Fix orthonormal-bases-sharpness summary count: Lm prescribed vectors, not m | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-091](drafts/ISSUE-091-fix-bipartite-three-moves-summary-interval-roof-and-zigzag-tests.md) | Fix the bipartite-three-moves summary: interval, roof and zigzag tests, not a greatest-feasible-set test | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-092](drafts/ISSUE-092-barrier-degree-margin-omits-prior-polynomial-barrier-degree-preprints.md) | barrier-degree-margin novelty claim omits prior barrier-degree-vs-margin preprints | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-093](drafts/ISSUE-093-depolarizing-threshold-bracket-positive-capacity-lower-bound-stale.md) | depolarizing-threshold-bracket states positive-capacity lower bound up to 0.2029161, omitting December improvements to 0.2196699 | medium | P2 | yes | CONFIRMED | math-results |
| [ISSUE-094](drafts/ISSUE-094-hadwiger-connected-matching-comparison-omits-t42-verification.md) | hadwiger connected-matching comparison omits Sadhu's t<=42 verification | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-095](drafts/ISSUE-095-thrackle-state-of-question-omits-october-december-2026-bounds.md) | thrackle state of the question omits intervening October-December 2026 bounds beyond Filkovic | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-096](drafts/ISSUE-096-mub-ten-six-omits-openai-september-2026-n6-proof.md) | mub-ten-six-parity-classes omits OpenAI's 24 September 2026 N(6)=3 proof and only cites its five-member Lean bound | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-097](drafts/ISSUE-097-binary-rota-rank-five-status-omits-petkov-and-correia-companions.md) | binary-rota rank-five status omits Petkov's 13 December 2026 partial rank-five result and a Correia companion | minor | P3 | yes | CONFIRMED | math-results |
| [ISSUE-098](drafts/ISSUE-098-exact-query-all-gaps-omits-dec-2026-symmetric-lower-bound.md) | exact-query-all-gaps must cite the 8 December 2026 symmetric-function lower bound resolving the Ambainis-Iraids-Nagaj question | minor | P3 | yes | CONFIRMED | math-results |

## RNT-LIGHT issues

| ID | Title | Severity | Priority | Submit-ready | Review | Target |
|---|---|---|---|---|---|---|
| [RNT-001](rnt-drafts/RNT-001-add-security-md-contribution-guidance-and-issue-templates-to.md) | Add SECURITY.md, contribution guidance and issue templates to RNT-LIGHT | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-002](rnt-drafts/RNT-002-bind-the-64-site-response-jet-claim-and-its-evidence-files-i.md) | Bind the 64-site response-jet claim and its evidence files in the provenance manifest | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-003](rnt-drafts/RNT-003-enable-branch-protection-and-a-required-lean-ci-status-check.md) | Enable branch protection and a required Lean CI status check on main | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-004](rnt-drafts/RNT-004-make-the-provenance-manifest-s-per-claim-validation-command.md) | Make the provenance manifest's per-claim validation command build the cited RNTTest axiom and public-surface checks | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-005](rnt-drafts/RNT-005-pin-github-actions-the-elan-installer-and-python-lint-depend.md) | Pin GitHub Actions, the elan installer and Python lint dependencies in the RNT-LIGHT CI workflow | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-006](rnt-drafts/RNT-006-require-approval-or-restrict-pr-workflows-that-execute-untru.md) | Require approval or restrict PR workflows that execute untrusted Lean, Lake and Python code | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-007](rnt-drafts/RNT-007-tag-the-rnt-light-release-and-add-github-releases-and-citati.md) | Tag the RNT-LIGHT release and add GitHub Releases and CITATION.cff for the versioned artifacts | medium | P2 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-008](rnt-drafts/RNT-008-point-the-readme-lean-4-ci-badge-and-docs-checker-at-the-can.md) | Point the README Lean 4 CI badge and docs checker at the canonical continuable-intelligence/RNT-LIGHT repository | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-009](rnt-drafts/RNT-009-refresh-the-provenance-manifest-s-generated-at-timestamp-aft.md) | Refresh the provenance manifest's generated_at timestamp after later hash rebinding | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-010](rnt-drafts/RNT-010-qualify-star-artifact-exact-oracle-comparisons-for-n-6-11.md) | Qualify the star artifact's exact-oracle comparisons for the n=6..11 binary64 sweep | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-011](rnt-drafts/RNT-011-replace-or-qualify-tautological-permutation-orientation-negative-control.md) | Replace or qualify the tautological permutation-orientation negative control in the star artifact | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-012](rnt-drafts/RNT-012-readme-says-release-gate-regenerates-statistics-gate-only-verifies.md) | README says the release gate regenerates statistics, but the gate only verifies the tracked statistics artifact | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-013](rnt-drafts/RNT-013-prior-art-misattributes-quotients-of-association-schemes-to-w-godsil.md) | PRIOR_ART misattributes 'Quotients of association schemes' to W. Godsil; the author is C. D. Godsil | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-014](rnt-drafts/RNT-014-readme-claim-ledger-and-manifest-anchor-sets-diverge.md) | README claim-ledger row and provenance manifest lock in different theorem sets for star-radial-center-compliance | minor | P3 | yes | CONFIRMED | RNT-LIGHT |
| [RNT-015](rnt-drafts/RNT-015-response-jet-linear-inverse-ratio-gate-vacuous-on-exact-zero.md) | response-jet linear-inverse ratio gate is vacuous when the quadratic inverse residual is exactly zero | minor | P3 | yes | CONFIRMED | RNT-LIGHT |

## Labels used

`documentation` (54), `lean` (18), `ci` (17), `site` (17), `metadata` (16), `verification` (14), `statement-fidelity` (14), `security` (12), `provenance` (12), `attribution` (11), `citations` (11), `workflow` (10), `bug` (9), `governance` (7), `release-history` (6), `priority` (6), `privacy` (4), `accessibility` (4), `citation` (4), `transparency` (3), `supply-chain` (3), `legal` (2), `pull-request` (2), `seo` (2), `reproducibility` (2), `maintainability` (2), `literature-status` (2), `timeout` (1), `build-instructions` (1), `latency` (1), `pinning` (1), `build` (1), `mathematics` (1), `parallel-work` (1), `summary-drift` (1), `contact` (1), `summary` (1), `formal-verification-description` (1), `orthonormal-bases` (1), `headline` (1), `catalog-summary` (1), `duplication` (1), `verification-claim` (1), `openai-preprints` (1), `conjecture` (1), `headers` (1)

## Files

- `issues/issues.json` — manifest + counts + continuation metadata + live `submission_url` values
- `issues/submission-result.json` — live issue creation results for 108 submitted issues
- `audits/remaining-issues-audit.md` — 2026-12-26 remaining-issue sanitization and submission report
- `issues/drafts/ISSUE-NNN-*.md` — math-results drafts
- `issues/rnt-drafts/RNT-NNN-*.md` — RNT-LIGHT drafts
- `issues/COVERAGE.md` — candidate → issue map
- `red-team/candidates/validation-*.json`, `fresh-*.json`, and `new-audit-*.json` — validation and fresh-wave evidence
