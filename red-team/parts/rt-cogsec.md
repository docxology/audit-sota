# Red-team: cognitive-security 01 + 02 (34 findings)

## BLUF

All 34 assigned findings were re-probed against the fresh read-only clone at `fa9259a`, the private site/GitHub snapshots, and live read-only probes (authenticated `gh api`, HTTPS, DNS/WHOIS, one web search, `pdfinfo`/`pdftotext` over 404 PDFs). **24 CONFIRMED, 8 CORRECTED, 2 PLAUSIBLE, 0 REFUTED, 0 UNVERIFIED.** The core cogsec findings hold: the repo is unusually self-verifying at the artifact level (1,270 README declaration links, 0 broken; 0 code `sorry`/`axiom`; 4,232 `.lean`), the 21 Dec release was withdrawn invisibly from the README log, CI at pinned HEAD is cancelled, the badge is red, site pages omit AI/LLM/model/agent, identity/durability are thin, and there is no public evidence of astroturfing or a coordinated campaign.

The main corrections are definitional and one material omission: (1) the cogsec audits missed that **194/202 served `GUIDE.pdf` claim a complete proof checked by Lean *and by an independent audit***, with 45/202 carrying a detailed SHA-256/axiom footnote; no audit artifacts are published. (2) Link/boundary counts were conflated (`1482` file links = `1270` `.lean#L` + `212` `lean/README.md`; `904` is the titled subset of `1270`; `118` READMEs is `119`). (3) "5/5 withdrawn URLs 404" is misleading: 5 reused slugs return **200**, 8 return 404. (4) `native_decide in 1/202 problems` is wrong: 44 doc-comment mentions, 0 code uses. (5) `187/202 READMEs carry a URL` undercounts: 199 carry any URL, 187 arXiv/DOI. (6) A JS privacy panel discloses Google Forms routing/30-day hosting logs.

## Top errors / corrections

1. **RT-COGSEC-03 (material missed claim; CS01-14, MS-CS2-11, MS-CS2-12, MS-CS2-18):** `pdftotext` over 202 `GUIDE.pdf`: **194/202** say “complete proof checked by the Lean proof assistant and by an independent audit”; **45/202** add “Independent audit:” with pinned build, `propext`/`Classical.choice`/`Quot.sound`, SHA-256 binding, and “the note was compared with its formal statements”; 149 mention-only; 8 absent (`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`). The 45 detailed guides are exactly the first-release 45 (`dc2042a`). No auditor, report, hash list or axiom output exists in the repo; the workflow implements no independent audit. `MS-CS2-11`’s “site never claims per-result kernel verification” is true only for HTML/JS copy; `CS01-14`’s “provides no independent statement-fidelity audit” must say *claims one without published artifacts*.
2. **RT-COGSEC-01 (CS01-01):** Of 13 withdrawn bundles, **5 reused slugs return HTTP 200** with consolidated content, **8 non-reused slugs return 404**. Mapping is 13/13: 5 same-path, 7 absorbed into 3 consolidated studies, 1 restructured (`symmetrized-tridisc-parrott-four-by-four` → `tridisc-tetrablock-least-size-three`, `00d8007`). README log row removal (b520eda → e18ec6c) is proven; site pre-withdrawal row is not captured.
3. **RT-COGSEC-02 (CS01-10):** `1482` = links to files under `lean/` (**1270** `.lean#L` + **212** `lean/README.md`); all resolve. **1270/1270** anchors valid; **904** titled declarations match ±4 lines; **366** untitled. `118` READMEs with boundary notes = **119** under the project’s `OUTSIDE_LEAN_RE` (129 with “cited, not read”). Reconciles with lean-verification’s 1270/1207 (1207 theorem + 1 lemma + 61 def + 1 abbrev).
4. **RT-COGSEC-04 (MS-CS2-18 M6):** `native_decide in 1/202 problems` is misleading; **0** code tactics, 44 doc-comment mentions in `zaremba-bound-five-powers-of-seven` stating none are used.
5. **RT-COGSEC-06 (MS-CS2-14):** **199/202** READMEs carry at least one URL; **187/202 = 92.6%** carry arXiv/DOI (166 arXiv, 32 DOI, 11 both); 12 other-only; 3 none. “187 carry a URL” conflates the resolver class.
6. **RT-COGSEC-05 (CS01-09):** `visits.js:86,100-113` has a JS-injected “Privacy & cookies” panel disclosing Google Forms routing and 30-day hosting logs; no response commitment or form-response retention; not linked in static HTML.
7. **RT-COGSEC-07 (CS01-05):** Bournez/Branicky appear in root `README.md:481` and the pair-mortality PDFs; absent only from result READMEs.
8. **RT-COGSEC-08:** Cross-report overlaps (not exact duplicates): CS01-01/MS-CS2-06; CS01-02/MS-CS2-01+02; CS01-03/MS-CS2-03; CS01-04/MS-CS2-08; CS01-06/MS-CS2-07; CS01-12/MS-CS2-05; CS01-14/MS-CS2-11+12; CS01-15/MS-CS2-02/06.

## Non-CONFIRMED claims

| ID | Verdict | Correction |
|---|---|---|
| CS01-01 | CORRECTED | 5 reused slugs 200; 8 other withdrawn slugs 404; 13/13 accounted (5 same-path, 7→3 consolidated, 1 restructured); README row removed, site row removal unproven |
| CS01-05 | CORRECTED | Bournez/Branicky in root README + PDFs, absent only from result READMEs; Ismaili Alaoui/missing non-endorsement confirmed |
| CS01-09 | CORRECTED | Privacy panel exists (visits.js:100-113) stating Google Forms routing + 30-day hosting logs; no response commitment; errata/security.txt still absent |
| CS01-10 | CORRECTED | 1482 = 1270 `.lean#L` + 212 `lean/README.md`; 904 titled subset of 1270 anchors; 118→119 boundary READMEs |
| CS01-14 | CORRECTED | 194/202 guides claim complete proof + independent audit; 45 detailed; no published audit artifacts; gap stands |
| CS01-15 | CORRECTED | Release public before CI completes (not “while CI running”); first green run was repair commit e7d8a14 at 00:42:36Z; timings/successes confirmed |
| CS01-13 | PLAUSIBLE | Observed spread ~0 confirmed; “high potential” unmeasured; downgraded to low severity |
| MS-CS2-11 | CORRECTED | Site-served guides explicitly claim per-result checked+audit (194/202); only HTML/JS copy lacks a verified field |
| MS-CS2-14 | CORRECTED | 199/202 any URL; 187/202 arXiv/DOI; 12 other-only; 3 none; not all other URLs personal pages |
| MS-CS2-17 | PLAUSIBLE | Audience ranking is an analytic model; no audience data; only 0-issue channel check is observable |

(All other 24 assigned IDs: CONFIRMED. No exact DUPLICATE; overlaps listed in RT-COGSEC-08.)

## Notable confirmations

- **CS01-02 / MS-CS2-01 / MS-CS2-02:** Live badge title `Lean checked - failing`; run `51438228280` at `fa9259a1` cancelled; group 1 `ExactGapFamilyTwo` ran 02:38:52→08:28:57Z (5h50m05s, orphan `lean` terminated); 4/5 build groups success; log `Building 13 of 210 Lake projects; reusing 197 verified projects`; 209/210 roots covered. Site `about.html:56` still says “builds every project”.
- **CS01-03:** Site 5 pages have 0 whole-word AI/LLM/model(s)/agent(s); README says “Continuable Intelligence autonomously produces mathematical proofs” (`README.md:16`); `dc2042a` said “We assembled and reviewed 45 mathematical results…”; removed in `99d5fe0`.
- **CS01-04 / MS-CS2-08:** Live `gh api`: User id 741586, created 2011-04-20, name `Artist 0.4`, 2 public repos, 3 followers; repo license null, created 2026-12-02, 0 issues/PRs/releases/tags, discussions off; domain created 2026-12-23T18:46:42Z, no MX, DNSSEC unsigned; contact Google Form; no LICENSE/CITATION.cff/SECURITY.md/security.txt.
- **CS01-06 / MS-CS2-07:** 0 stars/forks/subscribers/issues/pulls/discussions/releases/tags; one web search found only the GitHub repo plus unrelated papers; citation is commit-only.
- **CS01-07:** Exact PDF tally: 139 notes + 6 guides fixed `2025-11-24 08:00:00`; 45 first-release notes `2026-11-26 16:00:00`; 10 notes 22 Dec; 8 notes 23 Dec; `Author: SOTA PROJECT` on 202 notes + 18 guides = 220/404; notes `pdfTeX-1.40.26`, guides `xdvipdfmx`.
- **CS01-08:** README links `.web.app`; canonical/origin `.org`; snapshot catalogues identical and live both return md5 `c6b020b0…`.
- **CS01-11 / MS-CS2-10:** 0 hits for `unprecedented|breakthrough|to our knowledge` across site+README+202 READMEs; 0 hype/urgency/fear terms checked; no `state of the art` on site; 46 result READMEs contain “precise form, stated by us”; “which it does not answer” is root `README.md:73`.
- **CS01-12 / MS-CS2-05:** Single contributor account (15 commits; 14 `continuable-intelligence`, 1 `alvovich` same ID 741586); 0 engagement; main unprotected; no social account links; no third-party coverage found.
- **CS01-05 / MS-CS2-04:** 169 author links/keys; exact caveat at `invitation.html:49`; no non-endorsement text; Ismaili Alaoui absent from index, cited in 2 result READMEs.
- **MS-CS2-06 / 06b:** 21 Dec release 21:56:17Z → withdrawal 03:32:39Z (5h36m22s); README row present at `b520eda`, gone at `e18ec6c`; 5 exact reused slugs; live 200 with different content; no redirect/changelog.
- **MS-CS2-09:** 0 “peer review” on site/README/guides; comparative `0thernes/0thernes-research-archive` `RESULTS.md:10` explicitly states both non-peer-review and disclosed AI assistance.
- **MS-CS2-13:** Domain created 2026-12-23T18:46:42Z (~1.3 days before snapshot, 26 days after 27 Nov); TXT `hosting-site=sotaresearch-org`; README `.web.app` link supports benign migration.
- **MS-CS2-15:** `robots.txt` disallows 10 AI training crawlers, allows OAI-SearchBot/Claude-SearchBot/PerplexityBot; no `verified`/status/correction field in site data.
- **MS-CS2-16 / MS-CS2-18:** No observable kill-chain evidence; metrics baseline otherwise reproduces: M1 92.6%, M2 5, M3 0/1, M4 209/210, M6 0/0 code, M7 202/202 declaration links, M8 0 tags/releases, M9–M11 absent, M12 no citing channel observed.

## Method / evidence

- Fresh clone `/Volumes/GitVault/Local/tmp/sota-live` (clean, HEAD `fa9259a`): `git show`/`diff`/`log -S` over README history and release commits; regex scans over 202 READMEs, 4,232 `.lean` files, 210 lakefile roots; `pdfinfo` over 404 PDFs; `pdftotext` over 202 `GUIDE.pdf` (and notes for peer-review/AI phrasing); `pdftotext` of pair-mortality PDFs.
- Private audit snapshots: `sources/site/*` (byte-identical to live per `red-team/live/site_compare.json`), `sources/github/*` (15 runs, job JSON, 7 logs, workflow), `data/lean_static_audit.json`, `data/records.json`, `data/statement_faithfulness.json`, `data/site_entity_evidence.json`.
- Live read-only probes: authenticated `gh api` (user, repo, branches, protection, issues, pulls, releases, tags, contributors, latest runs), `curl` (badge, security.txt, both catalogue origins, all 13 withdrawn slugs, live result page, live `GUIDE.pdf`), DNS (`MX`, `TXT`, `DS` empty), one `web_search`, raw `RESULTS.md` of the comparative project.
- No target repo/site writes; scratch files in `/tmp`.

## Limitations

- No pre-withdrawal site capture; site-row erasure unproven (README erasure proven).
- Audience/virality/segmentation and intent-adjacent judgments are analytic; no telemetry.
- No Lean rebuild or mathematical correctness check; structural/metadata-only.
- `pdftotext` counts use tolerant regex because math glyphs split words; strict regex undercounts by one (193 vs 194).
- One web search only; absence of third-party coverage is weak evidence.
- Exact six-family lexicon / 5-warmth-token counts were not byte-reproduced; headline zero-hype/urgency/fear check was.
