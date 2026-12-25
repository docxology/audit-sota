# Information Environment Audit — SOTA RESEARCH / Continuable Intelligence

**Methods:** all seven `information_environment.*` techniques from CogSecSkills.
**Target:** `https://sotaresearch.org` (site snapshot 2026-12-25T01:33:35Z), GitHub `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`, and the surrounding mathematics / AI-research / Lean discourse.
**Report status:** defensive information-environment assessment. No attribution of intent, no person-level profiling, no communications product.

---

## BLUF

1. **The ecosystem is a single-carrier, owned-channel launch, not a networked narrative.** Every carrier found is owned by the project: `sotaresearch.org` (5 pages + 202 research pages), its Firebase alias `sotaresearch-org.web.app`, one GitHub account, one repository. No earned carrier was found — 0 stars/forks/watchers, 0 HN hits for "continuable intelligence", 0 Reddit-archive hits, 0 current Wayback captures, and a `site:sotaresearch.org` query returned nothing. The custom domain was registered **2026-12-23T18:46:42Z**, two days before this snapshot, so absence is partly recency, not rejection. *[OBS + INF]*
2. **No evidence of coordinated inauthentic behavior.** One GitHub identity (user id 741586, 2011 account, display name "Artist 0.4", 2 public repos), 15 commits, 1 contributor, 0 PRs, 0 issues, 0 forks. The 169 author names are **cited credits**, not accounts. What is observable is a single-operator, machine-assisted publication pipeline. *[OBS]*
3. **The internal "related results" graph is sparse and star-shaped, not a knowledge network.** 202 nodes, 206 edges, **71 isolates (35.1%)**, 113 components, largest component 13 nodes (6.4%), diameter 1, average clustering 0.355. Four source papers generate **124/206 edges (60.2%)**; 201/206 edges (97.6%) stay inside one field. *[DER]*
4. **The core public differentiator — "Lean checked" — is currently failing at the published commit.** The README badge renders **"Lean checked - failing"**. At HEAD, build group 1 hit its configured 350-minute timeout (workflow line 221) after 5 h 50 m; groups 2–5 passed. The last *substantive* green push-run is `e7d8a14` (21 Dec, 197 results), not the 202-result HEAD. *[OBS]*
5. **The 21 Dec release was published, failed CI in 3 of 5 groups, and was withdrawn 5 h 36 m later; it was then republished as 10 results plus 8 "consolidated studies" on 23 Dec.** The withdrawal is visible only in git history (`e18ec6c`) — the site and README present four clean releases and never mention it. *[OBS]*
6. **Narrative competition is latent, not active.** The sponsor's "fully autonomous AI mathematics at scale" frame dominates its own channels with zero external salience. The most available counter-narratives (unreviewed, count-inflated, verification-failing, withdrawn-without-notice) are each grounded in a real, checkable artifact — and the sponsor's best resilience asset (fast self-correction, commit-pinned Lean projects) is real too. *[DER]*
7. **Brand/query-space collision is the most concrete ecosystem vulnerability.** "SOTA research" resolves to unrelated **SOTA2 Research** (`sota2.com`) and **SOTA Lab** (`sota-research.org`, one hyphen) in search; the target does not surface at all. *[OBS]*

---

## 1. Scope, evidence, and limits

### 1.1 Information-space definition
- **Topic:** autonomous/AI-produced mathematical research; formal verification in Lean; publication of new theorems and counterexamples.
- **Channels in scope:** `sotaresearch.org` (all 5 HTML pages and their assets, sitemap, robots, DNS/WHOIS), the GitHub repository and its Actions history, public web indexes/aggregators (Exa/OpenRouter, HN Algolia, Reddit archive, Wayback), and the visible AI-mathematics/Lean discourse returned by search.
- **Time window:** 2026-11-27 (first stated release) to 2026-12-25T01:34Z (snapshot).
- **Out of scope / unavailable:** site analytics values (GA4 `G-7WGT85SC13` is private), Google Form submissions, GitHub traffic and stargazer identities beyond counts, authenticated X/Bluesky search (Bluesky public search returned HTTP 403), email/registrant identity (GoDaddy privacy), and the private build system behind the corpus.

### 1.2 Evidence register

| ID | Evidence | Captured | Notes |
|---|---|---|---|
| E01 | `sources/site/MANIFEST.json` | 2026-12-25T01:33:35Z | 30 files fetched: 28×200, 2×404 (`favicon.ico`, `.well-known/security.txt`) |
| E02 | `sources/site/index.html` | same | OG title "Autonomous mathematical research"; GA4 tag `G-7WGT85SC13` |
| E03 | `sources/site/about.html` | same | "Our goal is fully autonomous mathematical research"; release log +45/+50/+89/+18; "202 results · 10 fields"; "We aim to publish new results weekly"; "Our GitHub workflow builds every project" |
| E04 | `sources/site/catalogue.html` | same | Filters, detail levels, "Discuss", connection arcs |
| E05 | `sources/site/invitation.html` | same | 169-name index; "Names follow the printed credits. The same initials and surname may refer to different people."; "Discuss publicly on GitHub"; "Write to us privately" |
| E06 | `sources/site/contact.html:36` | same | Form POSTs to `docs.google.com/forms/d/e/1FAIpQL…/formResponse` |
| E07 | `sources/site/assets/visits.js` | same | Consent mode: tag absent until opt-in; `ad_storage/ad_user_data/ad_personalization: denied`; honours `navigator.globalPrivacyControl` and DNT |
| E08 | `sources/site/assets/swarm.js` | same | WebGL "spectral swarm", N=2400/4000 agents; animation only |
| E09 | `sources/site/assets/papers.js` | same | `paperData`: 202 papers, 206 edges, 169-author evidence index, 367 URL occurrences |
| E10 | `sources/site/assets/results.js` | same | `catalogueData`: 10 fields, 202 records with dates, 4 releases |
| E11 | `sources/site/robots.txt` | same | Blocks 10 training crawlers; allows OAI-SearchBot, Claude-SearchBot, PerplexityBot and `*`; sitemap declared |
| E12 | `sources/site/sitemap.xml` | same | 207 URLs = 5 pages + 202 `/research/<id>/` |
| E13 | `sources/site/network.txt` | 2026-12-25T01:33:33Z | WHOIS creation 2026-12-23T18:46:42Z, GoDaddy; DNS 199.36.158.100 (Firebase); NS `domaincontrol.com`; TXT `hosting-site=sotaresearch-org`; MX empty |
| E14 | Live checks (this audit) | 2026-12-25 | Badge SVG title `Lean checked - failing`; `favicon.ico` 404; `security.txt` 404; `sotaresearch-org.web.app/catalogue.html` 200; research page 200/45.9 KB static HTML; DMARC `p=quarantine; rua=mailto:dmarc_rua@onsecureserver.net`; no SPF record |
| E15 | `sources/github/repo.json` | 2026-12-25T01:34:32Z | Created 2026-12-02T22:11:43Z; 0 stars/forks/watchers/subscribers; license null; `has_issues: true`; `has_discussions: false`; 116,395 KB |
| E16 | `sources/github/contributors.json` | same | Exactly one contributor: `continuable-intelligence`, id 741586, type `User` |
| E17 | `sources/github/commits.json` | same | 15 commits, 2026-12-02 → 2026-12-23; author name "SOTA PROJECT"; 14× `741586+continuable-intelligence@`, 1× `741586+alvovich@` |
| E18 | `sources/github/pinned_commit.json` | same | Final commit touches 300 files, +75,164/−9; total repo delta 75,173 lines |
| E19 | `sources/github/workflow_runs.json` | same | 15 runs: 5 success, 2 failure, **8 cancelled**; 14 push + 1 dispatch; no schedule |
| E20 | `sources/github/jobs/*.json` | same | HEAD run `51438228280`: group 1 cancelled after 5 h 50 m, groups 2–5 success. 21 Dec run `50908627515`: 3 failures, 1 cancelled, 1 success |
| E21 | `sources/github/logs/*.log` | same | 23 Dec failure = Lean style gate ("This line exceeds the 100 character limit", `ConwayThrackle/RankParity.lean:148`, `CurveIndex/Jump.lean:357`); green runs build 8,700+ jobs |
| E22 | `sources/github/workflow_file_lean.yml` | same | Triggers `push`, `pull_request`, `workflow_dispatch`; `permissions: contents: read`; actions pinned by SHA; 5 build groups; `cancel-in-progress: false` |
| E23 | `sources/github/{issues,pulls,releases,tags}.json`, `branches.json` | same | All four empty arrays; one branch `main`, **unprotected** |
| E24 | `sources/github/workflows.json` | same | One workflow, "Lean checked", created 2026-12-02 |
| E25 | GitHub API `/users/continuable-intelligence` | 2026-12-25 | id 741586; type User; created 2011-04-20; name "Artist 0.4"; 2 public repos; 3 followers; 2 following; no blog/location/bio |
| E26 | GitHub API `/users/…/repos` | 2026-12-25 | Second repo `RNT-LIGHT` — "Formal verification of RNT-LIGHT … in Lean 4", created 2025-10-07 |
| E27 | GitHub API `community/profile` | 2026-12-25 | `health_percentage: 28`; no license, code of conduct, contributing, issue or PR templates |
| E28 | Source clone `Local/tmp/sota-source` | pinned commit | 202 `problems/<id>/` dirs; **210 Lake projects** (7 dirs have >1 root); 4,232 `.lean` files; 404 PDFs (2 per problem); 202 `GUIDE.pdf`; 202 READMEs, of which **2** cross-link sibling problems; all 210 toolchains pin `leanprover/lean4:v4.33.1` |
| E29 | Search (Exa/OpenRouter via `web_search`) | 2026-12-25 | `site:sotaresearch.org` → no results; generic queries returned SOTA2 Research (`sota2.com`), SOTA Lab (`sota-research.org`), and unrelated AI-math work |
| E30 | HN Algolia, pullpush Reddit, Wayback CDX | 2026-12-25 | HN `"continuable intelligence"` → 0 hits; Reddit `sotaresearch` and `"continuable intelligence"` → 0; Wayback → 1 unique URL (a 2005 `robots.txt`), **no capture of the current site** |

### 1.3 Label convention
`[OBS]` observed in supplied evidence · `[DER]` derived/computed from evidence · `[INF]` inference · `[GAP]` unavailable or unverifiable. Severity: critical / high / medium / low / info. Confidence: high / medium / low.

### 1.4 Global limits on all seven methods
- No propagation dataset exists (no accounts, no posts, no referrals), so "information flow" here is **artifact-and-citation flow**, not audience flow. `[GAP]`
- The site is 2 days old at the custom domain, and the captured `index.html` carried `Last-Modified: Fri, 25 Dec 2026 01:01:48 GMT` — **31 minutes before capture** (01:33:18), consistent with a redeploy or cache revalidation. Every "absence" finding therefore carries a recency alternative. `[OBS]`
- Search coverage was partial: Exa/OpenRouter answered; Parallel, Firecrawl, Startpage, DuckDuckGo, Google, Mojeek and Ecosia failed or blocked; Bluesky public search returned 403. `[GAP]`
- Nothing here evaluates mathematical correctness; that is LeanVerification/CatalogueIntegrity scope.

---

## 2. Method applications

### 2.1 `information_environment.narrative_ecosystem_mapping`

**Applicability:** applied (limited corpus: owned channels + search returns; no community discussion to sample).

**Evidence used:** E02–E05, E09, E10, E15–E18, E25–E29.

**Narrative inventory**

| ID | Narrative (one sentence) | Type | Carrier(s) | Audience | Salience | Resonance drivers |
|---|---|---|---|---|---|---|
| N1 | "Fully autonomous AI now produces new, publishable mathematics at scale — 202 results in four weeks." | Master (sponsor) | `about.html:35`, `index.html` OG "Autonomous mathematical research", README "Continuable Intelligence autonomously produces mathematical proofs" | AI-capability watchers, mathematicians, funders | High inside owned space, ~0 external | Awe/novelty; "frontier" identity; state-of-the-art branding |
| N2 | "Everything is checkable: every result ships a standalone Lean proof, a guide and a paper, citable by commit." | Supporting (sponsor) | `about.html` Verify panel, README badge, catalogue Lean tab, `/research/<id>/` pages | Lean/formal-math community, sceptical readers | Medium inside owned space | Verifiability, craft, anti-hype positioning |
| N3 | "We did this *with* the mathematicians whose questions we used — come talk to us, we will formalize your results." | Supporting (sponsor) | `invitation.html` (169-name index, "Write to us privately", "Discuss publicly on GitHub") | The 169 cited authors, esp. high-profile names in the index (T. Tao 3, E. H. Lieb 1, M. Bojańczyk 13) | Low (no responses observed) | Recognition, credit, collaboration offer |
| N4 | "AI mathematics is unreviewed, benchmark-driven and prone to count inflation." | Counter (external, latent) | Not carried by target; ambient in AI-math discourse returned by search (AIProver, Tau Ceti, Lean leaderboard, Logical Intelligence) | Mathematicians, journalists, sceptics | Unknown externally; 0 target-directed instances found | Professional norms, priority/credit anxiety, quality scepticism |
| N5 | "SOTA research = SOTA2 Research / SOTA Lab." | Collision (incidental) | `sota2.com`, `sota-research.org` | Searchers for the brand | Higher than target in search results | Brand genericism ("SOTA" = state of the art) |

**Carriers and amplification pathways** `[OBS]`
- Owned: apex domain (Firebase Hosting, Fastly cache) → 207 sitemap URLs → GitHub repo → Actions badge → Google Form.
- Structural: **outbound only.** 338 external links across 202 READMEs (269 arXiv, 37 DOI, 12 erdősproblems) and 103 unique evidence URLs; **no observed inbound citation, link, star, fork, repost or archive capture** (E15, E29, E30).
- Discursive: one public reply channel exists (GitHub issues, enabled) and has **never been used** (E23). The invitation page creates an explicit call-to-action with no visible uptake.

**Ecosystem vulnerabilities**
1. **Single-carrier dependency.** One account, one domain, one deploy pipeline, one badge. Removal or compromise of any one removes the narrative's only carrier. `[DER]`
2. **Narrative vacuum at the scrutiny point.** The 169 cited authors are the natural first critics; there is no thread, issue, comment field, mailing list or forum where their response would be visible. The first public reaction will therefore land on a blank surface — whichever frame arrives first (N4 included) occupies it. `[INF]`
3. **Brand-collision leakage.** Query space is owned by two unrelated "SOTA" research entities; the target is not indexed (E29). `[OBS]`
4. **No named human or institution.** "We", "the research team", "SOTA PROJECT" have no referent beyond a pseudonymous account and a privacy-registered domain (E13, E25). This raises the cost of correction and the payoff of impersonation. `[INF]`

**Confidence:** medium. Inventory and carrier map are well grounded for owned channels; external landscape rests on a partial search sample and a 2-day-old domain.

**Inference / alternative caution:** "No earned carriers" ≠ "no audience". With GA4 private and no referrer data, readership is unmeasured; 0 stars is not 0 readers. The most likely alternative to "ignored" is "not yet discoverable".

**Next discriminating check:** re-run `site:`/brand/name searches at +7 and +30 days; watch Wayback CDX growth; check Google Scholar / Semantic Scholar for citations of any result title; check whether `sotaresearch.org` begins appearing for the 169 author names.

---

### 2.2 `information_environment.coordinated_inauthentic_behavior_detection`

**Applicability:** limited. There is no multi-account activity dataset, no post stream, no hashtag. The only account-level population is GitHub (1 actor).

**Evidence used:** E15–E19, E20–E23, E25–E26, E29, E30.

**Co-activity matrix** `[DER]`
- Actors: 1 (contributor `continuable-intelligence`). Pairwise co-activity is undefined; timing analysis degenerates to a single-actor publication schedule.
- Commit timing: 15 commits on 6 calendar days; release-day bursts (e.g., 4 commits in 37 minutes on 23 Dec; 3 in 9 minutes on 5 Dec); otherwise gaps of 3–10 days. No sub-minute regularity, no cron, no schedule trigger (E22).
- Content: templated commit subjects ("Publish … N results", "Fix Lean verification for the December 11 release", "Withdraw the publication of 21 December 2026"), consistent with one generator + one operator.
- Network: 0 PRs, 0 issues, 0 forks, 0 stars, 1 branch, 1 workflow.

**Cross-reference to known CIB reporting** `[GAP]`
- No account handles, infrastructure or behavioural signatures can be matched to published takedown datasets (Meta/X/DFRLab/SIO) because no social accounts were discoverable under the brand. Searches for the brand returned unrelated entities and the repo itself.

**Cluster characterisation**
- Single cluster of size 1. No convergence across timing + content + network toward manufactured consensus, because there is no plurality of actors to coordinate.
- What *is* observable is a **machine-assisted production pipeline operated by one identity**, disclosed as such ("autonomously produces mathematical proofs"; "fully autonomous research"). Disclosure is the decisive difference from inauthentic behaviour: the organised, automated nature is not misrepresented. `[OBS + INF]`

**Attribution:** none. No separate attribution evidence chain exists, and none is warranted.

**Findings**
- **No evidence of CIB.** The 169 names are citation credits rendered from `paperData.evidence` and labelled "Names follow the printed credits" (E05); they are not accounts and show no co-activity. `[OBS]`
- **Institutional-claim asymmetry (not CIB).** The public voice is corporate-plural ("SOTA RESEARCH", "the research team", "SOTA PROJECT"), while the operating identity is a 2011 personal GitHub account with display name "Artist 0.4", 2 public repos, 3 followers, no organisation, no named humans, and a GoDaddy-privacy domain (E13, E25, E26). This is an accountability/transparency fact, not proof of concealed coordination; a small team or agency behind one account is equally consistent. `[OBS + INF]`
- **Alias trace.** One commit (2026-12-05, `497661c3e`) carries author email `741586+alvovich@users.noreply.github.com`, i.e. the *same account id* under a different login string; `api.github.com/users/alvovich` now returns 404 (E14, E17). The benign explanation — an account rename — is the most likely; it is recorded as an identity-continuity marker, not a coordination indicator. `[INF, medium]`

**Confidence:** medium-high for "no CIB evidence in available data"; low for any claim about the surrounding social space, which was not observable.

**Inference caution:** a single-operator pipeline is not evidence of concealment. One person with an agent, a small team behind one account, and an agency operating the brand are indistinguishable in this evidence.

**Weakest link / alternative / next check:** weakest link is the absence of any social or referral dataset. The alternative most likely to overturn the finding is coordination on a platform that could not be queried (X, Bluesky-authenticated, Discord/Telegram). Next check: watch GitHub stargazers/forks/events for clustered or new accounts; authenticated Bluesky/X search for the brand and result titles; monitor for clone sites or impersonating accounts.

---

### 2.3 `information_environment.information_flow_network_analysis`

**Applicability:** applied to two artifact graphs (internal relations; external citations) and one artifact timeline. Not applicable to audience diffusion (no propagation data).

**Evidence used:** E09, E10, E17, E18, E19–E21, E28, E03.

#### Graph A — internal "related results" (`paperData.edges`)

| Metric | Value |
|---|---|
| Nodes (results) | 202 |
| Edges | 206 (undirected relations; no self-loops; no duplicate pairs) |
| Endpoints resolving to a record | 206/206 |
| Nodes with ≥1 edge | 131 |
| **Isolates** | **71 (35.1%)** |
| Components | 113 (42 non-singleton) |
| Component sizes (top) | 13, 7, 7, 6, 5, 5, 4, 4, 4, 3×6… |
| Giant component | 13 nodes = **6.4%** of corpus |
| Giant diameter / avg shortest path | 1 / 0.92 (a star around one source) |
| Degree distribution | 1:53, 2:32, 3:13, 4:7, 5:6, 6:7, 12:13 |
| Mean degree | 2.04 (all nodes) / 3.15 (linked nodes) |
| Average local clustering (linked) | 0.355 (74 nodes > 0) |
| Unique relation "reasons" | 56 |
| Unique relation URLs | 36; **23 edges (11.2%) have `url: null`** |
| Edge concentration | Top source `arXiv:2611.10136` = 78 edges (37.9%); Erdős 288 = 21; Ambainis/Iraids/Nagaj EXACT conjecture = 15; Hoang token sliding = 10 → **124/206 = 60.2% from 4 sources** |
| Field homophily | **201/206 same-field (97.6%)**; 5 cross-field bridges |
| Field concentration | "Games, decisions and memory": 79/206 edges (38.3%) from 20 records (9.9%) |
| Edge direction in time | 83 same-cohort; 123 cross-cohort (59.7%); 67 alone between 4 Dec and 11 Dec |

**Top nodes** `[DER]`: twelve `bcmp-*` records plus `chromatic-memory-borel-games`, all degree 12, all in "Games, decisions and memory", all derived from the Bojańczyk–Casares–Manthe–Parys tree-games paper. The 13-node giant is a clique: every member links to every other.

**The 5 cross-field bridges** `[OBS]` — the only edges that move information between fields:
`isoholonomic-exact-minimum ↔ isoholonomic-mixed-tightness` (operator theory ↔ quantum information); `circulant-copositive-six-parrilo ↔ copositive-hierarchy-strictness` (polynomials ↔ moment problems); `divisible-cptp-intrinsic-time ↔ weyl-divisible-not-generated` (quantum information ↔ operator theory); `gaussian-ridge-approximation ↔ ridge-depth-separation` and `matrix-completion-threshold ↔ nuclear-bias-pairs` (optimal recovery ↔ learning theory/privacy). All five carry `url: null`.

**Interpretation.** The graph behaves like a **publication segmentation map**, not a citation network: a few source papers are split into many sibling results, and most results stand alone. Segmentation is legitimate and common, but it is also what a "202 results" count looks like when 13 of them come from one paper. `[INF]`

#### Graph B — citation / author layer

| Metric | Value |
|---|---|
| Cited authors in evidence index | 169 |
| Author→paper evidence pairs | 368 |
| Papers with ≥1 cited author | 132/202 (65.3%); **70 (34.7%) have none in the index** |
| Author degree distribution | 1:83, 2:46, 3:18, 4:8, 5:5, 6:5, 13:4 |
| Top authors | Bojańczyk, Casares, Manthe, Parys — 13 papers each (the same source paper) |
| Unique evidence URLs | 103 (top: `arXiv:2611.10136v1` = 40 pairs) |
| README external links | 338 total: arXiv 269 (79.6%), DOI 37 (10.9%), erdősproblems 12, hdl 2, erdősproblemaday 2, HAL 2, mathdiscoveries 2, 7 others ×1 |
| Problems with no external link | 3 |
| Shared-author projection | 123 components; giant 13 nodes (6.4%) — the same clique |

**Flow direction** `[OBS]`: information flows **in** from arXiv/DOI/Erdős-problem sources and **out** only via the site and repo. No observed inbound citation, fork, star, issue or archive capture. The corpus is currently a **citation sink**, not a node.

#### Graph C — artifact timeline (velocity)

| Date (UTC) | Event | Artifact |
|---|---|---|
| 27 Nov (stated) | Release 1, 45 results | No repo artifact until 2 Dec (the `web.app` host may predate it; start date not observable) |
| 2 Dec 22:01 / 22:11 / 22:13 | First commit; repo created; dispatch run green | repo, 45 results |
| 4–5 Dec 01:06–01:15 | +50 → 95; 3 commits; 2 cancelled runs, 1 green | 95 results |
| 11 Dec 18:25–21:15 | +89 → 184; 3 commits; 2 failures then green | 184 results |
| 21 Dec 21:56 | +13 → 197; run fails 3/5 groups | 197 |
| 22 Dec 03:32 | **Withdraw** → 184; run green but vacuous (1 skipped job) | 184 |
| 23 Dec 18:46 | Domain registered | — |
| 23 Dec 20:28–21:05 | +10 (failed on style gate) → 194; 4 commits; +8 consolidated → **202** | 202 at HEAD |
| 24 Dec 02:38 → 08:28 | HEAD run starts 5.5 h late; group 1 hits its configured 350-min timeout | 202 unverified |
| 25 Dec 01:01 / 01:33 | Site deploy; audit snapshot | site v? |

**Role classification** `[DER]`
- **Gatekeepers:** GitHub repo + Actions badge (the only place verification status is asserted); the single maintainer account (only writer).
- **Hubs:** four source papers (60.2% of internal edges); the 13-node BCMP clique.
- **Sinks:** the website (terminal display), the Google Form (terminal intake), GA4 (telemetry).
- **Bridges:** only 5 cross-field edges, all link-less — structurally weak bridges.
- **Seeds:** none observable; the corpus has no first-mover propagation trail because there is no propagation layer.

**Structural vulnerabilities** `[DER]`
1. Single-credential chokepoint: one unprotected `main`, one admin, no tags/releases → a credential compromise or force-push rewrites the entire public corpus with no immutable reference (E23).
2. Display-layer dependency: relations exist only in generated JS (`paperData`), not in the Markdown — **2/202 READMEs cross-link a sibling** — so removing the site removes the graph.
3. Isolation: 35.1% of results are discoverable only via search/filters, not by following links.
4. Verification bottleneck: 5 matrix groups, one of which (group 1) exceeds the job budget at corpus scale.

**Confidence:** high for the computed metrics; medium for any claim about how readers actually move (no traffic data).

**Inference caution:** sparse linkage may reflect an editorial choice (only explicitly "related" results are linked), not isolation of the underlying mathematics; the 13-node clique is a real shared-source cluster, not proof of duplication.

**Weakest link / alternative / next check:** weakest link is that edges are editorial metadata, not observed flow. Alternative: real reader flow follows search and the invitation page, not relations. Next check: obtain GA4/referrer aggregates from the owner, or compare crawl logs; test whether the 5 cross-field edges predict cross-field session paths.

---

### 2.4 `information_environment.platform_affordance_risk_assessment`

**Applicability:** applied. Threat-actor profile for this assessment: (a) an outside party wishing to borrow or damage the brand (impersonation, clone site, screenshot campaign); (b) an outside party abusing the public repo surface (spam, compute); (c) the operator's own ability to revise the record silently. Not assessed: state actors, paid amplification (no audience to amplify to).

**Evidence used:** E01–E08, E11–E16, E22–E27.

#### Affordance → vector matrix

| # | Feature (evidence) | Manipulation / integrity vector | Severity | Rationale | Lever |
|---|---|---|---|---|---|
| A1 | Public repo, **issues enabled, 0 used**; discussions off; PRs open (E15, E23) | Issue/PR spam, brigading, or a single hostile thread becoming the only public record; also the natural venue for authentic critique is empty | Low | No audience yet; token read-only | Detection / policy |
| A2 | `pull_request`-triggered CI on a public repo; `permissions: contents: read`; actions pinned by SHA (E22) | Compute abuse via attacker-controlled Lean/`lake` builds on hosted runners; no secret exfiltration path found | Low | Read-only token, SHA-pinned actions, no secrets in workflow | Design (already mitigated) |
| A3 | **No tags, no GitHub releases, unprotected `main`, single admin** (E23) | Silent corpus revision; "the 202 results you cited have changed"; no immutable release to appeal to | Medium | Cite-by-commit mitigates, but requires the reader to keep the SHA | Design (tags + protection) |
| A4 | **No license; community health 28%; no CoC/contributing/issue templates** (E27) | Mirroring/reuse ambiguity; no contribution or dispute process; no code-of-conduct lever against harassment | Low | Content is readable; default copyright applies | Policy |
| A5 | **Custom domain registered 2026-12-23** on a lapsed name (2005 robots.txt in Wayback), GoDaddy privacy, form-only contact, no MX, no SPF, DMARC `p=quarantine` reporting to registrar (E13, E14, E30) | Brand impersonation: clone site, spoofed email, fake "corrections" | Medium | Pathway is clear; default DMARC quarantine constrains naive spoofing, but no SPF and no owner-visible DMARC reports | Design + detection |
| A6 | **Firebase alias `sotaresearch-org.web.app` serves identical content**; canonical points to apex; no CSP, no X-Frame-Options (E01, E14) | Duplicate-host screenshots out of context; clickjacking/UI redressing | Low | Canonical mitigates SEO dilution; framing possible but low payoff | Design |
| A7 | **Google Form contact** for name/email/message; **no privacy notice** among the 5 pages (E06, E01) | Third-party processing without notice; lookalike-form phishing | Low | Data is minimal; but no stated controller or retention | Policy |
| A8 | GA4 with **consent mode v2**, ads denied, GPC/DNT honoured (E02, E07) | Analytics overreach | Low (mitigating) | Tag not loaded until opt-in; ad signals disabled | Design (already mitigated) |
| A9 | `robots.txt` blocks 10 training crawlers, **allows 3 AI search bots and `*`** (E11) | Content ingested by AI answer engines while excluded from training; compliance-dependent, unauthenticated | Low | Declarative only; no rate limiting or verification | Design |
| A10 | **`security.txt` 404**; no security contact (E01, E14) | No vulnerability-disclosure channel; a researcher with a finding has only a Google Form | Low | Low attack surface (static site) | Policy |
| A11 | Static, server-rendered 202 research pages + full sitemap (E12, E14) | High crawlability/scraping; also good for verifiability | Low | Dual-use; scrapers can mirror | Detection |
| A12 | **Withdrawal with no changelog/correction page** (E03 vs E17) | Counter-narrative "they quietly deleted 13 results"; no official correction record | Medium | Commit message is the only public trace | Policy |

#### Cross-feature interaction effects
- **A3 + A5 + A12 → "revision without notice" composite.** New generic domain + no tags/releases + no corrections page means the public record can change while citation anchors (the SHA) are the only defence. `[INF]`
- **A5 + A9 + A12 → impersonation payoff.** A new, generic, high-claim brand with a form-only contact and no institutional identity is cheap to clone; a fake "correction" or "retraction" page would be plausible and hard to refute through official channels.
- **A1 + verification concentration (see 2.5) → single-thread capture.** Because there is no discussion history, the first issue/thread/screenshot becomes the de facto public record of the project's quality.

**Mitigating affordances (balance):** SHA-pinned actions and read-only CI token; canonical tags; consent-mode analytics with GPC/DNT; HSTS and `nosniff`; commit-pinned citation instructions; fully static pages with no user accounts or upload surface; robots policy that distinguishes training from search.

**Confidence:** medium. All features are observed; severity is pathway-based rather than incident-based (no documented abuse of *this* target exists), and three of the highest-value mitigations are already deployed by the operator.

**Inference caution:** open issues, high crawlability and a public CI are dual-use; their presence is not evidence of abuse, and the operator's existing mitigations (DMARC, read-only CI, consent mode) lower the realistic risk.

**Weakest link / alternative / next check:** weakest link is the absence of incident precedent, which caps severity at "medium". Alternative: default DMARC + low profile make impersonation unprofitable, so real risk is lower. Next check: authorised spoof test against the domain; PR-triggered build test in a fork; confirm whether a CSP is planned at the Firebase layer; watch for clone domains/brands.

---

### 2.5 `information_environment.bot_and_automation_detection`

**Applicability:** applied at artifact level. There are no user accounts on the site and only one on GitHub, so per-account classification is a single-row exercise; the meaningful question is **benign automation vs inauthentic automation**.

**Evidence used:** E07, E08, E17–E22, E24, E28.

#### Site assets
| Asset | Behaviour | Classification |
|---|---|---|
| `visits.js` | Consent-gated GA4; loads tag only after opt-in; honours GPC/DNT; no ads | Benign telemetry `[OBS]` |
| `swarm.js` | WebGL particle system, 2,400/4,000 agents, boids-style; `prefers-reduced-motion` fallback | Presentation animation, **not** an automated actor `[OBS]` |
| Site surface | No accounts, comments, uploads, voting, chat or UGC | No bot surface `[OBS]` |

#### Repository
| Signal | Value | Reading |
|---|---|---|
| Commits / period | 15 / 21 days = **0.71/day** | Far below automation thresholds |
| Active days | 6 (2, 5, 11, 21, 22, 23 Dec) | Release-batch shaped |
| Intra-day bursts | 4 commits in 37 min (23 Dec); 3 in 9 min (5 Dec) | Batch publication, not steady cron |
| Inter-commit gaps | 3–10 days between releases | No periodic schedule |
| Identities | 1 author name ("SOTA PROJECT"), 1 account, 1 email domain pattern | Single operator |
| Message style | Templated ("Publish … N results"; "Fix Lean verification …") | Generator-assisted |
| Largest commit | 300 files, +75,164/−9 (E18) | Bulk generated corpus |
| CI | 1 workflow, `push`/`PR`/`dispatch`, **no `schedule`** (E22) | Automation is build-only |
| Artefact provenance | `papers.js` header "Generated by build-catalogue.cjs" | Build pipeline confirmed `[OBS]` |

**Classification** `[DER]`
- **Benign automation: yes** — a generator + CI + bulk commits. The AI authorship of the *content* is disclosed twice (README: "autonomously produces mathematical proofs"; about: "fully autonomous mathematical research"), so the organised/automated nature is not misrepresented.
- **Inauthentic automation: no evidence** — no sock accounts, no follower/star inflation (0 stars/forks), no scheduled posting, no duplicated accounts, no engagement pods.
- **Cyborg pattern likely** — commits show one human/agent operator invoking a build system (`skip-checks: true` trailer on the first commit; manual `workflow_dispatch` 12 min later), which is normal for AI-research projects and not a deception signal.

**False-positive risk:** stylometric "AI-generated" detection applied to the READMEs/PDFs would flag the corpus, but that detects **authorship automation**, not account automation — exactly the conflation the method warns against.

**Confidence:** high for "no inauthentic account automation"; medium for the human/agent split inside the operator (n=15 commits is too small for interval-entropy inference).

**Inference caution:** templated messages and bulk generated commits are expected from a content generator; they do not by themselves indicate inauthentic accounts, and stylometric "AI text" findings would answer a different question.

**Weakest link / alternative / next check:** weakest link is sample size. Alternative: the operator is itself an autonomous agent publishing on a schedule not visible in commit timing. Next check: longer commit series; author vs committer divergence; GPG signing; Actions `workflow_dispatch` actor identity; compare commit timestamps to runner start times (already 3–95 s to run creation, but 5 h 31 m to job start at HEAD).

---

### 2.6 `information_environment.trend_and_emergence_monitoring`

**Applicability:** applied as a **baseline cycle** (cycle 0). No prior baseline existed, so emergence is assessed against publication norms and internal cadence, not against a prior sweep.

**Evidence used:** E03, E09, E10, E12, E13, E17, E19–E21, E29, E30.

#### Baseline: cadence and breadth

| Cohort | Results | Cumulative | Results/day since prior release | Distinct fields |
|---|---|---|---|---|
| 2026-11-27 | 45 | 45 | 6.4 | 6 |
| 2026-12-04 | 50 | 95 | 7.1 | 9 |
| 2026-12-11 | 89 | 184 | 12.7 | 10 |
| 2026-12-21 (withdrawn) | 13 | 197 → 184 | — | — |
| 2026-12-23 | 18 (10 new + 8 consolidated) | 202 | 1.5 | 6 |

Field totals: combinatorics 29, operator theory 28, control 27, number theory 24, optimal recovery 23, quantum information 21, games/decisions 20, moment problems 12, learning theory 9, polynomials/potential theory 9. New fields appear at cohort 2 (quantum information, number theory, learning theory) and cohort 3 (polynomials/potential theory). `[DER]`

#### Signal log

| ID | Signal | Evidence | Velocity vs baseline | Stage | Authenticity | Escalate? |
|---|---|---|---|---|---|---|
| S1 | **"Consolidated studies" format introduced** — all 18 records of 23 Dec carry a `contribution` block; 6 fields | E09 (18 records with `contribution`), E17 (`fa9259a` "eight consolidated studies"), E03 (+18) | New format, 1 cohort | Seeding | Organic/owned (3 independent signals agree) | Yes — watch whether it becomes the default |
| S2 | **Withdrawal and republication** — publish 13 at 21:56Z, withdraw 03:32Z (5 h 36 m), republish 10 + 8 two days later | E17 (`b520eda`→`e18ec6c`→`00d8007`…`fa9259a`), E20 (3/5 groups failed), E03 (184 in log) | Correction event | Seeding | Organic/owned; self-corrected | Yes — correction-process signpost |
| S3 | **Custom-domain launch** — WHOIS creation 23 Dec 18:46Z; canonical/sitemap/robots all on apex; README still points to `sotaresearch-org.web.app` | E13, E12, E11, E28 (README line 18) | New carrier | Seeding | Organic/owned | Yes — migration incomplete |
| S4 | **Verification degradation** — 8/15 runs cancelled, 2 failed, 5 green; HEAD group 1 hit its 350-min timeout; badge "failing" | E19, E20, E14, E22 | Negative velocity in verification coverage | — | Operational | Yes — highest-priority signal |
| S5 | **Outreach to cited authors** — 169-name index, invitation page, "Discuss publicly on GitHub" | E05, E23 | 0 responses | Seeding | Organic/owned | Yes — response is the leading indicator of uptake |
| S6 | **No external uptake** — 0 stars/forks, 0 HN/Reddit, 0 Wayback, site: 0 | E15, E29, E30 | Flat at zero | Pre-seeding | — | No (baseline, not emergence) |

#### Emergence-stage classification
**Seeding.** Volume is non-trivial (202 results) but velocity is falling (12.7 → 1.5 results/day), carriers are 100% owned, the domain is 2 days old, and there is **no independent instance** of the narrative. This is not early-growth or acceleration: the three-signal rule fails for every *external* signal, and passes only for internal format changes (S1, S2, S3 each corroborated by ≥3 independent artifacts). `[DER]`

#### Correction-loop assessment
The operator detects and repairs verification failures, but repairs are **not surfaced as corrections**: 21 Dec publish → 3 group failures → withdraw 5.6 h later → 11 Dec needed 3 pushes to green → 23 Dec style-gate failure fixed in 17 min. The site and README show only the four clean releases; the withdrawal exists only in git. `[OBS + INF]`

#### Signposts for the next cycles (monitoring baseline)
1. A corrections/retraction page, or a release note that names the withdrawal.
2. Badge green at HEAD again; group 1 runtime under its configured timeout.
3. First external citation (Scholar/Semantic Scholar/arXiv), first inbound link, first star/fork from an identifiable researcher.
4. First issue/PR/discussion, especially from a cited author.
5. Independent Lean reproduction by a third party.
6. Submission to a peer-reviewed venue or arXiv preprint by the group.
7. Cadence change (weekly claim vs 12-day gap), and whether the "weekly" promise survives January.
8. Domain/WHOIS changes, MX/SPF added, privacy policy added.
9. Appearance of social/aggregator accounts under the brand (and any impersonators).
10. Result-count composition: how many new results derive from one source paper per cohort.

**Confidence:** medium. Cadence and format signals are solid; stage classification is robust to recency, but the *meaning* of the slowdown (consolidation vs exhaustion) is ambiguous with one cycle.

**Inference caution:** falling velocity may indicate consolidation, correction overhead, or exhaustion; one cycle cannot distinguish them, and the 23 Dec cohort is a repair cohort rather than a clean trend point.

**Weakest link / alternative / next check:** weakest link is four release events. Alternative: the cadence is batch-driven and will not persist; the 23 Dec cohort is a repair cohort, not a trend. Next check: re-snapshot in 7 and 30 days; compute results/day and field breadth; check for a corrections page; check whether the 23 Dec consolidated format recurs.

---

### 2.7 `information_environment.narrative_competition_analysis`

**Applicability:** applied. The competing external corpus is thin (no target-directed commentary found), so the map pairs the sponsor's frames with the counter-frames structurally available to critics, and labels which are observed vs latent.

**Evidence used:** E02–E05, E09, E10, E17, E20, E29.

#### Competition map

| ID | Core claim | Causal attribution | Moral evaluation | Remedy implied | Emotional frame | Rhetorical devices | Salience | Durability |
|---|---|---|---|---|---|---|---|---|
| N1 Autonomous scale | "AI now produces 202 new mathematical results in four weeks" | Continuable Intelligence's autonomy | Progress, frontier-breaking | Accept/celebrate; cite | Awe, hope | Numbers (202/10 fields/4 weeks), "fully autonomous", "SOTA" | High in owned space; 0 external | **Fragile** — every element is countable and checkable |
| N2 Verification-first | "Every result is a standalone Lean proof you can check" | Engineering discipline | Rigour, honesty | Verify yourself; cite by commit | Trust, craft | Concrete commands, pinned Lean 4.33.1, badge | Medium owned; 0 external | **Durable if builds reproduce**; currently contradicted by badge |
| N3 Invitation/credit | "We used your questions; let's work together" | Cited authors as originators | Respect, collaboration | Reply privately or on GitHub | Recognition, flattery | 169 named credits, "we would love to hear from you" | Low; no responses | Medium — depends on actual replies |
| N4 Sceptical | "Unreviewed, benchmark-style, count-inflated AI math" | Hype incentives | Sloppiness, hype | Demand peer review, independent checking | Suspicion, contempt | "no peer review", "not a paper", "salami-sliced" | Unknown external; no target-directed instance found | **Structurally advantaged** by real artifacts (see below) |
| N5 Collision | "SOTA research = SOTA2 / SOTA Lab" | Brand genericism | Confusion | — | — | Search-result adjacency | Higher than target in search | Persistent until brand distinguishes itself |

#### Salience, resilience, and frame advantage
- **Salience:** N1/N2 hold 100% of observable salience because they are the only carriers; there is no engagement metric external to the site. N4 has **no observed salience against this target** — the AI-math scepticism discourse returned by search is aimed at other systems. `[OBS]`
- **Resilience:** N2 is the only frame that survives checking, because Lean builds are reproducible and commit-pinned. N1 is brittle: a single screenshot of the failing badge, or a recount of the 13-result clique, materially weakens "202 results". N3 is brittle in the opposite direction: silence from 169 cited authors is ambiguous but reads as non-endorsement.
- **Frame advantage:** **unclaimed externally.** The domain is 2 days old and unindexed, so the "first credible narrative occupies the space" advantage has not been exercised. Whoever first describes the project to a mathematics audience — the operator, a critic, or an AI answer engine summarising the site — sets the frame. `[INF]`
- **Competition dynamics:** parallel tracks, not direct refutation. N1/N2 compete with professional norms (months-to-years per paper; 202 results in 26 elapsed days ≈ 7.8/day) rather than with a named rival. N4 is latent, not organised.

#### Rhetorical vulnerabilities (analysis only — no messaging recommendations)
**In the sponsor narrative:**
1. Verification claim vs failing public signal (badge "failing"; HEAD group 1 incomplete).
2. Count composition: 13 results from one source paper, 12 near-duplicate title pairs (Jaccard ≥ 0.6, one = 1.0), 70 records without an indexed cited author.
3. Withdrawal without notice; four clean releases presented.
4. No named human or institution behind "we"; form-only contact; personal 2011 account.
5. "Weekly" promise vs observed 12-day gap and falling velocity.

**In the sceptical narrative:**
1. 210 Lake projects across 202 problem directories (4,232 `.lean` files, all pinned to Lean 4.33.1) and 404 PDFs are checkable, not asserted.
2. Self-correction was fast (5.6 h withdrawal; 17 min style fix; 3-push recovery on 11 Dec).
3. Blanket "AI slop" claims are refutable by a single successful `lake build`; the corpus is unusually falsifiable.
4. The invitation page and printed credits pre-empt the "stolen credit" variant, at least procedurally.

**Confidence:** medium. The sponsor frames are well evidenced; the external competitive field is inferred from search results and professional norms, not from a sampled corpus of reactions.

**Inference caution:** with no external commentary sample, the sceptical frame's salience is unknown, not zero; the map describes available counter-frames, not an observed contest.

**Weakest link / alternative / next check:** weakest link is the absence of any external commentary sample. Alternative: a critical thread already exists on a channel not indexed (Lean Zulip, MathOverflow comments, X). Next check: targeted searches on Lean Zulip/MathOverflow/GitHub for the result titles; Scholar citation alerts; authenticated social search; monitor the first 5 issues/mentions and classify which frame they carry.

---

## 3. Findings

| ID | Finding | Severity | Confidence | Methods | Evidence |
|---|---|---|---|---|---|
| IE-NEM-01 | Ecosystem is single-carrier and owned-channel only; no earned carrier, link, star, archive capture or aggregator presence found | info | medium | narrative_ecosystem_mapping | E15, E29, E30 |
| IE-NEM-02 | Brand/query-space collision: "SOTA research" resolves to SOTA2 Research and SOTA Lab; target not surfaced | medium | medium | narrative_ecosystem_mapping | E29 |
| IE-NEM-03 | Audience is the 169 cited authors (incl. high-profile names); zero observed responses; public scrutiny venue unused | medium | high (counts) / medium (reading) | narrative_ecosystem_mapping, narrative_competition_analysis | E05, E23, E09 |
| IE-NEM-04 | Citation flow is inbound-only: 338 external links in READMEs, no observed inbound citation | info | medium | narrative_ecosystem_mapping, information_flow_network_analysis | E28, E29 |
| IE-CIB-01 | No evidence of coordinated inauthentic behavior: 1 account, 1 contributor, 0 PRs/issues/forks/stars; 169 names are credits, not accounts | info | medium-high | coordinated_inauthentic_behavior_detection | E16, E17, E23, E05 |
| IE-CIB-02 | Accountability asymmetry: corporate-plural voice operated from a 2011 personal account ("Artist 0.4"), no org, privacy domain, no named humans | medium | high (metadata) / low (intent) | coordinated_inauthentic_behavior_detection, platform_affordance_risk_assessment | E25, E26, E13, E05 |
| IE-CIB-03 | Identity alias trace: one commit uses `741586+alvovich@` (same id, different login); benign rename most likely | info | medium | coordinated_inauthentic_behavior_detection, bot_and_automation_detection | E17, E14 |
| IE-IFN-01 | Relation graph is sparse/star-shaped: 71/202 isolates (35.1%), 113 components, giant 13 (6.4%), diameter 1, clustering 0.355; 23 edges (11.2%) link-less | low | high | information_flow_network_analysis | E09 |
| IE-IFN-02 | Extreme concentration: 4 sources = 60.2% of edges; 97.6% same-field; Games field 38.3% of edges from one paper; 12 near-duplicate title pairs | medium | high (computed) / medium (reading) | information_flow_network_analysis, narrative_competition_analysis | E09, E10 |
| IE-IFN-03 | Inbound dependence on arXiv (79.6% of external links) and 103 unique evidence URLs; 3 problems carry no external link | info | high | information_flow_network_analysis | E09, E28 |
| IE-IFN-04 | Publication-layer graph not mirrored in source: 2/202 READMEs cross-link siblings; relations exist only in generated JS | low | high | information_flow_network_analysis | E28, E09 |
| IE-PAR-01 | Verification-signal concentration and failure: one badge; HEAD run group 1 hit its configured 350-min timeout at 5h50m; badge "failing"; last substantive green at `e7d8a14` (197 results) | high | high | platform_affordance_risk_assessment, bot_and_automation_detection, trend_and_emergence_monitoring | E14, E19, E20, E21, E22 |
| IE-PAR-02 | Provenance immutability gap: no tags/releases, unprotected `main`, single admin, no license | medium | high | platform_affordance_risk_assessment | E23, E15, E27 |
| IE-PAR-03 | Correction opacity: 13-result release withdrawn after 5h36m; no correction/changelog page; only git records it | medium | high | platform_affordance_risk_assessment, trend_and_emergence_monitoring | E17, E03, E20 |
| IE-PAR-04 | Impersonation surface: 2-day-old generic domain, privacy registration, form-only contact, no MX/SPF, DMARC default quarantine with registrar-only reporting, duplicate web.app host, no CSP | medium | medium-high | platform_affordance_risk_assessment | E13, E14, E06, E01 |
| IE-PAR-05 | Privacy/governance gaps: Google Form processing without privacy notice; `security.txt` 404; community health 28% | low | high | platform_affordance_risk_assessment | E06, E01, E27 |
| IE-BAD-01 | No bot surface on the site: no accounts/comments/UGC; analytics consent-gated; animation only | info | high | bot_and_automation_detection | E07, E08 |
| IE-BAD-02 | Repository automation is benign and disclosed: 0.71 commits/day, 6 active days, no schedule, one identity, templated messages, generated 300-file commit | info | high | bot_and_automation_detection | E17, E18, E22 |
| IE-BAD-03 | Burstiness is batch-shaped, not machine-regular: 4 commits/37 min on 23 Dec; 3 in 9 min on 5 Dec; 3–10 day gaps; run creation 3–95 s after push; HEAD jobs started 5 h 31 m later | info | medium | bot_and_automation_detection | E17, E19 |
| IE-BAD-04 | Automation is disclosed in README and About; no misrepresentation of organised/automated nature | info | high | bot_and_automation_detection, coordinated_inauthentic_behavior_detection | E28, E03 |
| IE-TEM-01 | Cadence: +45/+50/+89/(+13 withdrawn)/+18; velocity 6.4→7.1→12.7→1.5 results/day; field breadth 6→9→10→6; first release predates its public artifact by 5 days | info | high | trend_and_emergence_monitoring | E03, E10, E17 |
| IE-TEM-02 | Emergence stage = seeding: owned carriers only, no independent instance, 2-day-old domain | info | medium | trend_and_emergence_monitoring | E13, E15, E29 |
| IE-TEM-03 | Correction loop exists and is fast, but corrections are not surfaced: 5.6 h withdrawal, 17 min style fix, 3-push recovery on 11 Dec | medium | high | trend_and_emergence_monitoring | E17, E20, E21 |
| IE-TEM-04 | Ten signposts defined for future cycles (corrections page, badge state, external citation, issue activity, independent reproduction, peer review, cadence, domain/DNS, social/impersonation, count composition) | info | high | trend_and_emergence_monitoring | §2.6 |
| IE-NCA-01 | Sponsor master narrative holds its own space with zero external salience; frame advantage unclaimed externally; durability rests on Lean reproducibility, currently constrained by the badge | medium | medium | narrative_competition_analysis | E02, E03, E14 |
| IE-NCA-02 | Latent counter-narrative vulnerabilities are all artifact-grounded: count composition, no peer review, withdrawal opacity, no named accountability, 34.7% records without indexed cited author | medium | medium | narrative_competition_analysis | E09, E17, E25 |
| IE-NCA-03 | Sponsor resilience assets are real: 210 Lake projects/4,232 files, fast self-correction, commit-pinned citations, procedural credit to 169 authors | info | high | narrative_competition_analysis | E28, E17, E05 |
| IE-NCA-04 | Brand-collision confusion competes for the brand's search space and attribution | medium | medium | narrative_competition_analysis, narrative_ecosystem_mapping | E29 |

**Severity distribution:** high 1 · medium 11 · low 3 · info 13 (28 findings). **Overall:** the information-environment risk of this project is **low-to-moderate**, dominated by provenance/verification-signal and accountability issues, **not** by manipulation or inauthentic amplification. The single high finding is an accuracy/verification-signal problem, not an influence-operation finding.

---

## 4. Machine-readable mirror

The JSON mirror follows in `information-environment.json`; it carries the same findings, metrics, evidence register, signposts, and per-method applicability/confidence/next-check fields.
