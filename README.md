# audit-sota — comprehensive CogSecSkills audit of the SOTA RESEARCH catalogue

**Status:** private audit · **Audit date:** 2026-12-24 (America/Los_Angeles; snapshots 2026-12-25 UTC)
**Target:** <https://sotaresearch.org/catalogue.html> and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Method library:** [CogSecSkills](https://github.com/docxology/CogSecSkills) v1.8.0 — **100/100 methods applied** across 7 groups
**Repository:** `docxology/audit-sota` (private) · local GitVault path `/Volumes/GitVault/Username/docxology/Private/audit-sota`

---

## BLUF

The catalogue is a **real, structurally complete, unusually clean Lean-formalized collection** (202 records, 210 Lake roots, 4,232 Lean files across all 10 fields) whose **publication, verification, and identity trust signals are weaker than presented**. The strongest evidence is local to the formal artifacts; the weakest is the collection-level assurance narrative (badge, CI coverage, independent-audit claim, autonomy claim, release history, and identity/durability).

**What holds up**
- **202/202 records complete:** README, research note PDF, GUIDE PDF, Lean project all present; 404 unique PDFs; 202 distinct ids/titles/summaries; 0 duplicate PDF hashes; `papers.js` ↔ catalogue ↔ sitemap ↔ invitation counts reconcile.
- **Lean source is clean by static and CI evidence:** 210 Lake roots all pin Lean `4.33.1` and one Mathlib revision (`0df444a360eaa60ab8c11dca51a86af692955474`); 1,270 README declaration links resolve to existing theorem/lemma lines with 0 broken paths, 0 out-of-range lines, 0 name/namespace mismatches; **0 `sorry`, 0 `admit`, 0 `axiom` declarations, 0 `native_decide`, 0 `unsafe`** in code (44 `native_decide`/20 `admit` raw hits are prose comments). One benign `run_cmd` is an axiom self-audit; one benign `macro` is a tactic abbreviation. 230 `#print axioms` lines and 6,354 kernel-trusted `decide` uses.
- **Citations are real and largely traceable:** 352/360 arXiv/DOI mentions resolved (97.8%); 6 failures are 4 Zenodo DOIs hitting DataCite HTTP 429 (not dead/fabricated); 41/42 other URLs 2xx and 1 redirect; no fabricated identifier, link-text author mismatch, or DOI metadata gap found; site/README source-link parity clean.
- **Privacy engineering is comparatively strong:** GA4 opt-in only, default denied; GPC/DNT honored; ad features off; cookies deleted on decline; contact form posts with no-referrer and credentials omitted.
- **No evidence of malicious intent, fabricated data, astroturfing, coordinated inauthentic behavior, or a concealed proof failure.** The 13-result withdrawal returned all content (5 restorations, 7 absorbed into 3 consolidated studies, 1 restructured/strengthened). Analytic estimate of coordinated campaign: ~0.04 [0.01–0.10].

**Highest-severity findings**
1. **Lean verification is incomplete at the published commit — `Lean checked` badge is failing.** Run `51438228280` at `fa9259a` is **cancelled**. Across 210 Lake roots: **12 direct build successes** (groups 2–5), **197 content-addressed ancestor-reused**, and **1 never built — `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`** (group 1 hit the 350-minute timeout after `BasePackG5` completed and `BaseH4` was interrupted). The last overall successful run (`e18ec6c`, the withdrawal commit) built **zero** projects. About says “Our GitHub workflow builds every project”; the pinned run selected 13 and built 12, while the root README describes incremental reuse accurately. (`GH-01`, `GH-02`, `LV-02`, `LV-03`, `CI-03`, `SE-01`, `CR-01`)
2. **An “independent audit” is claimed widely but no audit artifact is public.** **194/202** guide PDFs contain “independent audit” and “complete proof checked by the Lean proof assistant”; **45/202** carry the detailed footnote (extracted, built with pinned deps, only axioms `propext`/`Classical.choice`/`Quot.sound`, SHA-256 binding, note comparison); **149/202** mention the audit without that detail; **8/202** lack the phrase (5 restored entries + 2 consolidated entries + `lieb-thirring-sum-three`). No auditor, report, SHA-256 list, or axiom-check output exists in the repo, and the public workflow implements none of those checks. (`SE-02`, `OS-19`)
3. **“Fully autonomous” / “autonomously produces mathematical proofs” is unsubstantiated.** No method, model/provider, human-oversight, autonomy boundary, failure-rate, or evaluation page exists; the site never mentions AI/LLM/model/agent. The first public README said humans “assembled and reviewed” the first 45 results; commit `99d5fe0` replaced that with “Every result… was obtained autonomously” on 4 Dec. (`SE-03`, `CS01-03`, `OS-18`)
4. **The 21 Dec 2026 release was withdrawn and erased from public history.** 13 results were published at `b520eda` (collection 197), withdrawn 5h36m later at `e18ec6c` (back to 184), and omitted from both the site release array and root README. 23 Dec’s “18 results” = **9 genuinely new + 9 re-releases** of the 13 withdrawn entries; 5 restored entries reset their date to 23 Dec; 4 of 5 restored READMEs dropped explicit “the restriction is ours” caveats. Nothing remains withdrawn; the withdrawal is visible only in git. (`GH-04`, `GH-05`, `GH-06`, `CS01-01`, `MS-CS2-06`, `CR-04`)
5. **Catalogue summaries drop the self-attribution hedge.** 76 READMEs say “a precise form, stated by us” (or equivalent); only 8 catalogue summaries keep it — **68 drop the qualifier**. Example: `tetrablock-parrott-four-by-four` loses the Mandal–Ray attribution. (`CR-12`)
6. **Identity and durability are thin.** Three brands (SOTA RESEARCH, Continuable Intelligence, SOTA PROJECT) resolve to one renamed personal-style GitHub **User** (id 741586, created 2011-04-20, display “Artist 0.4”, formerly `alvovich`), one contributor, 15 unsigned commits, 0 stars/forks/issues/PRs/tags/releases; no license, no legal entity/team/funding, no named human, Google Form contact with no MX. Domain created **2026-12-23** (TLS 24 Dec); repo created **2026-12-02**; the claimed 27 Nov first release predates both and is supported only by same-publisher PDF timestamps. (`SE-04`, `SE-05`, `SE-06`, `SE-07`, `SE-08`, `OS-01`, `OS-02`)
7. **Provenance artifacts are partly synthetic or missing.** 184/202 note PDFs have synthetic `CreationDate` values (139 share a 2025-11-24 placeholder + 6 guides = 145 PDFs; 45 share the 2026-11-27 release epoch; only 18 newest vary). `build-catalogue.cjs` (named in both generated site files) is absent; catalogue summaries are editorial paraphrases; the 169-name index derives from PDF bibliographies, not READMEs; attribution map covers 132/202 records, leaving 70 uncredited (49 cite arXiv). (`OS-03`, `OS-05`, `CI-04`)
8. **The catalogue is not 202 independent projects.** No literal duplicates, but 177 cross-problem Lean hash groups duplicate 428 files (10.1%); nested/embedded projects include `exact-query-all-gaps` embedding all 25 files of `exact-query-unbalance-eight`, `qubit-mub-blocks`/`qubit-mub-incompatibility` sharing a 21-file base, and `g1-stability-and-zames-falb` embedding 18 files of `g1-absolute-stability-interval` (14 nested/related pairs listed in `data/cross_result_audit.json`). With source/Lean links, 202 records collapse to **109 research-family components** (43 multi-record clusters covering 136 records; 66 isolated). Relation graph: 206 edges, 113 total components (42 with edges, 36 complete cliques, 71 isolates), 5 cross-field edges. (`XR-01`–`XR-05`, `CI-05`, `CI-09`)
9. **Statement-faithfulness is sampled, not established.** 45-record stratified sample: 32 aligned, 10 aligned with caveat, 3 `main : Statement` propositions strictly weaker than README prose, 0 direct contradictions. Two records list an unproved `def Statement : Prop` (Conway conjecture) among theorem table rows; `exact-query-all-gaps` says “each checked by the Lean kernel” though `ExactGapFamilyTwo` never built. (`SF-01`–`SF-04`)

**Per-result audit (202/202):** 28 `supported`, 158 `supported_with_caveats`, 16 `minor_issues`; 0 `material_issues`, 0 high/critical record-level findings. Severity: 52 info, 142 low, 8 medium. Summary accuracy: 191 match, 11 partial. 764 claims: 403 well-supported, 254 hedged-adequately, 104 not-assessable, 2 overclaim, 1 unsupported. 787 findings: 489 info, 289 low, 9 medium. See [`results/result-audits.md`](results/result-audits.md).

**Bottom line for readers and citers:** use the catalogue as a **source of checkable formal artifacts at a pinned commit**, not as a peer-reviewed corpus, an independently audited collection, or an all-green verification. Verify each record’s README/Lean linkage and build, check citations and statement packaging, cite the exact commit, and note the absence of a license. Analytic estimate of at least one material prose/formal mismatch across the corpus: **0.65 [0.45–0.82]**; estimate that the 169-name index is intended as endorsement: **0.02** (site says “Names follow the printed credits”; README lacks the caveat).

---

## Scope and method

| Dimension | Coverage |
|---|---|
| Catalogue records | **202/202** individually audited (`results/chunks/chunk-01…20.json`, `results/result-audits.json`) |
| CogSecSkills | **100/100 methods** across SAT (34), cognitive_security (24), critical_review (12), osint_integrity (10), counterintelligence (8), information_environment (7), research_methods (5) — see [`METHOD_MATRIX.md`](METHOD_MATRIX.md) |
| Technical audits | site/entity, GitHub history & CI, Lean formalization, citations/provenance, catalogue integrity, cross-result consistency, statement faithfulness (`audits/`) |
| Evidence snapshot | pinned source clone (15 commits, 5,684 blobs, 187 MB), site pages/assets (27 hashed), GitHub API runs/jobs/7 logs, WHOIS/DNS/TLS, live citation probes |
| Validation | `python3 checks/validate_dataset.py` (54 checks pass), `python3 checks/validate_audit.py` (final gate), 202/202 per-result schema + coverage validation |

**Method and limitations** are detailed in [`METHODOLOGY.md`](METHODOLOGY.md). Key limits: no local Lean 4.33.1 kernel rebuild (host has 4.35/4.36); citation resolution is metadata-level and time-stamped; novelty search was a bounded 15-claim sample; no internal records (generation logs, audit artifacts, funding, intent). The audit is **defensive and evidence-first**; intent is not inferred where benign explanations exist. Two candidate anomalies dissolved under testing: the withdrawal was editorial consolidation (content preserved), and the 23 Dec CI failures were three 100-character lint errors, not suppression.

---

## Findings and reports

- **[`FINDINGS.md`](FINDINGS.md) / [`findings.json`](findings.json)** — consolidated register: **250 findings** (29 high, 102 medium, 52 low, 67 info; no critical) from 15 sources, with source IDs preserved and overlaps left visible as convergence.
- **Technical audits**
  - [`audits/github-history-and-ci.md`](audits/github-history-and-ci.md) — commits, release arithmetic, withdrawal mapping, 15 CI runs, verification coverage, workflow recovery logic, attribution.
  - [`audits/lean-verification.md`](audits/lean-verification.md) — 210-root inventory, static trust scan, 1,270 declaration-link verification, CI coverage, workflow/security review.
  - [`audits/citations-and-provenance.md`](audits/citations-and-provenance.md) — citation extraction/resolution, author/title/version checks, cited-not-read, priority language, novelty sample.
  - [`audits/catalogue-integrity.md`](audits/catalogue-integrity.md) — counts, bijections, matrices, graph metrics, claim-vs-artifact checks.
  - [`audits/site-and-entity.md`](audits/site-and-entity.md) — identity, domain/hosting, claims matrix, privacy/security, ethics, trust signals.
  - [`audits/cross-result-consistency.md`](audits/cross-result-consistency.md) — duplication, nested projects, near-duplicates, family collapse, cross-source consistency.
  - [`audits/statement-faithfulness.md`](audits/statement-faithfulness.md) — 45-record stratified informal-to-formal comparison.
- **CogSecSkills method reports** (`method-reports/`)
  - [`sat-01-structured-mapping.md`](method-reports/sat-01-structured-mapping.md) · [`sat-02-hypotheses-and-critique.md`](method-reports/sat-02-hypotheses-and-critique.md)
  - [`cogsec-01-narrative-and-trust.md`](method-reports/cogsec-01-narrative-and-trust.md) · [`cogsec-02-techniques-and-resilience.md`](method-reports/cogsec-02-techniques-and-resilience.md)
  - [`critical-review.md`](method-reports/critical-review.md) · [`osint-integrity.md`](method-reports/osint-integrity.md)
  - [`counterintelligence.md`](method-reports/counterintelligence.md) · [`information-environment.md`](method-reports/information-environment.md) · [`research-methods.md`](method-reports/research-methods.md)
- **Per-result audits:** [`results/result-audits.md`](results/result-audits.md), [`results/result-audits.json`](results/result-audits.json), [`results/result-flags.json`](results/result-flags.json), schema in [`results/AUDIT_SCHEMA.md`](results/AUDIT_SCHEMA.md).

### Medium-severity records (per-result layer)

| Record | Issue summary |
|---|---|
| `binary-rota-basis-ranks-four-five` | Summary says two occupancy conditions “suffice to settle the remaining frames and hence the binary rank-five case”; README states the conditions are open hypotheses and rank five is a reduction, not proved (overclaim). No CI success evidence for the 36k-line root. |
| `exact-query-all-gaps` | Core root `ExactGapFamilyTwo` has no successful build at any commit; README says “each checked by the Lean kernel.” |
| `lieb-thirring-sum-three` | Summary omits the conditional main theorem and open status; no CI success for `LiebThirringSum` at pin. |
| `depolarizing-threshold-bracket` | Summary omits headline bracket `8/100 ≤ p_th ≤ 1/4`; title differs from README H1; no confirmed CI success. |
| `harmonic-valence-quadratic-pencils` | Attribution placeholder “SOTA PROJECT” for constructions (unsupported provenance). |
| `borcea-one-variance-degree-four`, `casas-alvero-support-f1`, `bordered-horn-copositive-six-parrilo` | Undisclosed 21 Dec withdrawal/republication; caveats removed on rewrite. |

Additional cross-record issues: `graph-complement-nu` overclaims “We settle” when the README discloses a prior derivation; 70 records lack author-index attribution; several records have title/heading drift; 11 records have partial catalogue summaries (see per-result JSON).

### Analytic confidence summary (from `method-reports/research-methods.md`)

| Area | Confidence | Basis |
|---|---|---|
| Structural completeness and catalogue/site consistency | **High** | Exact recomputation across site, repo, README, sitemap, invitation; 0 mismatches |
| Lean source cleanliness and README declaration linkage | **High** | 4,232-file comment/string-aware scan; 1,270 links verified; 0 forbidden constructs in code |
| CI verification coverage at pin | **High** | Job logs + offline reproduction: 12 direct, 197 reused, 1 never built; badge failing |
| Citation existence and metadata accuracy | **High** | 352/360 resolved; spot checks pass; failures are rate limits/parser gaps |
| Statement faithfulness / mathematical correctness | **Low–Medium** | 45/202 sampled; 3 weaker main Statements, 0 contradictions; no proof checking |
| Novelty / priority | **Low** | Bounded 15-claim sample; no precedence established, but no systematic literature search |
| Intent / autonomy / audit provenance | **Unknown** | No internal records; artifacts are compatible with benign self-published project or overclaiming |

---

## Repository layout

```
audit-sota/
├── README.md, METHODOLOGY.md, FINDINGS.md, METHOD_MATRIX.md, findings.json
├── audits/                 7 technical audit reports + JSON mirrors in data/
├── method-reports/         9 CogSecSkills reports (MD + JSON), 100 methods
├── results/                per-result schema, 20 chunks (JSON+MD), consolidated audits/flags
├── data/                   normalized catalogue/papers/records, source manifest, inventories,
│                           Lean/citation/CI/cross-result/statement-faithfulness JSON
├── sources/                immutable site snapshot + GitHub API/jobs/log snapshots
├── scripts/                snapshot, dataset, Lean/catalogue/citation/history/consolidation scripts
└── checks/                 validate_dataset.py, validate_audit.py
```

### Reproduce and verify

```sh
# from the audit repo (requires python3, node, git, gh auth for snapshots)
python3 checks/validate_dataset.py --deep     # 54 checks: records, PDF hashes, Lean rescan, links
python3 scripts/consolidate_results.py        # 202/202 chunks, 0 errors
python3 checks/validate_audit.py              # full audit validation: coverage, methods, hashes, JSON
python3 scripts/build_method_matrix.py        # 100/100 methods
python3 scripts/consolidate_findings.py       # findings.json + FINDINGS.md
```

`scripts/build_dataset.py` deterministically rebuilds `data/` from a pinned read-only clone and the site snapshot. Recreate the scratch clone with:

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git /Volumes/GitVault/Local/tmp/sota-source
git -C /Volumes/GitVault/Local/tmp/sota-source checkout --detach fa9259a13ae1a2f902e2bbe50e4909ff180f4154
```

Network-dependent live checks (citations, live probes, search samples) are cached in `data/citation_cache.json`; reruns vary with live state. Snapshot provenance and SHA-256 manifests are in `sources/site/MANIFEST.json`, `sources/github/SNAPSHOT.json`, and `data/source_manifest.json`.

### Recommended next checks / remediation

**Publisher-side:** (1) run `workflow_dispatch(scope=all)` at `fa9259a` or rebuild `ExactGapFamilyTwo` and the 197 reused roots locally and publish the receipts; (2) publish or withdraw the independent-audit claim and manifest (auditor, SHA-256 list, axiom output, note comparison); (3) restore the 21 Dec withdrawal row and add a correction log/tombstones; restore removed self-scoping caveats; (4) add license, operator identity, and autonomy/oversight statement; publish `build-catalogue.cjs`; (5) add CI gates for `sorry`/axiom/`native_decide` and independent kernel checking; (6) correct the 11 partial summaries and the 68 dropped “stated by us” hedges.

**Reader-side:** verify the specific record’s README→Lean declaration at the cited commit; require a green build (or build locally) for `ExactGapFamilyTwo` and any reused-only result before relying on “checked”; read the Formal verification/outside-Lean section; confirm citation and statement fidelity; do not treat the 169-name index as endorsement or the badge/audit footnote as attested without operator-supplied provenance.

---

*Audit conducted with CogSecSkills v1.8.0 (100 methods) by a 37-agent orchestration; read-only on target systems; no contact with the operator; evidence snapshots 2026-12-25 UTC. This is a defensive quality/provenance audit, not an allegation of fraud or bad faith.*
