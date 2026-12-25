# Critical Review — SOTA RESEARCH / Continuable Intelligence

**Method group:** `critical_review` (12 methods)
**Target:** public catalogue <https://sotaresearch.org/catalogue.html>, its site pages, and GitHub repo `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (202 mathematical results, 10 fields, 169 cited names, 4 release dates, 210 Lake roots, 4,232 Lean files, Lean 4.33.1).
**Reviewer:** CriticalReview worker, 2026-12-24. Defensive assurance only; no exploitation guidance; no person-level judgments.
**Decision this review informs:** whether a reader, citing researcher, journalist, benchmark builder, or maintainer may treat the catalogue — and its collection-level claims — as a verified research program *as stated*.

---

## BLUF

The **record layer is unusually strong** and the **collection layer is not**. At the record level the corpus is clean and honest: 0 `sorry`, 0 custom axioms, 0 `native_decide`, 210/210 projects pinned to one Lean 4.33.1 toolchain and one Mathlib revision, 230 `#print axioms` checks, 70 READMEs that explicitly say a source was "cited, not read", 66 that say the theorem is "a form, stated by us", 13 dated "we did not find" novelty claims, and 30/30 sampled arXiv identifiers that resolve. At the collection level, four load-bearing public claims fail against the pinned evidence: (1) "our GitHub workflow builds every project" — at the cited commit the workflow built **13 of 210** Lake roots, reused 197, and its heaviest project was **cancelled at the job timeout**, so the run is not green; (2) a **green** workflow run can verify **nothing** (the 21 Dec withdrawal commit is `success` with the build job skipped); (3) the 23 Dec publication sequence **never had a fully green run** — the first publish failed on the project's own 100-character lint, and the final pinned run is cancelled; (4) the **21 Dec release of 13 results was withdrawn and erased from both public release surfaces** — all 13 returned by 23 Dec as 9 entries (5 same-path restorations, 3 consolidations covering 7, 1 restructured and strengthened), so nothing remains withdrawn, but no README or consolidated study discloses the withdrawal or supersession, the site presents 23 Dec as "+18" with all 18 dated 2026-12-23 although **9 of the 18 are re-releases**, and re-publication deleted the explicit "the restriction is ours" caveat in 4 of the 5 restored READMEs. Separately, the catalogue's summary layer **drops the "stated by us" novelty hedge for 68 of the 76 records that carry it in their README**, and the repository has **no license**, **no security.txt**, **no published threat model**, and **no non-endorsement statement** for the 169 named mathematicians.

**Recommendation:** **GO-WITH-CONDITIONS** for using individual results (cite by commit, build the specific project, read the record README, treat the catalogue summary as unhedged); **NO-GO** for citing the collection-level claims — autonomy, universal Lean verification, "SOTA" — as stated. Conditions are listed in §5.

**Top three fixes, cheapest first**
1. Replace "Our GitHub workflow builds every project" (`about.html:56`) with a per-project verification status at the cited commit, and either re-run or explicitly mark `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` as unverified at `fa9259a`.
2. Publish a withdrawal/supersession log on the site and in the eight consolidated READMEs, and add a one-line non-endorsement statement to `invitation.html` ("the named authors have not reviewed or endorsed this work").
3. Add a license (suggest CC BY 4.0 for notes/PDFs, Apache-2.0 for Lean), a `/.well-known/security.txt`, and a CSP header.

---

## 1. Scope, success criteria, evidence limits

**In scope.** The public site snapshot (`sources/site/*`, fetched 2026-12-25T01:33Z), the GitHub API snapshot (`sources/github/*`, 15 workflow runs, 7 run logs, 15 job files, one workflow file), the read-only source clone at `/Volumes/GitVault/Local/tmp/sota-source` (202 `problems/<id>/` with README, PDF, GUIDE.pdf, `lean/`), and the root `README.md`. Live HTTP checks were used only for read-only public resources (headers, asset existence, arXiv identifier resolution).

**Out of scope.** Mathematical correctness of individual theorems (that is the Lean-verification lane); full-text reading of 202 PDFs; independent replication of any Lean build; the private identity of the operator; any judgment about whether the mathematics is *new* beyond the corpus's own dated search claims.

**Success criteria inferred for this decision.** (a) Every load-bearing public claim is either true at the cited revision or explicitly qualified; (b) a reader can tell what was verified, when, and at which commit; (c) superseded or withdrawn results are discoverable from the public surface; (d) attribution and reuse terms are stated. These are the criteria a research-preview bar implies; a production bar would also require independent replication.

**Evidence limits that bound every confidence rating below.**
- The GitHub API snapshot is a point-in-time capture; run logs are truncated to the job-level excerpts saved in `sources/github/logs/`.
- Link checking covered 36 of 170 distinct arXiv identifiers (21%), not all 362 URLs; 0 failures in that sample bounds the failure rate only loosely (95% upper bound ≈ 8–10% for n=36, 0 failures).
- No Lean build was attempted: the pinned toolchain `leanprover/lean4:v4.33.1` is not installed locally (only v4.35.0 and v4.36.0), and a build would require downloading the toolchain plus the Mathlib cache. Direct reproduction is therefore **not assessable** here, not "failed".
- The site snapshot omits `pages.js`, `contact.js`, and `assets/katex/*`; live checks show all three return 200, so their absence is a snapshot artifact, not a site defect.
- The 21 Dec withdrawn content is recoverable only from git trees (`b520eda5` vs `e18ec6c6`); the withdrawn READMEs themselves were not read.

---

## 2. Method coverage log

| ID | Method | Applicability | Why | Findings |
|---|---|---|---|---|
| M01 | `critical_review.project_critical_review` | **Applied** | A go/no-go on a research program with headline claims | CR-02, CR-13, CR-18 |
| M02 | `research_design_critique` | **Applied** | The program *is* a design: generation → statement → formalization → release | CR-03, CR-14, CR-17 |
| M03 | `claim_evidence_audit` | **Applied** | Explicit load-bearing claims on site and README | CR-01, CR-05, CR-12, CR-18 |
| M04 | `reproducibility_assessment` | **Applied (partial execution)** | Pinned commit, toolchain, manifests, CI, PDFs | CR-01, CR-03, CR-10, CR-11, CR-16 |
| M05 | `code_security_review` | **Applied** | Site JS, Lean corpus, GitHub workflow | CR-02, CR-08, CR-09, CR-15, CR-16 |
| M06 | `statistical_validity_review` | **Limited** | No inferential statistics; only descriptive counts and probabilistic existence results | CR-13, CR-17 |
| M07 | `assumption_surfacing_review` | **Applied** | Nine load-bearing premises identified | CR-05, CR-07 |
| M08 | `logical_coherence_review` | **Applied** | Site claims vs. artifacts; release accounting | CR-01, CR-04, CR-05, CR-12 |
| M09 | `citation_integrity_review` | **Applied (sampled)** | 362 URLs, 170 arXiv IDs, 70 "cited, not read" | CR-04, CR-10, CR-11, CR-12, CR-18 |
| M10 | `threat_model_review` | **Applied (model absent)** | No published threat model; derive expected set | CR-04, CR-06, CR-07, CR-08, CR-13, CR-15 |
| M11 | `ethics_and_harms_review` | **Applied** | 169 named individuals, no license, contact PII | CR-04, CR-06, CR-07 |
| M12 | `red_team_review` | **Applied** | Attack this audit's own conclusions | CR-09 + §6 |

**Not applicable:** none of the twelve is wholly inapplicable; M06 is limited because the target makes no empirical statistical inference.

---

## 3. Method applications

### 3.1 M01 — Project Critical Review

**Applicability:** applied. The decision is whether to treat the catalogue as a citable program; the bar is research-preview, not production.

**Evidence used:** `site/about.html:35,37,56`; `site/index.html` OG metadata; root `README.md:16,460,479`; `sources/github/workflow_runs.json`; `sources/github/jobs/*.json`; `sources/github/logs/run-51438228280.log`; `sources/github/repo.json`; `sources/github/releases.json`, `tags.json`, `pulls.json`, `issues.json`; site `assets/results.js`, `assets/papers.js`.

**Map (no judgement).** Purpose: publish autonomously generated mathematical results with Lean proofs. Load-bearing claims: (L1) "Continuable Intelligence autonomously produces mathematical proofs" (`README.md:16`); (L2) "Each entry includes a guide, a research paper and a proof you can check in Lean" (`about.html:37`); (L3) "Our GitHub workflow builds every project" (`about.html:56`); (L4) 202 results in 10 fields across 4 releases; (L5) results "answer or advance questions posed in the work of the mathematicians listed" (`README.md:479`). Architecture: static Firebase-hosted site generated from a git snapshot (`results.js`: "Generated by build-catalogue.cjs from the public Git snapshot"), a single GitHub Actions workflow (`lean.yml`), 202 problem bundles, one contributor account, 15 commits.

**Adversarial pass.**
- L1: unverifiable from artifacts. The only observable process is 15 commits by one account plus 15 workflow runs, with repair pushes after every release (two on 11 Dec: `44bdfc0d`, `7ee92fce`; two on 21 Dec: `9379fbf1`, `e7d8a147`; two on 23 Dec: `37cdde57`, `7b4591f5`). Human engineering is directly evidenced; autonomous mathematical generation is not observable. **CR-05.**
- L2: true for *presence* (202/202 PDFs, 202/202 `GUIDE.pdf`, 202/202 `README.md`, 202/202 `lean/`), but "a proof you can check" fails for at least one project at the cited commit: `ExactGapFamilyTwo` was cancelled at 08:28:53 after starting at 02:41:04 — 347m49s, consistent with the 350-minute job limit (`run-51438228280.log:2690`; `workflow_file_lean.yml:221`), so its build is unverified at `fa9259a`. **CR-01.**
- L3: false as stated. The plan log says "Building 13 of 210 Lake projects; reusing 197 verified projects" (`run-51438228280.log:309`). Reuse is a legitimate incremental-build technique, but "builds every project" is not what the workflow does. **CR-01.**
- L4: arithmetically consistent (45+50+89+18 = 202; per-record dates match), but the 21 Dec release is erased from the public log and all 13 withdrawn results returned by 23 Dec as 9 entries (5 restorations, 3 consolidations covering 7, 1 restructured), so the "+18" of 23 Dec is 9 new + 9 re-releases. **CR-04.**
- L5: supported at record level (169 names match the evidence map exactly; 368 author–result pairs; sampled arXiv links resolve). The *framing* — naming 169 people on a page addressed "to the mathematicians whose questions inspired this collection" — carries an endorsement risk not mitigated by any non-endorsement statement. **CR-07.**

**Constructive pass.** Genuine strengths: the Lean corpus is clean (0 `sorry`, 0 custom axioms, 0 `native_decide`, 230 `#print axioms`); the READMEs are hedged; the site's citation instruction ("include the Git commit you checked", `about.html` cite block) is exactly right; the contact form is honest about what it confirms (`contact.js`: "This status describes browser submission only, never storage or email delivery"). Cheapest fixes per top risk: per-project verification status (retires CR-01), a withdrawal log (CR-04), a non-endorsement line (CR-07).

**Confidence:** high for the artifact-level contradictions (direct log/JSON evidence); medium for the autonomy finding (the claim is about an unobservable process).

**Inference / alternative caution.** "Autonomously produces" may be true of the mathematical content while the commits are engineering; I cannot observe generation. The 197 reused projects were verified at earlier commits with identical build inputs, so "not built at this commit" ≠ "unverified" — the defect is the claim wording plus the one timed-out project, not the reuse itself.

**Next check.** Ask the maintainers for the generation logs (prompts, model, selection) behind one release; re-run `scope=all` at `fa9259a` and record the result.

---

### 3.2 M02 — Research Design Critique

**Applicability:** applied. The "study" is the pipeline: question selection → conjecture → proof → informal statement → Lean formalization → release. Validity dimensions map onto it.

**Evidence used:** `workflow_file_lean.yml` (plan/build logic); `workflow_runs.json`; run logs; `README.md:16,460`; 202 record READMEs (structure: Result / How the proof works / Formal verification / Build); `papers.js` (1267 declarations, 154 open questions); commit messages.

**Design parameters.** Study type: non-randomized, non-registered production pipeline. Sample: 202 results selected by an unknown process. Comparison condition: none (no baseline system, no human-authored control). Outcome measure: a Lean build plus a human-readable note. Stated claim: new results on literature questions, with independent Lean proofs.

**Four-validity table.**

| Dimension | Threat | Evidence | Severity |
|---|---|---|---|
| Internal | Selection: only successes are published; no denominator of attempted/failed conjectures | No registry of abandoned attempts anywhere in repo or site; the only visible failure is the 21 Dec withdrawal | High |
| Internal | Release gate not enforced: publication proceeds on red CI | Run `51430986641` failed on 3 line-length errors; publication continued through 2 cancelled repair runs to `fa9259a` | High |
| Internal | Formalization gap: Lean proves `Statement`, not the informal theorem | 157/202 bundles have `Statement.lean`; the informal→formal mapping is asserted in `lean/README.md`, not independently checked | High (inherent) |
| External | Generalization: results are single theorems in 10 fields, not a capability benchmark | 202 records, 10 broad fields, 9–29 records per field | Medium |
| Construct | "Autonomous" measures the pipeline, not the mathematics; no construct operationalization | `README.md:16` vs `about.html:35` | Medium |
| Construct | "SOTA" is a brand, not a measured comparison | No baseline, no benchmark, no competitor comparison anywhere | Medium |
| Statistical conclusion | No inferential statistics; the relevant error is selection, not Type I | See M06 | Medium |

**Inferential reach.** The design supports: "202 self-contained mathematical claims, each with a Lean-checked formal statement and a human note, produced by an unspecified process." It does **not** support: "autonomous", "state of the art", "every project verified", or "answers open questions" as a class (the corpus itself says "does not decide" in 9 records and "a form, stated by us" in 66).

**Narrowed claim.** "A collection of 202 formalized mathematical results, with per-record provenance and Lean proofs, whose generation process and novelty are not independently documented."

**Confidence:** high for the design facts; medium for the selection-bias inference (absence of a registry is direct, its effect size is not measurable).

**Inference / alternative caution.** A production pipeline need not publish failures; the absence of a failure registry is normal for a research group, not evidence of misconduct. The design critique is that the *claims* outrun the design, not that the design is fraudulent.

**Next check.** A per-release count of attempted vs. published problems, or a statement that only successes are published.

---

### 3.3 M03 — Claim-Evidence Audit

**Applicability:** applied. Claims were extracted from the site pages, root README, and the 202 record summaries, then bound to the evidence actually offered.

**Evidence used:** `about.html:35,37,56`; `index.html` OG/Twitter metadata; `invitation.html:34,44`; `README.md:16,460,479`; `assets/results.js` (202 summaries); `assets/papers.js`; record READMEs; `workflow_runs.json`; run logs.

**Claim–evidence table (load-bearing claims only).**

| # | Claim (source) | Evidence offered | Verdict | Severity |
|---|---|---|---|---|
| C1 | "Continuable Intelligence autonomously produces mathematical proofs" (`README.md:16`) | None at point of claim; commit history shows human repair pushes | **Overclaim** (unverifiable process claim, present tense, unqualified) | High |
| C2 | "Our GitHub workflow builds every project" (`about.html:56`) | Workflow exists; at `fa9259a` it built 13/210, reused 197, cancelled the heaviest | **Overclaim** (false universal) | High |
| C3 | "Each entry includes a guide, a research paper and a proof you can check in Lean" (`about.html:37`) | 202/202 PDF + GUIDE + README + `lean/`; 1 project unverified at the cited commit | **Adequately hedged → overclaim at the margin** (universal with one exception) | Medium |
| C4 | "202 results · 10 fields" (`about.html`, catalogue stats) | `results.js`: 202 records, 10 fields; release counts 45/50/89/18 sum to 202 | **Well-supported** | — |
| C5 | "169" names (`invitation.html:44`) | 169 names in HTML; 169 keys in `papers.js` evidence; 368 pairs | **Well-supported** (count), **unsupported** (that all are question authors) | Low |
| C6 | "These results answer or advance questions posed in the work of the mathematicians listed" (`README.md:479`) | Per-record citations with arXiv/DOI links; 30/30 sampled resolve | **Well-supported at record level**, overbroad as a class | Medium |
| C7 | "We prove a precise form, stated by us, of X" (66 READMEs) | The record README states the form and the source | **Well-supported in the README** | — |
| C8 | The same 66 claims as rendered in the catalogue summary | Summary drops "stated by us" for 68 of 76 hedged records (8 keep it) | **Overclaim at the summary layer** | High |
| C9 | "We did not find X in the literature" (13 records) | A date (24/26 Nov 2026) but no search protocol | **Adequately hedged, weakly supported** | Medium |
| C10 | "SOTA" / "Autonomous mathematical research" (brand, OG title) | No benchmark, no baseline, no peer review | **Unsupported as a comparative claim** | Medium |

**Pattern analysis.** The dominant pattern is **hedge loss on promotion**: the record layer is careful, the summary layer strips the qualifier, and the site layer adds universals ("every project", "each entry"). This is the classic "confidence amplifier" pattern — not fabrication, but a systematic upward drift from evidence to claim. A second pattern is **scope drift**: "we did not find" (a bounded search claim) becomes an unqualified theorem statement in the catalogue.

**Corrections.** C1 → "Continuable Intelligence is being built to produce mathematical proofs autonomously; the results below were produced with this system." C2 → "The workflow builds new and changed projects and reuses verified builds; per-project status at this commit is shown on each result." C3 → "Each entry includes a guide, a note, and a Lean project; build status varies by project." C8 → restore "a form, stated by us, of" in the summary for the 68 affected records.

**Confidence:** high. The hedge-loss metric is computed over all 202 records and spot-checked on four (`tetrablock-parrott-four-by-four`, `almost-periodic-cesaro`, `five-point-fuglede`, `barycenter-support-three`), each of which loses the qualifier in the summary.

**Inference / alternative caution.** A summary is allowed to be shorter than its source; the finding is not that shortening is wrong, but that the specific qualifier carrying the novelty and attribution claim is the thing removed, and it is removed in 68/76 cases — a rate that looks systematic rather than incidental.

**Next check.** Recompute the hedge metric with a second, independent definition of "hedge" (e.g., presence of "of X" attribution) to test robustness.

---

### 3.4 M04 — Reproducibility Assessment

**Applicability:** applied; direct reproduction **not attempted** (bounded by toolchain/network), so the scorecard separates artifact availability from execution.

**Evidence used:** pinned commit JSON; `problems/*/lean/lean-toolchain` (210 files); `lake-manifest.json` (210); `workflow_runs.json`; run logs; PDF/GUIDE/README presence; local `elan` inventory.

**Scorecard.**

| Criterion | Status | Evidence | Tier |
|---|---|---|---|
| Data availability (records, PDFs, guides) | **Available** | 202/202 PDF, 202/202 GUIDE.pdf, 202/202 README, 202/202 `lean/` in the clone | Direct |
| Code availability | **Available** | 4,232 `.lean` files, 210 Lake roots, all in the pinned tree | Direct |
| Environment specification | **Pinned** | 210/210 `leanprover/lean4:v4.33.1`; 210/210 Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`; single direct external dependency | Direct |
| Seed/randomness | **N/A** | No stochastic pipeline in the artifacts; proofs are deterministic | — |
| Build reproducibility (CI) | **Partial / not green at the cited commit** | Run `51438228280` cancelled; 13/210 built, 197 reused, `ExactGapFamilyTwo` cancelled at timeout | Direct |
| Build reproducibility (local) | **Not assessable** | Pinned toolchain absent locally (elan has 4.35.0, 4.36.0); build needs toolchain + Mathlib cache download | — |
| Result match | **Not assessable** | No independent build was run | — |
| PDF/guide presence | **Complete** | 202/202 each | Direct |
| Release provenance | **Weak** | No GitHub releases (`releases.json: []`), no tags (`tags.json: []`); repo created 2026-12-02, first claimed release 2026-11-27 | Direct |
| PDF timestamps | **Inconsistent** | 139/202 fixed at `20251124`, 45 at `20261127`, 10 at `20261222`, 8 at `20261223` | Direct |

**Overall tier:** **partially reproducible** — all inputs are present and pinned, but the cited revision has no green build and no independent build was performed here. Confidence high for availability/pinning, medium for the build claim (log-level evidence only).

**Gap report.** (1) The pinned revision's CI is cancelled, so "reproduced by CI" is false at `fa9259a`. (2) The 197 reused projects are verified only by input-hash match to earlier commits; that is a legitimate technique but not a rebuild. (3) `lake exe cache get` downloads precompiled Mathlib from a third-party cache; the cache is trusted, not verified against source in the workflow (`use-mathlib-cache: "false"` disables the action's cache but the build script still calls `lake exe cache get`). (4) PDF timestamps cannot corroborate publication dates for 139 records.

**Confidence:** high for the inventory; medium for the CI interpretation (the log shows the plan and the cancellation, not the full job output).

**Inference / alternative caution.** The 2025-11-24 PDF epoch is most plausibly a reproducible-build timestamp (`SOURCE_DATE_EPOCH`), not a backdating signal; I record it as an observation with a benign alternative. The missing toolchain locally is an environment fact, not a target defect.

**Next check.** Build one small project (`token-sliding-distances`) in a disposable container with network, record wall time and result; re-run `scope=all` at `fa9259a`.

---

### 3.5 M05 — Code Security Review

**Applicability:** applied. Scope: site JavaScript, Lean corpus, GitHub Actions workflow. Defensive only.

**Evidence used:** `assets/publication.js`, `reader.js`, `actions.js`, `catalogue.js`, `visits.js`, `contact.js`, `pages.js`; `workflow_file_lean.yml`; live response headers; Lean source grep; `MANIFEST.json` 404s.

**Trust boundaries.** (1) Generated catalogue data → DOM via `innerHTML`; (2) third-party Google Tag Manager after consent; (3) contact form → `docs.google.com`; (4) GitHub Actions token in the plan job; (5) PR-triggered Lean builds; (6) Mathlib cache download.

**Findings.**
- **No CSP, no `X-Frame-Options`, no `Permissions-Policy`** on either origin (`curl -sI` shows only HSTS, `X-Content-Type-Options`, `Referrer-Policy`). The site renders generated HTML via `innerHTML` in `publication.js:13-33`, `reader.js:28`, `actions.js:13`. The escaping is careful — `esc()` escapes `& < > "` (`publication.js:4`), links are protocol-restricted to http/https (`publication.js:28`), KaTeX runs with `trust:false` (`publication.js:10`) — but a single missed interpolation would be unmitigated without CSP. **CR-08.**
- **No `/.well-known/security.txt`** (404 in `MANIFEST.json`); no `SECURITY.md` in the repo; no disclosure contact on the site. **CR-15.**
- **Workflow hygiene is good:** actions pinned by SHA (`actions/checkout@11bd7190…`, `leanprover/lean-action@38fbc41a…`), `permissions: contents: read, actions: read` (`workflow_file_lean.yml:14-16`), `persist-credentials: false` (:33, :229), no `pull_request_target`, no secrets, `use-github-cache: "false"` (:260). PR-triggered `lake build` of untrusted Lean code is a code-execution surface, but with a read-only token and ephemeral runner the blast radius is low. **No finding beyond info.**
- **Log-parsing trust in the incremental cache:** `finished_projects` parses run logs with `re.findall(r"^\S+Z group (\d+): (problems/[^\r\n]+)", log, re.M)` (`workflow_file_lean.yml:139`) and marks those paths verified (`:145`). The plan prints paths with `", ".join(...)` (`:211`) from `git ls-tree`; a path containing a newline could inject a fake group line. Requires push access to `main` — the same trust level as editing the workflow — so this is a self-attack, not an escalation. **CR-09 (low).**
- **Lean corpus is clean:** 0 `sorry`, 0 `admit` tactics (20 matches are prose), 0 custom `axiom`/`opaque`/`constant` declarations (6 matches are prose), 0 `native_decide` (44 matches are comments documenting its absence), 583 `decide +kernel`, 230 `#print axioms`. No `unsafe` code (8 matches are prose). **CR-18 (strength).**
- **`external()` does not validate the URL protocol** (`publication.js:6`); it escapes but accepts any scheme. All inputs are first-party generated data, so this is info-level, not a finding.

**Confidence:** high for headers and workflow facts; medium for exploitability of the `innerHTML` surface (requires data compromise or supply-chain).

**Inference / alternative caution.** Static-site XSS without a data-injection path is theoretical; the finding is about defense-in-depth and the absence of a control, not a live exploit.

**Next check.** Add a CSP report-only header and observe violations for a week; add `security.txt`.

---

### 3.6 M06 — Statistical Validity Review

**Applicability:** **limited**. The target makes no empirical statistical inference: no hypothesis tests, no p-values, no confidence intervals, no sampling. Applying the full apparatus would be a category error. What transfers is **statistical conclusion validity** at the program level and the descriptive-count audit.

**Evidence used:** `results.js` (202 records, 10 fields, release counts); `papers.js` (1267 declarations, 154 open questions); record READMEs (probabilistic claims); `workflow_runs.json`.

**Descriptive counts (audited, all pass).** 202 records; field distribution 28/12/23/27/20/29/21/24/9/9 = 202; release counts 45/50/89/18 = 202; 169 names = 169 evidence keys; 368 author–result pairs; 206 edges. No arithmetic inconsistency.

**Program-level statistical-conclusion threats.**
1. **No denominator.** The pipeline publishes successes; the number of attempted and failed conjectures is nowhere recorded. The publication-bias analogue is direct: the observed 202 is a selected sample of unknown size. **CR-17.**
2. **No independent replication.** 0 stars, 0 forks, 0 issues, 0 PRs, one branch, one contributor (`repo.json`, `pulls.json`, `issues.json`). No external party has checked any result. **CR-13.**
3. **Probabilistic existence without rates.** A few results are probabilistic existence proofs — e.g., "such unitaries exist by a Haar-measure count, without explicit matrices or a rate" (`triangular-two-paving-limit` README) and "almost surely" limits for GUE tuples (`wigner-dilation-bounds`). These are mathematical, not empirical, and the no-rate limitation is disclosed. **No finding.**
4. **Multiple comparisons:** not applicable — no family of tests.

**Corrected inference.** The counts support "202 records exist and are internally consistent." They do not support any rate, prevalence, or capability claim. Any statement of the form "the system solves X% of open problems" would be unsupported by this evidence.

**Confidence:** high for the counts; medium for the selection-bias inference (absence of a registry is direct; its magnitude is unmeasurable).

**Inference / alternative caution.** A research group is not obliged to publish failures; the finding is that the *program-level* claims (autonomy, SOTA) are capability claims that would require a denominator, and none is offered.

**Next check.** A published count of attempted problems per release, or an explicit statement that only successes are reported.

---

### 3.7 M07 — Assumption Surfacing Review

**Applicability:** applied. Nine load-bearing premises were surfaced from the gap between claims and stated evidence.

**Evidence used:** site pages, root README, record READMEs, workflow, repo metadata.

| # | Assumption ("this argument assumes that …") | Role | Support | Risk |
|---|---|---|---|---|
| A1 | A dated "we did not find" search establishes novelty | Critical | **Weak** — 13 dated claims, no protocol, no databases, no queries | High |
| A2 | A Lean proof of `Statement` establishes the informal theorem | Critical | **Medium** — 157/202 have `Statement.lean`; mapping asserted, not independently checked | High (inherent) |
| A3 | "SOTA PROJECT" is a stable, accountable research identity | Critical (for citation) | **Weak** — domain created 2026-12-23, repo 2026-12-02, no named humans, no affiliation, no license | High |
| A4 | Listing 169 authors implies only attribution, not endorsement | Supporting | **Weak** — no non-endorsement statement; disclaimer covers name collisions only (`invitation.html`) | Medium |
| A5 | A green workflow badge means the collection is verified | Critical | **Contradicted** — green run with 0 builds; pinned run cancelled | High |
| A6 | Reused builds are equivalent to rebuilt ones | Supporting | **Medium** — input-hash match over toolchain + manifest + all files; sound technique, not a rebuild | Medium |
| A7 | The Lean kernel and Mathlib are correct | Supporting | **Strong** — small trusted kernel, large community, pinned rev | Low |
| A8 | "Questions from the research literature" are the cited papers | Supporting | **Medium** — 269 arXiv links resolve in sample; some questions come via `formal-conjectures` (9) and `openai/math` (3) | Medium |
| A9 | Weekly cadence is sustainable | Peripheral | **Weak** — 4 releases in 27 days, then a 12-day gap (11→23 Dec) | Low |

**Most dangerous:** A5 (contradicted), A1 (novelty), A3 (identity), A2 (formalization gap). A5 and A1 are cheaply falsifiable by an adversary; A3 is cheaply impersonated.

**Confidence:** high for the register (each assumption is tied to a passage); medium for the risk ranking.

**Inference / alternative caution.** A2 is inherent to all formalization projects, not a defect specific to this one; the finding is that the site does not state the formalization-gap caveat, while individual `lean/README.md` notes partially do.

**Next check.** Read three `lean/README.md` notes against their `Statement.lean` and the informal theorem to estimate the gap.

---

### 3.8 M08 — Logical Coherence Review

**Applicability:** applied. The site and README form an argument: "we have a workflow → every project is built → every proof is checkable → the results are verified."

**Evidence used:** `about.html:37,56`; `README.md:16,460`; `results.js` releases; `workflow_runs.json`; run logs; git trees.

**Argument map (Toulmin).**
- Claim: the catalogue is a verified body of autonomous mathematical research.
- Data: 202 records; Lean projects; a workflow; 4 releases.
- Warrant (hidden): a workflow that exists and sometimes passes verifies every project at the cited revision.
- Backing: the badge; "Lean 4.33.1".
- Qualifier: none on the site; "we aim" on the README for cadence only.
- Rebuttal: none stated.

**Fallacies / breaks.**
1. **False universal / hasty generalization.** "builds every project" from "a workflow builds changed projects". Direct contradiction at `run-51438228280.log:309`.
2. **Equivocation on "autonomous".** `about.html:35` "Our goal is fully autonomous" (aspiration) vs `README.md:16` "autonomously produces" (achievement) vs OG title "Autonomous mathematical research" (present-tense brand). Three different strengths of the same term.
3. **Incomplete enumeration presented as complete.** The publication log lists 4 releases and omits the withdrawn 21 Dec release; the 23 Dec "+18" counts 9 re-releases as new, and the 5 restored records carry a reset 2026-12-23 date. A reader infers a monotone history of 202 new results. **CR-04.**
4. **Green-by-construction gate.** A `success` conclusion with the build job skipped (`run-50964215943`) treats "nothing to do" as "verified". **CR-02.**
5. **Attribution elision.** The summary layer states theorems without the "of X, stated by us" qualifier, so the reader cannot tell which part is new. **CR-12.**

**Coherence verdict:** **Invalid-but-restorable.** The record layer is coherent; the collection layer is not. Restoring it requires only claim edits plus a withdrawal log — no new mathematics.

**Confidence:** high. Each break is bound to a line or a run.

**Inference / alternative caution.** The site may intend "builds every project" as "the workflow covers every project over time", not "at every commit". Even on that reading, the pinned commit's cancelled group and the 197 reused projects make the sentence misleading at the point where the site invites verification.

**Next check.** Ask the maintainers to state the intended quantifier for "every project".

---

### 3.9 M09 — Citation Integrity Review

**Applicability:** applied, sampled. The corpus cites 362 URLs (269 arXiv, 37 DOI, 24 GitHub, 12 erdosproblems.com, plus others); 170 distinct arXiv identifiers.

**Evidence used:** record READMEs; `papers.js` evidence map; live arXiv HEAD checks (36 identifiers: 6 targeted + 30 random); `MANIFEST.json`; `publication.js` citation builder.

**Results.**
- **Existence:** 36/36 sampled arXiv identifiers return HTTP 200 (including future-dated `2609.37698`, `2611.10136`, `2609.39711`). No fabricated citation found in the sample.
- **Accuracy:** spot-reads of `tridisc-tetrablock-least-size-three` and `zaremba-bound-five-powers-of-seven` show the cited source's claim quoted and the version history disclosed (e.g., "Version 1 … gave an infinite-dimensional example; versions 2 and 3 remove the section on failure"). This is above-average citation practice.
- **Disclosed weakness:** 70 READMEs say a source is "cited, not read". That is honest, but it means the authors' citation is second-hand for those items; a reader relying on them inherits an unverified link. The disclosure converts a hidden weakness into a visible one — a strength of practice, a limit of evidence.
- **Provenance gap:** citations are by title + "SOTA PROJECT" + commit; there are no DOIs, no ORCIDs, no GitHub releases, no tags (`releases.json: []`, `tags.json: []`). A citation to one of the 8 absorbed or restructured 21 Dec identifiers would point to a commit where the path no longer exists; a citation to one of the 5 restored identifiers resolves but the prose changed. **CR-04, CR-11.**
- **Attribution loss at the summary layer:** 68/76 hedged records lose "stated by us" in the catalogue summary; `tetrablock-parrott-four-by-four` loses the attribution to Mandal and Ray entirely. **CR-12.**
- **PDF metadata:** 139/202 carry a fixed `20251124` creation date, before the repo existed; all 202 name "SOTA PROJECT" as author. **CR-10.**

**Overall integrity rating:** **accurate-but-incomplete**. No fabrication or distortion detected in the sample; the weaknesses are provenance (no versioned release), disclosure-dependent accuracy (70 "cited, not read"), and summary-level attribution loss.

**Confidence:** high for the sampled existence checks and the computed hedge metric; medium for accuracy (two records read closely, not 202).

**Inference / alternative caution.** A 21% sample with 0 failures does not prove the other 134 identifiers resolve; the 95% upper bound on the failure rate is roughly 8–10%.

**Next check.** Resolve all 170 arXiv identifiers and all 37 DOI links; compare 20 record summaries against their READMEs for attribution loss.

---

### 3.10 M10 — Threat Model Review

**Applicability:** applied — **no threat model exists** (no `SECURITY.md`, no security page, no `security.txt`), so the expected set is derived independently and compared to an empty declared set.

**Evidence used:** site pages; `robots.txt`; `MANIFEST.json`; `contact.html`; `visits.js`; `workflow_file_lean.yml`; `repo.json`; DNS/WHOIS in `network.txt`.

**Derived actors.** Readers; citing researchers; journalists; AI crawlers and benchmark builders; maintainers/operator; impersonators; vandals; competitors; the named 169 authors (as potentially affected parties).

**Derived surfaces.** Static site (5 pages + generated research pages); client JS; Google Tag Manager; Google Forms; GitHub repo, issues, PRs; DNS/domain; the `sotaresearch-org.web.app` duplicate origin; PDFs; Lean toolchain and Mathlib cache; the Actions token.

**Gap table.**

| Dimension | Gap | Evidence | Severity |
|---|---|---|---|
| Actors | No impersonation model for a pseudonymous brand | "SOTA PROJECT" is the only author identity; domain 2 days old at snapshot; no affiliation | High |
| Surfaces | Duplicate origin `sotaresearch-org.web.app` serves identical content (same ETag) | `curl -sI` both origins; `README.md:18` links the web.app URL | Medium |
| Surfaces | AI crawler policy is a `robots.txt` only; no license to govern training use | `robots.txt` blocks 10 training bots, allows search bots; no license | Medium |
| Assumptions | "Readers will check the commit" — the site's own citation advice | `about.html` cite block | Medium |
| Mitigations | No `security.txt`, no disclosure policy, no CSP | `MANIFEST.json` 404; headers | Medium |
| Mitigations | No withdrawal/supersession notice | `results.js` releases; git history only | High |
| Mitigations | No non-endorsement statement for named authors | `invitation.html` | Medium |
| Trust boundary | PR-triggered Lean builds execute untrusted code with a read-only token | `workflow_file_lean.yml:3-5,14-16` | Low |
| Trust boundary | Log-parsed verification cache | `workflow_file_lean.yml:139-145` | Low |

**Scope recommendation.** Expand the model to include (a) impersonation of the "SOTA PROJECT" identity, (b) AI benchmark ingestion, (c) the duplicate origin, (d) the named-author relationship. These are the surfaces a technically-oriented model would omit.

**Confidence:** high for the gaps (each is an absence bound to a file or header); medium for the severity of impersonation (no incident evidence).

**Inference / alternative caution.** A young project may simply not have written its threat model yet; the finding is the absence and its consequences, not bad faith.

**Next check.** Search for look-alike domains and GitHub orgs using the same name; monitor for 30 days.

---

### 3.11 M11 — Ethics and Harms Review

**Applicability:** applied. Frameworks used: consequentialist, deontological (consent/duty), rights-based (reputation, privacy).

**Evidence used:** `invitation.html:34,44`; `contact.html`; `visits.js` privacy text; `repo.json`; record READMEs; `robots.txt`.

**Harm register.**

| Harm | Affected party | Likelihood | Severity | Evidence | Mitigation |
|---|---|---|---|---|---|
| Implied endorsement of a pseudonymous project | 169 named mathematicians | Possible | Moderate | Names listed "whose questions inspired this collection"; no non-endorsement line | Add explicit non-endorsement statement |
| Misattribution / name collision | Named individuals | Possible | Minor–moderate | Disclaimer covers collisions only ("same initials and surname may refer to different people") | Link each name to the specific paper |
| Citation of a re-release as new, or citation rot for an absorbed identifier | Readers, citing researchers | Likely (invisible withdrawal) | Moderate | 9 of the 18 "23 Dec" records are re-releases; 8 absorbed/restructured identifiers no longer resolve; replacements silent | Publish withdrawal log; mark supersession in READMEs; count re-releases separately |
| Reuse without permission | Readers, archivists, AI builders | Likely | Moderate | No license; repo `license: null` | Add license |
| Contact PII to a third party | People who write in | Possible | Minor | Google Forms action; privacy text says fields go to Google Forms | Keep; add retention statement |
| Benchmark contamination / capability inflation | AI evaluation community | Possible | Moderate | "Autonomous" claim; 202 formal proofs; no benchmark caveat | State that the collection is not a benchmark |
| Flooding the literature with unpeer-reviewed claims | Field | Possible | Moderate | 202 results in 27 days; no peer review | Label as preprints; invite review |

**Framework analysis.** Consequentialist: the largest expected harm is citation of withdrawn or overclaimed results, because the site's promotion layer strips hedges and hides withdrawal. Deontological: naming 169 people without a non-endorsement statement risks treating them as means to credibility; the duty to attribute is mostly met, the duty to avoid implied association is not. Rights-based: reputation interest of named authors; privacy interest of contact-form users (partially protected — no-referrer, consent-gated analytics, 30-day log retention stated).

**Dual-use.** The capability (autonomous theorem generation) is not obviously weaponizable; the meaningful uplift is **epistemic** — a system that produces plausible formal proofs at volume can be used to claim priority or to inflate AI capability benchmarks. That is distal misuse, low likelihood, moderate severity.

**Recommendation:** **GO-WITH-CONDITIONS** for publication, with conditions: non-endorsement statement, license, withdrawal log, benchmark caveat.

**Confidence:** high for the absences; medium for likelihood/severity estimates (no incident data).

**Inference / alternative caution.** Public authorship is public; listing authors of cited papers is normal scholarly practice. The finding is the *absence of a non-endorsement statement* on a page addressed directly to those authors, not the listing itself.

**Next check.** Ask whether any named author has been contacted; check for complaints in issues (none exist).

---

### 3.12 M12 — Red-Team Review

**Applicability:** applied. Adversary profile: a skeptical mathematician or competitor who wants to show the catalogue is overclaimed; capability: reads the repo, runs the workflow, checks citations; access: public; risk tolerance: high (public criticism).

**Artifact map (targets):** L1 autonomy, L2 universal entry completeness, L3 universal build, L4 release counts, L5 author list, plus the badge and the "Lean 4.33.1" stat.

**Attack surface (all five dimensions probed).**
- **Logical:** L3 is falsified by one log line; L1 is unfalsifiable and therefore rhetorically attackable; L4 is falsified by the missing 21 Dec release. **Findings CR-01, CR-04, CR-05.**
- **Operational:** the release gate is not enforced (publish on red CI); the heaviest project times out; a deletion-only commit is green with 0 builds. **CR-02, CR-03.**
- **Technical:** no CSP; log-parse trust; duplicate origin; no security.txt. **CR-08, CR-09, CR-15.**
- **Informational:** the summary layer strips hedges, so a critic can quote a catalogue summary against the record README — a high-leverage, cheap attack. **CR-12.**
- **Reputational:** pseudonymous identity + 2-day-old domain + no license + no peer review = a ready-made "who is behind this?" attack. **CR-06, CR-07, CR-13.**

**Compounding chains.**
1. CR-12 (hedge loss) + CR-04 (invisible withdrawal) → a critic quotes a re-release as a new result, or cites an absorbed identifier that now 404s → reputational damage that is hard to reverse because the site offers no correction surface.
2. CR-01 (universal build claim) + CR-02 (green-with-zero-builds) → "the badge is meaningless" → undermines the one strong claim (Lean verification) that the project actually earns.
3. CR-06 (no license) + CR-07 (named authors) → an AI benchmark ingests the corpus and attributes it to the named authors → both the project and the authors are harmed.

**Scores (exploitability × impact, 1–5).** CR-01: 5×4 = 20 (critical). CR-12: 5×4 = 20 (critical). CR-04: 4×4 = 16 (critical). CR-02: 4×3 = 12 (high). CR-03: 4×3 = 12 (high). CR-05: 3×3 = 9 (high). CR-06: 4×3 = 12 (high). CR-07: 4×3 = 12 (high). CR-08: 3×3 = 9 (high). CR-13: 4×3 = 12 (high). *These are red-team priority bands (exploitability × impact against the modeled critic), not the severity column in §4: a critical band means a cheap, high-impact attack, not that the finding is a critical defect.*

**Inherent vs. remediable.** All ten are **remediable** by claim edits, a withdrawal log, a license, a non-endorsement line, and a CSP. None requires abandoning the approach. The one **inherent** risk is the formalization gap (A2) — no mitigation short of independent statement review removes it.

**Adversarial narrative (in the critic's voice).** "They say every project is built; at their own cited commit the workflow built 13 of 210 and cancelled the hardest one. They say the badge is green; the green run built nothing. They say 202 results; one release vanished and the replacements don't say so. They say 'stated by us' in the README and drop it in the catalogue. They name 169 mathematicians and never say those people haven't endorsed them. And there is no license, so you may not even reuse the proof they invite you to check."

**Attack on this audit's own conclusions (required).**
- *Against CR-01:* input-hash reuse is how Bazel/Nix work; "not rebuilt" is not "unverified". **Concede:** the reuse is sound; the finding narrows to the claim wording plus the one timed-out project. Severity stays high because the sentence is a universal.
- *Against CR-02:* a deletion-only commit legitimately has nothing to build; the green is vacuous, not deceptive. **Concede:** the defect is that the badge cannot distinguish "verified" from "nothing to verify". Medium, not high, for deception; high for gate design.
- *Against CR-03:* the failures were style-lint, not proof failures; the mathematics was not invalidated. **Concede:** severity is about release gating, not correctness. High is still right because the gate did not gate.
- *Against CR-04:* the withdrawal is in git history, and the site tells readers to cite the commit they checked. **Concede:** discoverability, not concealment. High for citation risk, medium for intent.
- *Against CR-05:* "autonomously produces" may be true of the mathematics; the commits are engineering. **Concede:** I cannot observe generation; the finding is unverifiability, not falsity. Medium.
- *Against CR-12:* a summary may legitimately compress; the README is one click away. **Concede:** compression is fine; removing the specific novelty/attribution qualifier in 68/76 cases is the finding, and it is measured, not asserted.
- *Against the whole audit:* I read two records closely and sampled 36 links; the rest is aggregate. **Concede:** the confidence ratings reflect this; the top findings rest on direct log/JSON/tree evidence, not on the sample.

**Go/no-go (red-team):** **GO-WITH-CONDITIONS** — all critical findings are remediable; the conditions are the five fixes in §5.

**Confidence:** high for the top three chains (direct evidence); medium for the reputational chain (no incident data).

**Next check.** Run the adversarial narrative past an independent reviewer and see which claims they can falsify with one command.

---

## 4. Findings table

| ID | Finding | Severity | Confidence | Methods | Evidence refs |
|---|---|---|---|---|---|
| **CR-01** | "Our GitHub workflow builds every project" is false at the cited revision: 13/210 Lake roots built, 197 reused, and `ExactGapFamilyTwo` cancelled at the 350-min timeout, so the pinned run is not green and one entry's Lean project is unverified at `fa9259a`. | High | High | M03, M04, M08 | `site/about.html:56`; `sources/github/workflow_runs.json` run 51438228280 (`conclusion: cancelled`); `logs/run-51438228280.log:309-310,2690`; `jobs/51438228280.json` (group 1 cancelled); `workflow_file_lean.yml:221` |
| **CR-02** | A `success` workflow run can verify nothing: the 21 Dec withdrawal commit `e18ec6c6` is green with the build job skipped and `count=0`, so the badge cannot distinguish "verified" from "nothing to verify". | High | High | M01, M05, M08 | `workflow_runs.json` run 50964215943 (`success`); `jobs/50964215943.json` (build skipped); `logs/run-50964215943.log` ("scope: 13 project(s) changed", `count` set, no build) |
| **CR-03** | The 23 Dec publication sequence never had a fully green run: the first publish `00d80073` failed on three 100-character lint errors, two repair pushes were cancelled, and the final pinned run is cancelled. | High | High | M02, M03, M04 | `logs/run-51430986641.log:1378,1388,2822`; commits `00d80073`, `37cdde57`, `7b4591f5`, `fa9259a`; `workflow_runs.json` runs 12–15 |
| **CR-04** | The 21 Dec release of 13 results was withdrawn and erased from both public release surfaces (README log and site `releases` array); all 13 returned by 23 Dec as 9 entries — 5 same-path restorations (`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `ppt-squared-four-cptp-bridge`), 3 consolidations covering 7 bundles (`g1-stability-and-zames-falb` ×3, `harmonic-valence-quadratic-pencils` ×2, `pair-mortality-rational-parameters` ×2), and 1 restructured/strengthened (`symmetrized-tridisc-parrott-four-by-four` → `tridisc-tetrablock-least-size-three`) — so nothing remains withdrawn. But no README or consolidated study discloses the withdrawal or supersession; the site's "+18" of 23 Dec implies 18 new results when 9 are re-releases; the 5 restored records carry a reset 2026-12-23 date; and re-publication deleted the explicit "the restriction is ours" caveat in 4 of the 5 restored READMEs. | High | High | M08, M09, M10, M11 | commit `e18ec6c6` message; `audits/github-history-and-ci.md` §1.3 (13→9 mapping, blob-level), §1.4 (9 new + 9 re-releases), §1.5 (caveat removal); `results.js` releases (4 entries, no 21 Dec); `git ls-tree b520eda5` vs `e18ec6c6` (13 absent); 0 READMEs disclose withdrawal/supersession |
| **CR-05** | "Continuable Intelligence autonomously produces mathematical proofs" (present tense, unqualified) conflicts with the site's own "Our goal is fully autonomous" and with repair pushes after every release (two each on 11, 21, and 23 Dec); autonomy is unverifiable from artifacts. | Medium | Medium | M03, M07, M08 | `README.md:16`; `site/about.html:35`; `index.html` OG title; commits `44bdfc0d`, `7ee92fce`, `9379fbf1`, `e7d8a147`, `37cdde57`, `7b4591f5` |
| **CR-06** | No license on 202 notes, 202 PDFs, or 4,232 Lean files: `repo.json` `license: null`, no `LICENSE` in the clone; READMEs mention only third-party licenses (Mathlib Apache-2.0, openai/math Apache-2.0). | Medium | High | M11, M10 | `sources/github/repo.json`; clone root listing; `problems/tridisc-tetrablock-least-size-three/README.md:77` |
| **CR-07** | 169 named mathematicians are listed as "the mathematicians whose questions inspired this collection" with no non-endorsement statement; the disclaimer covers only name collisions; the contact form sends name/email/message to Google Forms. | Medium | High (absence) / Medium (harm) | M11, M10, M07 | `site/invitation.html:34,44`; `site/contact.html` form action; `assets/visits.js` privacy text; 169 = 169 evidence keys |
| **CR-08** | No CSP, `X-Frame-Options`, or `Permissions-Policy` on either origin; the site renders generated HTML via `innerHTML` and loads third-party gtag after consent; the `web.app` duplicate origin serves identical content (same ETag). | Medium | High (headers) / Medium (exploitability) | M05, M10 | `curl -sI` both origins; `assets/publication.js:4,10,13-33`; `assets/visits.js:30-60`; `README.md:18` |
| **CR-09** | The incremental-verification cache trusts log-parsed group lines (`re.findall(r"^\S+Z group (\d+): (problems/…)")`), so a crafted path could mark a project verified without building; requires push access, so self-attack only. | Low | Medium | M05, M12 | `workflow_file_lean.yml:139,145,211` |
| **CR-10** | PDF provenance is inconsistent: 139/202 PDFs carry a fixed `20251124` creation date (before the repo existed), 45 `20261127`, 10 `20261222`, 8 `20261223`; all name "SOTA PROJECT" as author. | Low | High (counts) / Low (adverse) | M04, M09 | `strings` `CreationDate` counts over 202 PDFs; PDF `/Author` metadata |
| **CR-11** | Release provenance is unverifiable from the repo: no GitHub releases (`[]`), no tags (`[]`), repo created 2026-12-02 while the first claimed release is 2026-11-27; citation is by commit only. | Medium | High | M09, M04, M08 | `releases.json`; `tags.json`; `repo.json` `created_at`; `commits.json` first commit `dc2042a7` (2026-12-02T22:01:36Z) |
| **CR-12** | The catalogue summary layer drops the "stated by us" novelty/attribution hedge for 68 of the 76 records that carry it in their README (8 keep it); e.g., `tetrablock-parrott-four-by-four` loses the attribution to Mandal and Ray entirely. A second, record-level instance: re-publication deleted the explicit "the restriction is ours" caveat in 4 of the 5 restored READMEs (`borcea`, `bordered-horn`, `casas-alvero`, `ppt-squared-four-cptp-bridge`). | High | High | M03, M09, M08 | computed over `results.js` + 202 READMEs; spot-checks `tetrablock-parrott-four-by-four`, `almost-periodic-cesaro`, `five-point-fuglede`, `barycenter-support-three`; `audits/github-history-and-ci.md` §1.5 |
| **CR-13** | No peer review, no independent replication, no external engagement: 0 stars, 0 forks, 0 issues, 0 PRs, 1 branch, 1 contributor; "SOTA" and "Autonomous" are brand claims with no benchmark or baseline. | Medium | High (absence) / Medium (impact) | M01, M06, M10 | `repo.json`; `pulls.json`; `issues.json`; `branches.json`; `contributors.json`; site OG metadata |
| **CR-14** | Novelty claims ("we did not find X") are dated (24/26 Nov 2026) but have no search protocol, databases, or queries, so they are not reproducible. | Medium | High (absence) | M02, M03 | 13 record READMEs with "we did not find"; e.g., `barycenter-support-three` ("search of 26 November 2026") |
| **CR-15** | No `/.well-known/security.txt` (404), no `SECURITY.md`, no disclosure policy, no published threat model. | Low | High | M10, M05 | `sources/site/MANIFEST.json` 404 entry; clone root (no `SECURITY.md`) |
| **CR-16** | Direct reproduction requires a non-default toolchain and a Mathlib cache download: the pinned `v4.33.1` is not installed locally (only 4.35.0/4.36.0), and `lake exe cache get` trusts a third-party cache. | Low | High | M04, M05 | local `elan toolchain list`; 210/210 `lean-toolchain`; 210/210 Mathlib rev `0df444a3`; `README.md` verify block |
| **CR-17** | No denominator of attempted/failed investigations: only successes are published, and the only visible failure is the 21 Dec withdrawal, so the 202 is a selected sample of unknown size (publication-bias analogue). | Medium | Medium | M06, M02 | no registry anywhere in repo/site; `workflow_runs.json` shows repair, not abandonment |
| **CR-18** | **Strengths:** 0 `sorry`, 0 custom axioms, 0 `native_decide`, 583 `decide +kernel`, 230 `#print axioms`, 210/210 toolchain and Mathlib pins, 70 "cited, not read" disclosures, 13 dated novelty claims, 30/30 sampled arXiv links resolve, 202/202 PDF+GUIDE+README+Lean present. | Info | High | M03, M04, M09, M05 | grep counts over 4,232 `.lean` files; `lean-toolchain`/`lake-manifest.json` counts; README phrase counts; arXiv HEAD checks |

**Severity distribution:** 5 high (CR-01, CR-02, CR-03, CR-04, CR-12), 8 medium (CR-05, CR-06, CR-07, CR-08, CR-11, CR-13, CR-14, CR-17), 4 low (CR-09, CR-10, CR-15, CR-16), 1 info (CR-18). No critical: no finding shows a headline mathematical result to be false; the failures are claim, gate, provenance, and transparency failures.

---

## 5. Recommendation and conditions

**GO-WITH-CONDITIONS** for using individual results; **NO-GO** for the collection-level claims as stated.

Conditions for a reader/citing researcher:
1. Cite the specific commit and build the specific project; do not rely on the badge.
2. Read the record README, not the catalogue summary, for the novelty and attribution qualifiers.
3. Check the git history for withdrawal before citing a 21 Dec result.

Conditions for the maintainers (in order of cost-effectiveness):
1. **Per-project verification status** at the cited commit; re-run or mark `exact-query-all-gaps`.
2. **Withdrawal/supersession log** on the site and in the eight consolidated READMEs.
3. **Non-endorsement statement** on `invitation.html`.
4. **License** (CC BY 4.0 notes/PDFs; Apache-2.0 Lean) and **`security.txt`**.
5. **CSP** header; **restore the "stated by us" qualifier** in the 68 affected summaries.

---

## 6. Limitations, alternatives, next checks

**Limitations.** No Lean build; 21% arXiv sample; two READMEs read closely; no access to generation logs; no incident data for the ethics/threat estimates; the GitHub snapshot is point-in-time. The hedge-loss metric uses a regex over the README opening; a second definition could shift the count by a few records.

**Credible alternatives preserved.**
- The cancelled pinned run may be a CI capacity problem, not a proof problem (the log shows a timeout, not a Lean error).
- The 197 reused projects may be genuinely verified at earlier commits with identical inputs (input-hash matching is sound).
- The 2025-11-24 PDF epoch is most likely a reproducible-build setting.
- The missing 21 Dec release is documented in git history, which the site tells readers to consult.
- "Autonomously produces" may be true of the mathematical content; the engineering commits do not falsify it.

**Next discriminating checks.**
1. Re-run `scope=all` at `fa9259a`; record whether `ExactGapFamilyTwo` completes.
2. Resolve all 170 arXiv IDs and 37 DOIs; compare 20 summaries to their READMEs.
3. Read three `lean/README.md` notes against `Statement.lean` and the informal theorem to size the formalization gap.
4. Ask the maintainers for the generation logs behind one release, and for the intended quantifier of "every project".
5. Monitor for look-alike domains/orgs for 30 days.

---

## 7. Machine-readable mirror

See `method-reports/critical-review.json` for the same coverage log, findings, severities, confidences, method IDs, evidence references, limitations, and next checks in JSON.
