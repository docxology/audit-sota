# Methodology — CogSecSkills audit of the SOTA RESEARCH catalogue

**Audit date:** 2026-12-24 (America/Los_Angeles; evidence snapshots 2026-12-25 UTC)
**Target:** `https://sotaresearch.org/catalogue.html` and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Audit repository** [docxology/audit-sota](https://github.com/docxology/audit-sota)
**Errata:** red-team corrections to this methodology and the audit figures are authoritative in [`ERRATA.md`](ERRATA.md).

## 1. Question and boundaries

The audit asks what is verifiably true about the SOTA RESEARCH catalogue, its formal
artifacts, publication history, trust claims, site/entity provenance, and cited
literature — and where public evidence does not support the presentation.

It is a **defensive, read-only provenance and cognitive-security audit**. It does not:
- contact the operator, submit the contact form, or interact with any third party;
- attempt to access private systems, credentials, or personal data;
- adjudicate mathematical truth beyond checking formal statements statically and
  checking that cited sources exist and match their citations;
- infer intent, protected traits, or private identity beyond public records.

Every claim in the reports is labelled as observed, derived, inferred, or unknown.
Negative findings (e.g., no evidence of astroturfing, no evidence the withdrawal
concealed a proof failure) are stated as explicitly as positives.

## 2. Evidence collection and chain of custody

| Source | Acquisition | Pinning / integrity |
|---|---|---|
| Website pages, scripts, assets | `scripts/snapshot_sources.py` fetched `index.html`, `about.html`, `catalogue.html`, `invitation.html`, `contact.html`, 20 assets, `robots.txt`, `sitemap.xml`, the `sotaresearch-org.web.app` mirror, DNS/WHOIS/TLS metadata | `sources/site/MANIFEST.json` records URL, UTC fetch time, HTTP status, bytes, SHA-256. 27/27 saved files re-hash clean. Three extra referenced assets (contact.js/css, pages.js, KaTeX) were not saved at snapshot and were checked live by the site auditor. |
| GitHub API | `gh api` snapshots into `sources/github/`: `repo.json`, `commits.json`, `workflow_runs.json`, `jobs/*.json` (15 runs), `logs/run-*.log` (7 decisive runs, hashes in `logs/MANIFEST.json`), `pinned_commit.json`, `workflow_file_lean.yml`, `contributors.json`, `branches.json`, `tags.json`, `releases.json`, `issues.json`, `pulls.json` | API responses are the observed state at fetch time; logs are the GitHub Actions receipts. 7/7 log hashes re-verified by OSINT audit. |
| Source repository | Full clone of `continuable-intelligence/continuable-intelligence-mathematical-results` into `/Volumes/GitVault/Local/tmp/sota-source` (read-only), HEAD `fa9259a…`; 15 commits, 5,684 blobs, 187.1 MB, tree `ad6a2adb53f24cebe37bbd030cd6cf1b0f4bd622` | Site `catalogueData.commit` equals clone HEAD. `data/source_manifest.json` records commit, tree, and counts. `data/file_inventory.json` records all blobs and sizes. |
| Site data | Parsed `results.js` (catalogueData) and `papers.js` (paperData) exactly via Node VM into `data/catalogue.json`, `data/papers.json` | SHA-256 of both JS files recorded in `data/source_manifest.json`. 202 records, 169 authors, 4 releases, 10 fields, 202 papers, 206 edges. |
| Citation metadata | Live read-only queries to arXiv API (batched), Crossref, DataCite/Zenodo, OpenAlex, and HTTP HEAD/ranged GET | Cached in `data/citation_cache.json`; results in `data/citation_verification.json`. 352/360 arXiv/DOI mentions resolved; 41/42 other URLs 2xx, 1 redirect. |

Snapshots are immutable in git; live external state can change after 2026-12-25 UTC.
Citation resolution, HTTP status, and search results are time-stamped and network-dependent.

## 3. Analytic framework: CogSecSkills

The audit applies the complete **CogSecSkills** library (v1.8.0 local checkout, 100
methods across seven groups) from
`/Volumes/GitVault/Username/docxology/Public/CogSecSkills`. Every method's `SKILL.md`
and `workflow.md` was read before application; coverage is recorded in
`data/method_coverage.json` and rendered in [`METHOD_MATRIX.md`](METHOD_MATRIX.md).

| Group | Methods | Report |
|---|---:|---|
| Structured Analytic Techniques (SAT) | 34 | `method-reports/sat-01-structured-mapping.md`, `method-reports/sat-02-hypotheses-and-critique.md` |
| Cognitive Security | 24 | `method-reports/cogsec-01-narrative-and-trust.md`, `method-reports/cogsec-02-techniques-and-resilience.md` |
| Critical Review | 12 | `method-reports/critical-review.md` |
| OSINT Integrity | 10 | `method-reports/osint-integrity.md` |
| Counterintelligence | 8 | `method-reports/counterintelligence.md` |
| Information Environment | 7 | `method-reports/information-environment.md` |
| Research Methods | 5 | `method-reports/research-methods.md` |

Methods that genuinely did not apply (e.g., geolocation of people, honeypot/canary
design for a third-party site, insider-threat behavioural inference, disinformation
attribution) are recorded as not applicable or limited with reasons, rather than
forced into findings.

### Analytic layers

1. **Collection-level technical audits** (`audits/`): site/entity, GitHub history
   and CI, Lean formalization, citations/provenance, catalogue integrity,
   cross-result consistency, statement faithfulness. Each has a machine-readable
   JSON mirror in `data/`.
2. **Method reports** (`method-reports/`): explicit application of all 100
   CogSecSkills methods; each report logs applicability, evidence, confidence,
   alternatives, limitations, and next discriminating checks.
3. **Per-result audits** (`results/`): all 202 catalogue entries audited
   individually against the pinned README, catalogue summary, site paper text,
   cited sources, and Lean metadata, using seven core CogSecSkills methods:
   - `critical_review.claim_evidence_audit`
   - `critical_review.citation_integrity_review`
   - `critical_review.reproducibility_assessment`
   - `critical_review.logical_coherence_review`
   - `osint_integrity.claim_provenance_verification`
   - `research_methods.evidence_grading`
   - `research_methods.analytic_confidence_assessment`
4. **Consolidation**: `findings.json` / `FINDINGS.md` aggregate all top-level
   findings with source IDs preserved (overlaps left visible; cross-report
   restatements are **not** independent corroboration — see `ERRATA.md`).
   `results/result-audits.json` merges the 20 per-result chunks (202/202 coverage,
   schema-validated). `data/method_coverage.json` validates 100/100 method
   application.

## 4. Verification methods

- **Lean static audit** (`scripts/audit_lean.py`): comment/string-aware Lean lexer
  (nested block comments, line comments, strings, chars) across 4,232 files;
  scan for `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, `implemented_by`,
  `extern`, `native_decide`, `bv_decide`, `#exit`, `run_cmd`, `elab`, `macro`,
  `#eval`, `initialize`, `partial def`, `addDecl`; inventory 210 Lake roots,
  toolchains, Mathlib revisions, manifests, statement files; verify 1,270 README
  declaration-link instances (1,267 unique declarations: 1,207 theorem, 1 lemma,
  61 def, 1 abbrev) against file, line, namespace, symbol, and declaration kind.
- **CI coverage reconstruction** (`scripts/analyze_history.py` and
  `scripts/audit_lean.py`): parse GitHub jobs/logs and reproduce the workflow's
  content-addressed input inventory offline to map each Lake root to direct build,
  ancestor reuse, or no successful build evidence.
- **Catalogue integrity** (`scripts/check_catalogue.py`): recompute counts,
  bijections, matrices, graph metrics, and claim-vs-artifact checks from site data,
  git trees, READMEs, PDFs, and invitation page.
- **Citation audit** (`scripts/check_citations.py`): extract every external link,
  bare URL, DOI, and arXiv ID from 202 READMEs; resolve scholarly metadata with
  bounded concurrency and cache; compare author surnames, titles, versions, and
  site/README link parity; bounded novelty search on 15 highest-risk named-answer
  claims.
- **Dataset builder** (`scripts/build_dataset.py`): deterministic extraction of
  `data/catalogue.json`, `data/papers.json`, `data/records/<id>.json`,
  `data/chunks/chunk-01…20.json`, `data/file_inventory.json`,
  `data/source_manifest.json`. The default `python3 checks/validate_dataset.py`
  has 45 structural and cross-file checks. With the pinned source checkout,
  `--deep --source PATH` adds nine checks (54 total on success), including
  re-hashing the 404 PDFs, rescanning 4,232 Lean files and checking declaration
  link line numbers. Use the command's verdict for the actual run.
- **Consolidation & validation** (`scripts/consolidate_results.py`,
  `scripts/build_method_matrix.py`, `scripts/consolidate_findings.py`,
  `checks/validate_audit.py`): schema/coverage checks for 202 records, 20 chunks,
  100 methods, all report files, and snapshot hashes.

## 5. Severity, confidence, and evidence labels

**Severity** (impact on a reader, citer, or operator relying on the claim):

| Level | Meaning |
|---|---|
| critical | Direct, broad harm or falsification risk requiring immediate reader action |
| high | Material trust/claim failure affecting citation, verification, or reuse decisions |
| medium | Significant gap or mismatch that changes how a claim should be qualified or verified |
| low | Minor inconsistency, hygiene gap, or qualified caveat |
| info | Verified strength, descriptive baseline, or negative finding |

**Confidence**:

| Level | Meaning |
|---|---|
| high | Multiple direct artifacts or exact recomputation agree; stable under re-check |
| medium | Direct evidence but a plausible alternative remains or coverage is partial |
| low | Sparse, single-source, or inferential evidence; provisional |

**Labels used in findings:** observed fact, derived count, inference (with
alternative), unknown/not established. Findings never convert absence of evidence
into proof of misconduct; intent is not inferred from artifacts that have benign
explanations. Where reports disagree, the consolidated register retains both and
the README states the reconciled figure.

## 6. Orchestration, red-team re-verification, and independence

The audit produced **36 report artifacts**: five collection-level technical audits
(site/entity, github-history-ci, lean-verification, citations-provenance,
catalogue-integrity), two cross-cutting audits (cross-result-consistency and
statement-faithfulness), nine CogSecSkills method reports, and twenty per-result
chunks. The process count was 37 parallel/read-only task agents including the
orchestrator; the earlier “six collection-level audits” wording is unsupported
by the report artifacts and is corrected here (see `ERRATA.md`,
RT-NUMERICS-03/NUM-35). Each lane owned disjoint files; no subagent committed, pushed, or ran
project-wide gates. The orchestrator verified artifact coverage, ran consolidation
and validation scripts, reconciled numeric conflicts against raw evidence, and
wrote the final README/METHODOLOGY synthesis.

Per-result agents could read sibling audits that existed at the time but were not
required to; **overlap across reports is not independent corroboration** and risks
double-counting (for example, cogsec-01 and cogsec-02 restate the same underlying
defects; see RT-COGSEC-08). The independent layer is the red-team re-verification
pass (8 parts; 310 grouped claims: 221 CONFIRMED, 72 CORRECTED, 8 PLAUSIBLE,
7 DUPLICATE, 2 REFUTED), which recorded 63 distinct errors and is summarized in
[`red-team/README.md`](red-team/README.md), [`red-team/CORRECTIONS.json`](red-team/CORRECTIONS.json),
and [`ERRATA.md`](ERRATA.md). Source reports retain their original figures; the
errata supersedes them.

## 7. Limitations

- **No local kernel rebuild.** The host has Lean `v4.35.0`/`v4.36.0`; the projects
  pin `v4.33.1`. Static scan and CI receipts are not a substitute for a full
  `lake build` at the pin. At the pin, the cancelled run selected 13/210 roots:
  197 rest on ancestor-verified identical inputs, 12 were built directly, and
  `ExactGapFamilyTwo` has no successful build evidence. The latest overall
  success (`e18ec6c`) built zero projects; the last substantive green build was
  `e7d8a14` at 197 results.
- **No full mathematical correctness or statement-faithfulness proof.** Static
  linkage shows Lean declarations exist and are not `sorry`-based; whether a
  formal statement matches its prose claim requires specialist review and is
  sampled in `audits/statement-faithfulness.md`. In that 45-record sample,
  SF-01 flags 7 records whose main/Statement proposition is strictly weaker than
  the README (3 verdict-level `weakened_or_restated` plus 4 disclosed caveats),
  and one record (`thrackle-pattern-laws-even-eight`) has a theorem-table row
  pointing to an unproved `def Statement : Prop` (Conway); there are 0 direct
  contradictions in the sample.
- **Citation resolution is metadata-level and time-stamped.** 352/360 arXiv/DOI
  mentions resolved; 4 Zenodo DOIs (6 mentions) hit DataCite rate limits
  (unresolved HTTP 429); 2 `arxiv.org/html` links were parser gaps. Quote-level
  verification was sampled, not exhaustive. Per-result chunks retain stale
  “not attempted” / unresolved narratives that predate the final citation cache;
  see `ERRATA.md` and `red-team/CORRECTIONS.json` (`PR-05`–`PR-08`).
- **Novelty is not established.** The bounded search on 15 claims found related
  literature but no proven precedence; “not found” is not “new”.
- **No internal records.** Generation logs, human/AI contribution split, audit
  artifacts behind the guide footnote, funding, and intent are not public.
- **Snapshot time.** Site/GitHub captures are 2026-12-25 UTC; live state, link
  status, CI reruns, and the withdrawn-release absence can change.
- **No Wayback capture of the 21 Dec release was available at audit time.**

## 8. What would change conclusions

1. A green `workflow_dispatch(scope=all)` run at `fa9259a` — or a local build —
   covering `ExactGapFamilyTwo` and the 197 reused roots.
2. Publication of the independent-audit manifest (auditor, SHA-256 list, axiom
   output, note comparison) or retraction of the guide footnote/claim.
3. Reinstatement of the 21 Dec withdrawal row and a correction log; disclosure of
   the removal of self-scoping caveats on republished entries.
4. Operator identity, license, and autonomy/oversight statement.
5. Independent statement-faithfulness review and expert novelty review.

## 9. Scope-v2 expansion (2026-12-25)

Following the initial audit and red-team pass, the scope was expanded to **all public
repositories of `continuable-intelligence`** — `continuable-intelligence-mathematical-results`
and `RNT-LIGHT` — under the four-tier rating in [`red-team/SCOPE-V2.md`](red-team/SCOPE-V2.md)
(`critical / major / medium / minor`). The expansion is candidate-level and private: it drafts
itemized issues with reproduction evidence and does not submit, comment on, or otherwise write
to GitHub.

| Input | Artifact |
|---|---|
| Public repo inventory and metadata | `red-team/live/all-repos/` |
| RNT-LIGHT snapshot at pinned HEAD | `sources/rnt-light/` (+ `MANIFEST.json`) |
| Catalogue record hunt (10 chunks) | `red-team/record-hunt/chunk-*.json` |
| Statement-faithfulness hunt (3 chunks) | `red-team/statement-hunt/chunk-*.json` |
| Schema-v2 candidates | `red-team/candidates/wave2-math-results.json`, `red-team/candidates/rnt-light.json` (+ generated `.md` mirrors via `scripts/render_candidates_v2.py`) |
| Collector and checks | `scripts/collect_candidates_v2.py` → `issues/candidates-wave2.json`, `issues/candidates-deep.json`, `issues/candidates-all-v2.json` |
| Deep scientific audit report | `audits/deep-scientific-audit.md` + `data/deep_scientific_audit.json` |

Each candidate applies the core CogSecSkills methods used for the per-result layer
(`critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`,
`critical_review.reproducibility_assessment`, `osint_integrity.claim_provenance_verification`,
`research_methods.evidence_grading`) and records an observed-vs-expected contrast, a
reproduction command, affected paths, acceptance criteria, confidence, and whether it is
ready to submit. Candidates that overlap an existing issue carry an explicit
`relationship` (`expands`/`duplicate`) and `related_issue_id` instead of duplicating it.
Results for wave-2: 16 candidates (8 math-results, 8 RNT-LIGHT; 7 medium, 9 minor;
10 new, 6 expanding existing issues; 0 validation errors).

A follow-up deep scientific audit (`red-team/candidates/deep-*.json` -> `issues/candidates-deep.json`,
108 total across `issues/candidates-all-v2.json`; report `audits/deep-scientific-audit.md` and
structured mirror `data/deep_scientific_audit.json`) covered all 202 `math-results` README/Lean
pairs, all 202 catalogue summaries, all 4,232 Lean files for proof-escape constructs and
standard-axiom checks, 202 GUIDE/README axiom claims, 43 note PDFs vs README/Lean,
51 complex mathematical-definition formalizations, 30 high-profile open-problem priority
claims against external literature, and RNT-LIGHT core proofs: **20 candidates**
(4 major, 14 medium, 2 minor; 0 critical; 17 new, 3 expanding existing issues;
all targeting `math-results`; 0 in `RNT-LIGHT`). No disproved/false Lean theorem or
source-level proof escape was found in built projects; major findings are prior-art/priority
omissions and unverified per-project axiom-purity claims. The failed `DeepSciSlice2`
(chunk-03/04) and `DeepSciSlice5` (chunk-09/10) slices were closed by `DeepSciC03`/`C04` and
`DeepSciC09`/`C10`, with a fallback-model second pass in `deep-sci-c03c04-resume.json`.

## 10. Continuation wave (2026-12-25/26)

A second parallel wave (`audits/continuation-audit.md`, `data/continuation_audit.json`) re-baselined
to target `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` (a post-pin commit changing only
`.github/workflows/lean.yml` and `ExactGapFamilyTwo` certificates) and validated/expanded the
audit to full 202/202 coverage of both note/guide PDFs (43 prior + 159 new) and mathematical
definitions/statements (51 prior + 151 new), plus live site/security/CI and RNT-LIGHT.
It produced **38 new validated issue drafts** (29 math-results, 9 RNT-LIGHT): 3 new major
priority/attribution findings, 23 medium, 12 minor; 2 merged into existing issues and 1 combined
statement-fidelity issue; 0 critical. `ISSUE-008` was expanded with the 202-guide/43-README
axiom-profile evidence; `ISSUE-056` was fixed at `d4a06d4`; `ISSUE-005` and `ISSUE-006` were
held pending live run `51859224068`, which completed **success** at 2026-12-26T00:50:51Z
(badge now passing); ISSUE-005/006 were then resolved as fixed and withdrawn from submission.
All **47 previously unsubmitted validated issues** were public-sanitized and submitted live
(13 in the first batch; the remaining 34 after GitHub's secondary content-creation limit cooled
down), bringing total live submissions to **91** (82 math-results, 9 RNT-LIGHT). The issue pack
then contained **95 issues** (11 major, 44 medium, 40 minor; 91 submitted, 4 resolved/withdrawn:
ISSUE-005, ISSUE-006, ISSUE-056 fixed at `d4a06d4`; ISSUE-037 withdrawn false positive).
Docs-only PRs `#36`, `#84`, `#85`, and `#86` fix ISSUE-068, ISSUE-025, ISSUE-026, and ISSUE-035
respectively. See `audits/remaining-issues-audit.md` and `issues/submission-result.json`.

## 11. Fresh wave-2 audit (2026-12-26)

A fresh parallel wave (`audits/fresh-wave2-audit.md`) re-audited the post-pin state, compared
all 202 root README catalogue summaries against their record READMEs/theorems, and ran a
read-only RNT-LIGHT Lean/docs/artifact audit. It produced **7 newly validated issues**
(4 math-results: 1 medium, 3 minor; 3 RNT-LIGHT minor; 0 critical, no false/vacuous Lean
theorem) and no new critical/scientific/priority finding in the post-pin re-audit. All 7 were
public-sanitized and submitted live (`#96–99`, RNT-LIGHT `#11–13`), bringing the pack to **102
issues** (11 major, 45 medium, 46 minor; **98 submitted**, 4 resolved/withdrawn). Eleven new
docs/governance PRs were opened (`#87–#95`, `#100`, RNT-LIGHT `#14`) alongside the four prior
open PRs. See `red-team/candidates/validation-summary-wave2.json`,
`validation-rnt-wave2.json`, and `issues/submission-result.json`.

## 12. Wave-3 continuation (2026-12-26)

A workflowz continuation (`audits/wave3-continuation-audit.md`) adversarially reviewed 15 open
PRs, corrected PR #89 and #90 with follow-up commits, replaced the failing RNT-LIGHT PR #14 with
digest-refreshed PR #15, and opened eight new math-results docs/workflow PRs #101–#108. No new
issue candidates or critical/scientific findings were generated. All open PRs were mergeable;
partial-scope PRs are #105 (golomb half), #107 (remaining workflow keys), #108 (4 of 5 records),
and RNT #15 (timestamp semantics remain for RNT-009).

## 13. Wave-4 continuation (2026-12-26)

A second workflowz continuation (`audits/wave4-continuation-audit.md`) used five read-only
feasibility scouts covering uncovered math-results docs/config/CI issues and RNT-LIGHT issue
remainders, then opened five new docs/config PRs: #109 (ISSUE-057/#82 dead `lean_lib` globs),
#110 (ISSUE-079/#27 matrix-moments witness link), #111 (ISSUE-053/#79 statement-layout wording),
#112 (ISSUE-082/#30 harmonic supersession/companion links), and #113 (ISSUE-038/#65 ten catalogue
summaries; borcea excluded due to #91). It also amended PR #93 with the Zenodo removal
disclosure and RNT-LIGHT PR #15 with RNT-010/#11 and RNT-011/#12 documentation qualifications,
digest refreshes, and regenerated statistics. No new issues or critical scientific findings
were generated; all open PRs remained mergeable. Feasible but deferred items include ISSUE-044
(50-file Mathlib pin), ISSUE-055's scheduled link check, ISSUE-071's shared-Lean notes, and
ISSUE-013/034 broader documentation sweeps.

## 14. Wave-5 scientific audit (2026-12-26)

A second scientific-discovery wave (`audits/wave5-scientific-audit.md`) used six read-only
scouts across proof disclosure, quantitative boundary cases, RNT-LIGHT claims, statement risk,
and two priority/literature slices, plus a failed-slice recovery split into two smaller scouts.
It produced **10 net-new validated issues** (7 math-results: 2 medium, 5 minor; 3 RNT-LIGHT:
minor), all public-sanitized and submitted live (`#115–#121`; RNT-LIGHT `#16–#18`), bringing the
pack to **112 issues** (11 major, 47 medium, 54 minor; **108 submitted**, 4 resolved/withdrawn).
New evidence includes Zhao–Zhao–Gan barrier/Lyapunov degree preprints, December 2026
depolarizing-capacity improvements, Sadhu's t<=42 connected-matching verification, intervening
thrackle bounds, OpenAI's September 2026 N(6)=3 preprint, Petkov's rank-five partial result,
Ye–Huang–Li–Zheng's symmetric lower bound, Godsil author metadata, RNT claim-ledger anchor
divergence, and the vacuous exact-zero response-jet ratio gate. Feasible docs PRs #114 and
#122–#125 were opened; PR #102 and RNT-LIGHT PR #15 were updated. Rejected candidates included
the normalized-Butson-matrix false positive and an ambiguous Chebyshev parametrization reading.
No false or vacuous Lean theorem was established.

## 15. Wave-6 scientific audit (2026-12-26)

A third scientific-discovery wave (`audits/wave6-scientific-audit.md`) used seven read-only
scouts: three priority/literature evidence-researcher slices and three statement-fidelity
slices on the 12 newest math records, plus one RNT-LIGHT net-new scientific/verification scout.
It produced **4 net-new validated math issues** (1 medium, 3 minor), public-sanitized and
submitted live as math-results `#129–#132` (`ISSUE-099`–`ISSUE-102`), bringing the pack to
**116 issues** (11 major, 48 medium, 57 minor; **112 submitted**, 4 resolved/withdrawn; math
live 97, RNT-LIGHT live 15). New evidence includes Pal–Tomar's rational-dilation failure on
`G_d` (`arXiv:2612.40098v1`), Gao–Yuan's Lean singleton-finiteness proof and complete
classification (`AOZHIER/erdos-288-log-bounds`, v0.2–v0.5), the Lundberg–Rosen–Zhang upper
bound (`arXiv:2611.13278v1`), and Zhang's all-degree mean-deviation proof (Hexagon
`2612.04066v1`). The RNT-LIGHT scout found no net-new defect, so wave 6 filed no new
RNT-LIGHT issue and opened no new RNT-LIGHT PR beyond existing #15. Rejected ambiguous
candidates were the Casas-Alvero "further question" wording (line 9 already credits a
stronger manuscript) and the PPT-squared unrestricted framing (line 59 is scoped to `M4`); no
RNT-LIGHT candidate survived validation. New docs/CI PRs `#126` (link-integrity workflow),
`#127` (`SHARED_LEAN` reuse map), and `#128` (partial `hamiltonian-cayley` arXiv links),
plus issue-fix PRs `#133`, `#134`, and `#135`, were opened; PR `#112` was updated for
`ISSUE-101/#131`. Open PRs stand at **38 math-results PRs (all `MERGEABLE`) and RNT-LIGHT
`#15`**. No false or vacuous Lean theorem was established.
