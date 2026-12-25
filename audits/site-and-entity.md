# Site and Entity Audit — SOTA RESEARCH / sotaresearch.org

**Target:** `https://sotaresearch.org/` and `github.com/continuable-intelligence/continuable-intelligence-mathematical-results` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Audit date:** 2026-12-25 UTC (report date 2026-12-24 America/Los_Angeles)
**Evidence:** `sources/site/*` (fetched 2026-12-25T01:33Z), `sources/github/*`, read-only clone at `/Volumes/GitVault/Local/tmp/sota-source`, live read-only `curl`/`gh api`/`openssl`/`web_search`/Wayback CDX checks.
**Machine-readable mirror:** `data/site_entity_evidence.json` (`SE-01`…`SE-16`).

---

## BLUF

- **The technical collection is real and unusually reproducible, but its central trust signals are weaker than presented.** The catalogue has 202 records, 202 guides, 202 paper PDFs, 210 Lean projects, 4,232 `.lean` files, 1,267 declarations, and 210/210 pins to Lean `4.33.1` and one Mathlib revision. Against that, the GitHub Actions badge for the workflow named **“Lean checked” is currently failing**; the pinned commit has **no successful CI run**, and the last green run predates the 18 newest results.
- **A second trust claim is unverifiable.** **194 of 202** guide PDFs contain the phrase “complete proof checked by the Lean proof assistant and by an independent audit”, but only **45** carry the detailed footnote with SHA-256 and axiom-restriction language; **149** mention independent audit without that detail, and **8** lack the phrase. No auditor, audit report, SHA-256 list, or axiom-check output is published; the public workflow implements none of those checks.
- **The core “fully autonomous” claim is unsubstantiated in public evidence.** No methodology page identifies the system, model, human oversight, autonomy boundary, failure rate, or evaluation. The site’s own hedges (“a form, stated by us”, “cited, not read”, “did not build”) are a positive counter-signal, not a substitute for method disclosure.
- **Entity identity is thin and self-asserted.** Three names — *SOTA RESEARCH*, *Continuable Intelligence*, *SOTA PROJECT* — resolve to a **single renamed GitHub User account with a personal-style profile**, created in 2011 (not an organization), one contributor, zero stars/forks, no license, and no legal entity/team/funding disclosure. Private contact is a **Google Forms** endpoint; a public GitHub issues path is offered but unused. The domain was registered **2026-12-23**, the repo **2026-12-02**.
- **Privacy engineering is comparatively strong; legal transparency is not.** Analytics is opt-in (default denied), GPC/DNT honored, ad features off, page identity fixed, cookies deleted on decline, and contact posts with `no-referrer`/`credentials: omit`. But there is no standalone privacy policy or terms page, no controller identity, no contact-retention statement, and no license.
- **Framing is promotional rather than deceptive in the evidence seen.** Authority transfer from Lean/GitHub/169 named mathematicians and volume metrics is present; fear/urgency, astroturfing, multi-account amplification, and coordinated inauthentic behavior are absent. The best description is a **new, self-published, technically substantive project with trust-signal inflation and identity opacity**, not a demonstrated disinformation operation.
- **Bottom line for use:** treat the catalogue as a **source of checkable formal artifacts**, not as peer-reviewed research or an attested all-green verification. Cite only after per-result build/citation checks; do not rely on the badge, the audit footnote, or the autonomy claim without operator-supplied provenance.

---

## 1. Scope, evidence, and confidence

### 1.1 What was examined

| Area | Coverage | Principal evidence |
|---|---|---|
| Site pages | `index`, `about`, `catalogue`, `invitation`, `contact`; one live research page | `sources/site/*.html`; live `research/tetrablock-parrott-four-by-four/` |
| Static assets | 20 saved; 5 referenced assets (pages.js, contact.js, contact.css, KaTeX JS/CSS) absent from manifest; live 200 checks | `sources/site/assets/*`; `MANIFEST.json` |
| Site metadata | DNS, WHOIS, TXT, HTTP headers, TLS, robots, sitemap, 404 paths | `network.txt`, `MANIFEST.json`, live checks |
| GitHub | Repo metadata, 15 commits, 1 contributor, 15 workflow runs, job subsets, workflow YAML | `sources/github/*` |
| Source clone | 202 problem dirs, 202 guides, 202 paper PDFs, 210 Lean roots, 4,232 `.lean` files | `/Volumes/GitVault/Local/tmp/sota-source` |
| Public corroboration | Web search, Wayback CDX, GitHub engagement, name-collision checks | live 2026-12-25 |

### 1.2 Evidence labels used

- **Observed:** directly present in a supplied file, HTTP response, API result, or local file scan.
- **Derived:** a count/consistency result computed from observed files (e.g., 194/202 guide matches).
- **Inference:** an interpretation that goes beyond the observation (e.g., “personal account repurposed”); always paired with an alternative.
- **Unknown:** not obtainable from public evidence (e.g., who funded the work; whether an internal audit occurred).

### 1.3 Confidence posture

High confidence for counts, headers, domain/repo dates, file presence, and the failing badge. Medium confidence for the meaning of “autonomous”, the reality of the independent audit, and the intent behind identity choices. Low confidence for anything requiring internal records, funding, form responses, or server logs.

---

## 2. Entity identity and infrastructure

### 2.1 Identity map

| Label | Where it appears | What public evidence establishes | What it does not establish |
|---|---|---|---|
| **SOTA RESEARCH** | Site title, wordmark, footer, `about.html:35` | A brand on `sotaresearch.org`; canonical tags to that domain | A company, nonprofit, university group, or registered entity |
| **Continuable Intelligence** | `about.html:36`, `README.md:16` | A named system/programme said to “autonomously produce mathematical proofs” | What the system is, its model/provider, who operates it, or its autonomy boundary |
| **SOTA PROJECT** | Citation author (`about.html:69`), BibTeX (`publication.js:78-85`), commit author (`pinned_commit.json`) | A collective pseudonym used consistently for authorship and commits | A legal person, institution, or accountable author |
| **sotaresearch.org** | Canonical domain, WHOIS, Firebase TXT | Domain registered 2026-12-23; Firebase Hosting; Google Trust Services TLS | Registrant identity (WHOIS redacted); organizational affiliation |
| **continuable-intelligence** | GitHub owner | A GitHub **User** account, id 741586, created 2011-04-20, display name “Artist 0.4”, 2 public repos | An organization, team, or verified institutional account |

The three brands are not cross-linked to a legal entity anywhere on the site. There is no “team”, “owners”, “funding”, “contact address”, or “impressum” page. The only **private** contact channel is the Google Form at `contact.html:36`; a public GitHub issues path is also offered (`invitation.html:39`) but currently unused.

### 2.2 Domain, DNS, and TLS

Observed in `sources/site/network.txt` and live checks:

| Field | Value | Evidence |
|---|---|---|
| Registrar | GoDaddy.com, LLC | `network.txt:90` |
| Created | **2026-12-23T18:46:42Z** | `network.txt:88` |
| Updated | 2026-12-23T18:46:43Z | `network.txt:87` |
| Expiry | 2028-12-23T18:46:42Z | `network.txt:89` |
| Nameservers | `ns59.domaincontrol.com`, `ns60.domaincontrol.com` | `network.txt:99-100` |
| A record | `199.36.158.100` | `network.txt:8` |
| AAAA | none | `network.txt` |
| MX | **none** | `network.txt:19-21` |
| TXT | `hosting-site=sotaresearch-org` | `network.txt:23` |
| DNSSEC | unsigned | `network.txt:101` |
| TLS | Google Trust Services WR3; issued 2026-12-24T01:08:50Z; expires 2027-03-23T20:56:59Z; SAN only `sotaresearch.org` | live `openssl s_client`, 2026-12-25 |

**Inference:** the domain is two days old at snapshot and its TLS certificate was issued the day after registration; this is consistent with a first deployment on Firebase, not with a long-standing institutional domain. **Alternative:** the project may have operated on the Firebase default domain (`sotaresearch-org.web.app`) before acquiring the branded domain; the README still links that default domain (`README.md:18`). No public DNS history was obtained, so the prehistory is unknown.

**Evidence gap:** WHOIS registrant is redacted; no corporate registry, trademark, or certificate-transparency history was retrieved (`crt.sh` unavailable). The domain-to-GitHub link is established only by site content and `results.js` (`repo`, `commit`), not by DNS or registry data.

### 2.3 GitHub account and history

Observed at `https://api.github.com/users/continuable-intelligence` and in `repo.json`:

| Field | Value |
|---|---|
| Login | `continuable-intelligence` |
| Type | **User** (not Organization) |
| Account id | 741586 |
| Created | **2011-04-20T14:52:23Z** |
| Profile updated | 2026-12-15T21:54:34Z |
| Display name | `Artist 0.4` |
| Followers / following | 3 / 2 |
| Public repos | 2 |
| Hireable | true |
| Org endpoint | `404 Not Found` |

The account predates the project by ~15 years and has a personal-style display name. Two independent public traces show it was **renamed** from an earlier login:

1. The initial project commit uses `741586+alvovich@users.noreply.github.com` (`sources/github/commits.json`, commit `dc2042a7`), while later commits use `741586+continuable-intelligence@users.noreply.github.com`.
2. The earlier `RNT-LIGHT` repository README still links `github.com/alvovich/RNT-LIGHT` (`https://github.com/continuable-intelligence/RNT-LIGHT`, README line 3).

`RNT-LIGHT` is a prior public Lean 4 formalization repo created 2025-10-07, pushed 2026-09-07, Apache-2.0, 0 stars. Its README publicly names a project director and its commits carry a personal email. **This audit does not reproduce the personal name or email**; the point is that the same account has a named, licensed prior project, while the SOTA project itself uses only the `SOTA PROJECT` pseudonym and no license.

The SOTA repo:

| Field | Value |
|---|---|
| Created | **2026-12-02T22:11:43Z** |
| Pushed | 2026-12-23T21:06:57Z |
| Size | 116,395 KB |
| License | **null** (no `LICENSE` file) |
| Stars / forks / watchers | 0 / 0 / 0 |
| Issues / PRs / releases / tags | 0 / 0 / 0 / 0 |
| Commits | 15 |
| Contributors | 1 |
| Branches | `main` only |
| Commit verification | all `verified=false` (unsigned) |
| Commit author | `SOTA PROJECT` + GitHub noreply address |

**Inference:** this is a single-operator project hosted on a long-standing personal account, not an institutional organization. **Alternative:** a deliberate pseudonymous collective using one maintainer's account; the prior Apache-2.0 repo is evidence of genuine technical continuity, not of an institutional entity.

### 2.4 Contact and public corroboration

- **Contact:** a Google Form (`contact.html:36`), fields name/email/message, no published email address and no MX record. The privacy modal discloses that the fields go directly to Google Forms (`visits.js:111-114`).
- **GitHub discussion:** `invitation.html:39` links “Discuss publicly on GitHub” to `issues/new`; the repo has issues enabled (`repo.json has_issues:true`) but **0 issues and 0 PRs**.
- **Wayback CDX:** no captures for `sotaresearch.org` or `sotaresearch-org.web.app` (2026-12-25).
- **Web search:** only the GitHub repo and unrelated `SOTA2 Research`/`sota.io` name collisions; no press, institutional, or independent review.
- **Engagement:** 0 stars, 0 forks, 0 watchers, 0 issues, 0 PRs.

**Inference:** all substantive provenance is self-referential (site and repo controlled by one operator). This is expected for a two-day-old project and is **not** evidence of wrongdoing; it does mean there is no independent corroboration to rely on.

---

## 3. Claim-by-claim verification

| ID | Claim (verbatim or close) | Site/source ref | Independent check | Verdict | Confidence |
|---|---|---|---|---|---|
| C1 | “Our goal is fully autonomous mathematical research.” | `about.html:35`; `index.html:13` | No method/model/oversight artifact | **Unverified / aspirational** | Medium |
| C2 | “Continuable Intelligence autonomously produces mathematical proofs.” | `README.md:16`; `about.html:36` | Artifacts show a Lean catalogue + CI, not end-to-end autonomy | **Unverified** | Medium |
| C3 | “202 results · 10 fields” | `about.html:48` | 202 unique records; 10 fields; 45+50+89+18=202 | **Verified** | High |
| C4 | “We aim to publish new results weekly.” | `about.html:49` | Intervals 7, 7, 12 days; one 13-result release withdrawn | **Partially supported** | High |
| C5 | “Each project pins Lean 4.33.1 and its Mathlib revision.” | `about.html:56` | 210/210 `lean-toolchain` = `leanprover/lean4:v4.33.1`; 210/210 Mathlib rev `0df444a…` | **Verified** | High |
| C6 | “Our GitHub workflow builds every project.” | `about.html:56` | Workflow is changed-only by default; Lean tab qualifies it; badge failing | **Overstated / partial** | High |
| C7 | “Lean checked” badge | `README.md:3` | Badge title “Lean checked - **failing**”; no successful run at pinned SHA | **Contradicted at audit time** | High |
| C8 | “Each entry includes a guide, a research paper and a proof you can check in Lean.” | `about.html:37` | 202/202 guides; 202/202 paper PDFs; 202/202 lean dirs; 210 roots; 1,267 declarations | **Structurally supported** | High |
| C9 | “Independent audit” | 194/202 `GUIDE.pdf` mention; **45/202** carry the detailed SHA-256 + axiom footnote; 149 without detail; 8 absent | No auditor/report/hashes/axiom output; workflow lacks checks | **Unverified** | Medium |
| C10 | “A form, stated by us” | 8 records / 67 paper occurrences | Explicit hedge for variants of published forms; also “cited, not read”, “did not build” | **Supported labeling practice** | High |
| C11 | Citation “Cite the paper by SOTA PROJECT … include the Git commit.” | `about.html:69`; `publication.js:66-86` | `@misc`, collective author, Git revision note, pinned PDF URL; no venue/DOI | **Mechanically supported; quality caveat** | High |
| C12 | “Index of names” (169) | `invitation.html:34-50` | 169 names, 368 links, 169/169 evidence URLs; sampled arXiv author matches | **Count/attribution verified; endorsement limited** | High |
| C13 | “New theorems and counterexamples” | `index.html:14` | Mix of new results and independent proofs of prior results (`README.md:16`) | **Partially supported** | High |
| C14 | Privacy policy / terms / license | `visits.js:98-114`; 404s; `repo.json license:null` | Privacy only in modal; no terms; no LICENSE | **Partial / absent** | High |
| C15 | AI-crawler policy | `robots.txt:1-23` | Blocks 10 training crawlers; allows 3 search crawlers; sitemap | **Verified declarative policy** | High |

### 3.1 The central discrepancy (C6/C7)

The About page says the workflow **“builds every project”** (`about.html:56`). The Lean tab in the same product is more precise:

> “The workflow builds new or changed Lean projects. Identical projects retain their previous verification.” — `publication.js:123`

The workflow YAML indeed defaults to `scope=changed` and recovers previously successful groups. That is a reasonable engineering choice, but it means the About wording is stronger than the process.

Worse for the trust signal: the workflow is named **“Lean checked”**, and its public badge currently says **failing**:

- Badge SVG fetched 2026-12-25: `<title>Lean checked - failing</title>`.
- Pinned commit `fa9259a1` run `51438228280` at 2026-12-23T21:06:59Z: **cancelled**; its “Build proof projects” job was `skipped`.
- Preceding publication run `00d80073` (`51430986641`) at 2026-12-23T20:28:57Z: **failure**; groups 1, 3, 5 failed, groups 2, 4 succeeded.
- Last success: `e18ec6c6` at 2026-12-22T03:34:03Z, when the collection had **184** results — before the 18 newest results.
- Run totals in the snapshot: 5 success, 2 failure, 8 cancelled.

**Observed:** the public badge does not attest the 202-result catalogue at the published revision. **Inference:** at minimum one build group (group 1) lacked a green post-repair run; some newest projects may still pass inside cancelled/failed runs. This is not a finding that the proofs are wrong; it is a finding that the **“Lean checked” signal is not green** and cannot be used as an all-project attestation.

### 3.2 The “independent audit” claim (C9)

The most detailed guide footnote is specific:

> “Independent audit: for each package, the delivered Lean project was extracted from the archive and built with its pinned dependencies; its proofs were found to use only the axioms propext, Classical.choice and Quot.sound; the delivered files were bound to their audited versions by SHA-256; and the note was compared with its formal statements.”
> — e.g., `problems/affine-recovery-gap/GUIDE.pdf`, page 1, footnote 1

- **Derived (normalized-whitespace `pdftotext` scan, 2026-12-25):** **194/202** guides contain both “independent audit” and “complete proof checked by the Lean proof assistant”; **45/202** also contain both “SHA-256” and propext/axiom language (the detailed footnote above); **149/202** mention independent audit without the detailed footnote; **8/202** lack the phrase (`borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`).
- **Observed:** the repo contains only `.github/workflows/lean.yml`, `.gitignore`, `README.md`, and `problems/`; there is no audit report, hash manifest, or axiom-check script.
- **Observed:** `workflow_file_lean.yml` contains no `axiom`, `propext`, `sha256`, or audit step.
- **Observed:** no 64-hex SHA-256 digest appears in any guide.

**Inference:** the 45 detailed claims set out a checkable procedure but publish no artifacts; the 149 generic mentions are a weaker trust signal; the 8 without the phrase do not carry the claim at all. Either an internal independent audit occurred outside the public repo (plausible for the 45; the procedure is detailed enough to be real), or the claim is unsupported. Either way, a reader cannot verify it. This is a **provenance gap in a trust claim**, not proof of fabrication.

### 3.3 What the artifacts do support

- **202/202** problem dirs contain `GUIDE.pdf`, a paper PDF, and a `lean/` directory.
- **210** Lake roots across 202 dirs; **4,232** `.lean` files; **1,267** declarations; minimum **1** declaration per record; no record with zero declarations.
- **210/210** `lean-toolchain` files pin `leanprover/lean4:v4.33.1`.
- **210/210** `lake-manifest.json` files pin the same Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`.
- **169/169** names in the index have at least one evidence URL; **368** name-to-record links; **310** arXiv, **38** DOI, plus theses/publisher pages.
- Sampled attributions match:
  - A. Ambainis → arXiv 1608.02374, authors Ambainis/Iraids/Nagaj;
  - T. Tao → arXiv 2610.36207, authors Carter/O’Bryant/Tao;
  - N. Zubić → arXiv 2604.14501, authors Zubić/Li/Wang/Scaramuzza.

These are meaningful positive controls. They do **not** establish mathematical novelty, significance, peer review, or the autonomy claim; those are separate questions (Lean proof validity and citation provenance are outside this audit).

### 3.4 Hedging is a positive counter-signal

The corpus does not present every result as a settled theorem. It explicitly says:

- “a form, stated by us” in **8** catalogue records (and **67** paper occurrences), for variants of published results;
- “cited, not read” **114** times in papers, flagging unverified secondary citations;
- “did not build” once, for an external all-sets counterexample Lean project that the authors did not build;
- “does not decide” / “does not answer” for open problems.

This is exactly the kind of scope labeling a claim audit wants. It reduces the likelihood of deliberate overclaiming, even while the headline autonomy/audit claims remain unverified.

---

## 4. Privacy and security posture

### 4.1 What is done well

**Analytics is genuinely consent-gated.** `visits.js` begins “Basic consent mode. The Google tag is absent until the visitor opts in.” (`visits.js:1`). Observed controls:

- `analytics_storage: 'denied'` default; ads denied and data redacted (`visits.js:15`, `49-58`).
- `navigator.globalPrivacyControl` and `navigator.doNotTrack === '1'` honored (`visits.js:18-19`).
- Choice stored in `localStorage`; a decline sets the GA disable flag and deletes `_ga` cookies (`visits.js:67-79`).
- `allow_google_signals: false`, `allow_ad_personalization_signals: false`, `allow_enhanced_conversions: false`.
- `page_location` is reconstructed from a generated page key, not `document.URL`; catalogue searches (hash) and contact fields are excluded (`visits.js:44-58`).
- The Google tag is only injected after `measure()` (`visits.js:60-64`), with `referrerPolicy='no-referrer'`.
- On the Firebase default domain, `eligible` is false because `location.origin !== 'https://sotaresearch.org'` (`visits.js:6,14`), so analytics does not run there.

**Contact is direct and minimally retained.** `contact.js` posts `URLSearchParams(FormData)` to Google Forms with `mode:'no-cors'`, `credentials:'omit'`, `referrerPolicy:'no-referrer'`, and a 30-second abort (`contact.js:35-38`). The response is explicitly described as opaque: “This status describes browser submission only, never storage or email delivery” (`contact.js:33-34`). There is no local storage of the message.

**Client-side injection surface is small.** Generated templates use `innerHTML` with static markup; user/record text is assigned with `textContent` or escaped by `Publication.prose` (`publication.js:1-12`). Markdown links are restricted to `http:`/`https:` and rendered with `rel="noopener"`; KaTeX runs with `trust:false`; there is no `eval`, `document.write`, `srcdoc`, or `javascript:` URL. No DOM-XSS sink reachable from the URL hash, search box, or contact fields was found.

**Transport defaults are reasonable.** HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, and a conservative cache policy are present (`MANIFEST.json files[0].headers`).

**Crawler policy is deliberate.** `robots.txt` blocks GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, meta-externalagent, Amazonbot, Bytespider, cohere-ai, and AI2Bot; it allows OAI-SearchBot, Claude-SearchBot, PerplexityBot, and general crawlers, and declares the sitemap (`robots.txt:1-23`). This is a declarative opt-out, not enforcement.

### 4.2 Gaps

| Gap | Observation | Risk | Evidence |
|---|---|---|---|
| No CSP | No `Content-Security-Policy` on any page | No defense-in-depth if first-party JS is compromised; contact PII surface | `MANIFEST.json files[0].headers`; live `curl -I` 2026-12-25 |
| No framing/permissions policy | No `X-Frame-Options`, `Permissions-Policy`, COOP/CORP | Clickjacking/framing; low because no auth/session | same |
| HSTS scope | `max-age=31556926` without `includeSubDomains`/`preload` on apex | Downgrade risk on any future subdomain | `MANIFEST.json files[0].headers` |
| No `security.txt` | `/.well-known/security.txt` and `/security.txt` 404 | No vulnerability-disclosure channel | live 404, 2026-12-25 |
| No standalone privacy/terms | `/privacy.html`, `/terms.html` 404; no footer link | Notice is only in JS; not citable/crawlable; controller identity absent | live 404; grep of all HTML |
| Firebase default domain | `sotaresearch-org.web.app/catalogue.html` 200, no canonical | Duplicate origin; brand/SEO confusion; alternate crawler path | `sources/site/hosting.web.app/catalogue.html` |
| No license | `repo.json license:null`; no `LICENSE` | Reuse/redistribution/training terms unclear | `repo.json`; repo tree |
| Contact form abuse | Public Google Form, no visible CAPTCHA/honeypot | Spam; impersonation pretext | `contact.html:36-45`; `contact.js:35-38` |
| `favicon.ico` 404 | 404 but SVG favicon is declared | Cosmetic; unnecessary request noise | live 404; `index.html:25` |
| Sitemap no `lastmod` | 207 URLs, no freshness metadata | Weak change signaling | `sitemap.xml` |

### 4.3 Privacy disclosure: what is said and what is missing

The modal says, in detail:

- Firebase Hosting/Google Cloud Logging collect time, IP, approximate city/country, full URL including query parameters, referrer, browser/device, status, size, and timing; retained **30 days**; access restricted (`visits.js:105-107`).
- GA4 receives page address/title, referring domain, browser/device; catalogue searches and contact fields are excluded (`visits.js:108-109`).
- Contact name/email/message go directly to Google Forms; they stay out of hosting logs (`visits.js:111-112`).
- A link to “How Google uses data” (`visits.js:113-114`).

**Missing:** data-controller identity and address, jurisdiction, legal basis, contact-submission retention, deletion/access process, Google Forms/GA subprocessor terms, and a stable policy URL. The privacy modal is appended by JavaScript on every page (`visits.js:118-119`), but there is **no privacy link in any HTML nav/footer** (grep count 0). If EU/UK visitors are in scope, this is a material Art. 13-type transparency gap; the audit does not make a legal conclusion.

### 4.4 Duplicate origin and AI policy interaction

`sotaresearch-org.web.app` serves the same catalogue (`hosting.web.app/catalogue.html`), including the GA measurement ID, but analytics is disabled there by the origin check. The catalogue has **no canonical link**, so search engines can index both hosts. `robots.txt` on the default domain is identical and declares the custom-domain sitemap. This is a low-severity hygiene issue, not a harmful behavior.

---

## 5. Trust, framing, and influence analysis

### 5.1 Trust model (competence / benevolence / integrity)

| Dimension | Signals | Counter-signals | Net |
|---|---|---|---|
| **Competence** | Pinned commit; 210/210 Lean pins; 4,232 Lean files; 1,267 declarations; 202 guides/papers; reproducible commands | Badge failing; no successful run at pinned SHA; no peer review | **Strong technical, weak assurance** |
| **Benevolence** | Free access; no ads; consent-gated analytics; credit to prior authors | No license; no controller identity; names without explicit no-endorsement/removal notice | **Mixed** |
| **Integrity** | Explicit “stated by us” / “cited, not read” / “did not build” hedges; commit-pinned citations | Unsupported audit claim; failing badge; identity opacity; omitted withdrawn release | **Mixed, improved by hedges** |

**Trust-transfer paths observed:**

1. **Lean proof assistant → formal-correctness credibility.** Legitimate for the stated declarations; does not transfer to novelty, significance, or peer review.
2. **GitHub → transparency/reproducibility credibility.** Legitimate for source access; weakened by unsigned commits, one account, and a red badge.
3. **169 named mathematicians → authority by association.** Names are credited to cited works; no endorsement is claimed, but the page is titled “To the mathematicians whose questions inspired this collection.”
4. **“SOTA” + `.org` → status credibility.** Generic acronym; collisions with SOTA2 Research and sota.io.
5. **Privacy modal + audit footnote → integrity signal.** The privacy text is specific and the audit procedure is detailed; both are unverifiable without artifacts.

**Exploitation vectors (defensive mapping):** credential mimicry (generic SOTA name/new .org), authority cascade (names + Lean + GitHub), integrity theater (audit claim without report), parasocial trust (“Continuable Intelligence” AI persona), competence–benevolence split (strong artifacts carrying unverified autonomy claims).

### 5.2 Framing and priming

**Dominant frame:** *autonomous frontier research, verified by Lean.* It foregrounds formal verification and volume, and backgrounds method, ownership, peer review, license, and privacy governance.

| Device | Evidence | Effect | Severity |
|---|---|---|---|
| Frontier/autonomy frame | `index.html:13` “Autonomous mathematical research”; `about.html:35-36` “fully autonomous”, “advance the frontiers” | Activates progress/breakthrough schema before any method is shown | Medium |
| Verification frame | `about.html:56`; `catalogue.js:69-70` “Lean 4.33.1”; Lean tab | Equates formal checking with research quality | Medium |
| Volume frame | `about.html:43-48` 202 results/10 fields; weekly | Implies maturity/quality from count and cadence | Low–medium |
| Authority-by-association | `invitation.html:34`; 169 names | Borrows prestige from named authors | Medium |
| Scarcity/urgency | none observed | — | None |
| Omission frame | no method/team/funding/limitations page; no license/privacy URL | Makes accountability questions less salient | Medium |

**What the frame forecloses:** “unrefereed AI-assisted preprint collection”, “formalization project”, “new group seeking collaborators”, “single-operator project”. Those alternative descriptions are compatible with the evidence and would change how a reader weighs the claims.

### 5.3 Emotional, propaganda, and fallacy analysis

- **Emotional levers:** hope/pride (“advance the frontiers”), curiosity (“Explore a counterexample”), belonging (“the mathematicians whose questions inspired this collection”), reciprocity (“we would love to hear from you”). **No fear, outrage, disgust, urgency, or scarcity.** Severity low; the affect tracks the evidence rather than contradicting it.
- **Propaganda techniques (IPA/extended, low severity):** glittering generalities (“frontiers”, “fully autonomous”), transfer (Lean/GitHub/names), card stacking (volume/verification without limitations), repetition of metrics. **No** name-calling, bandwagon, plain-folks, fear appeal, or explicit false dilemma. This is promotional/advocacy register, not a propaganda campaign.
- **Logical fallacies:** appeal to authority/association (Lean, GitHub, 169 names), hasty generalization (202 formal artifacts → “SOTA”), and card stacking. No formal fallacies. The appeal to Lean is relevant to formal correctness but not to novelty; the fallacy **weakens** the autonomy/SOTA inference rather than making the artifact claims false.

### 5.4 Elicitation, astroturfing, influence operation

- **Elicitation recognition (limited):** the invitation/contact pattern contains flattery/ego appeal (“whose questions inspired this collection”), appeal to shared values (advancing mathematics), quid pro quo (“formalize your own results”), and topic bracketing (“your work”). It asks only for name/email/message and offers collaboration. **No sensitive-information request, no re-probing transcript, no deception evidence.** Risk: low. Defensive advice to a mathematician: verify the operator, avoid sending unpublished sensitive results, use institutional channels.
- **Astroturfing:** **not applicable.** No social campaign, no multi-account cluster, no engagement, no manufactured grassroots signal. The 169 names are credited authors, not participants.
- **Influence-operation mapping:** **not applicable.** No actors/behaviors/content/distribution campaign or amplification infrastructure; single operator. Mapping this as an influence operation would overreach the evidence.

### 5.5 Deception indicators (MOM / POP / MOSES / EVE)

| Component | Assessment | Evidence |
|---|---|---|
| **MOM** — motive, opportunity, means | Motive: establish credibility for a new AI-math project, attract mathematicians/collaborators; opportunity/means: controls site, repo, CI, names, contact | New domain, zero engagement, invitation, “independent audit” claim |
| **POP** — past opposition practices | No prior deception record found; account has a prior Apache-2.0 Lean repo; project is <1 month public | GitHub history; no external reports |
| **MOSES** — manipulability of sources | All substantive channels are operator-controlled: site, repo, CI, PDFs, names index. No independent channel | `results.js` repo/commit; single contributor |
| **EVE** — evaluation of evidence | Internal consistency high for counts/pins/files; contradictions for badge, audit artifacts, autonomy method, and release chronology. No fabricated data found | Sections 3–4 |

**Deception-likelihood: low–moderate for trust-signal inflation; no evidence of fabricated data or coordinated deception.** Proposed mechanism if deception were present: a new project uses real technical artifacts plus unverified assurance claims (badge, audit, autonomy) to borrow credibility faster than peer review would allow. **Alternative:** a nascent, technically serious project with operational CI failures and unpublished internal audit, whose marketing runs ahead of its documentation. The evidence supports the alternative at least as well as the deception hypothesis.

---

## 6. Ethics and harms

### 6.1 Harm register

| Harm | Affected party | Likelihood | Severity | Controls present | Controls missing |
|---|---|---|---|---|---|
| Readers cite results with no published peer-review status as established | Readers, downstream researchers, institutions | Possible | Moderate | Lean declarations; commit-pinned citations; “stated by us” hedges | Peer-review/venue label; per-result verification status |
| Named mathematicians implied to endorse/associate | 169 named individuals and institutions | Possible | Minor–moderate | Credit disclaimer; ambiguity disclaimer; contact form | Explicit “no endorsement”; consent/removal path |
| Contact PII processed without full controller/retention disclosure | Contacting users | Possible | Minor | Modal disclosure; Google Forms; no-referrer | Standalone policy; controller identity; retention |
| Impersonation/phishing using new brand and invitation | Mathematicians, readers | Possible | Moderate | Canonical domain; GitHub linkage | Verified org identity; security.txt; DMARC/email |
| Reuse/legal uncertainty from missing license | Reusers, institutions, authors | Likely | Minor–moderate | None | Code/content/data licenses |
| AI-slop/attention dilution | Research community | Possible | Minor | Lean formalization; explicit hedges | Novelty/peer review; method disclosure |

### 6.2 Two-framework read

- **Consequentialist:** the project produces public formal artifacts and credit to prior authors; the main downside is over-reliance on unverified assurance signals, which is mitigable by labeling and per-result status. No catastrophic or dual-use harm is evident.
- **Deontological/rights:** publishing 169 names without an explicit no-endorsement/removal notice and processing contact PII without a controller identity are respect/transparency deficits, not rights violations on the evidence. Attribution to prior authors is a legitimate scholarly practice.
- **Consent/transparency gap:** privacy notice exists but is not a stable, linkable policy; audit claim has no provenance; autonomy claim has no method. These are the three highest-leverage transparency fixes.

**Recommendation:** **use with conditions, not a go for citation as peer-reviewed research.** Conditions: verify each Lean build/citation; label peer-review status; do not rely on the badge/audit/autonomy claims; do not send sensitive unpublished material through the form without operator verification.

---

## 7. Findings

Severity: critical / high / medium / low / info. Confidence: high / medium / low. Each finding is mirrored in `data/site_entity_evidence.json`.

| ID | Title | Category | Severity | Confidence |
|---|---|---|---|---|
| SE-01 | Lean checked badge is failing; no successful CI run at the published revision | trust_signal_integrity | **High** | High |
| SE-02 | Independent audit claim in 194/202 guides; only 45 carry the detailed SHA-256 + axiom footnote | claim_provenance | **High** | Medium |
| SE-03 | Core “fully autonomous” claim lacks method, model, and oversight disclosure | epistemic_transparency | **High** | Medium |
| SE-04 | Project identity is a renamed individual-style GitHub User account with no legal entity or team disclosure | entity_identity | **Medium** | High |
| SE-05 | Privacy/legal transparency incomplete despite strong consent engineering | privacy | **Medium** | High |
| SE-06 | Security headers and hosting hygiene incomplete | security_posture | **Medium** | High |
| SE-07 | No license or terms for code, papers, or catalogue data | legal_reuse | **Medium** | High |
| SE-08 | Publication chronology predates the public repo and omits a withdrawn release | provenance | **Medium** | Medium |
| SE-09 | 169-author index risks implied endorsement and lacks consent/removal notice | attribution_ethics | **Medium** | Medium |
| SE-10 | Citation and “research paper” signals exceed the underlying peer-review status | citation_quality | **Medium** | Medium |
| SE-11 | Metadata anomalies: fixed PDF timestamps, unsigned commits, no sitemap lastmod | metadata_integrity | **Low** | High |
| SE-12 | Public contact form and new brand create spam/impersonation surface | threat_surface | **Low** | Medium |
| SE-13 | Brand collision with unrelated “SOTA” research/benchmark sites | identity_ambiguity | **Low** | Medium |
| SE-14 | Substantive reproducible artifacts and privacy-positive controls verified | positive_assurance | **Info** | High |
| SE-15 | No independent external corroboration found | corroboration | **Low** | High |
| SE-16 | “Workflow builds every project” overstates changed-only CI | claim_scope | **Low** | High |

### SE-01 — Lean checked badge is failing; no successful CI run at the published revision

**Observed.** The workflow badge SVG title is `Lean checked - failing` (fetched 2026-12-25). The pinned commit `fa9259a1` has run `51438228280` **cancelled** (2026-12-23T21:06:59Z) with the build job skipped. The preceding publication run `00d80073` (`51430986641`) **failed**, with build groups 1, 3, and 5 failing and groups 2 and 4 succeeding. The last successful run is `e18ec6c6` at 2026-12-22T03:34:03Z, when the collection had **184** results; the 18 newest results are not covered by a later green run. Snapshot totals: 5 success, 2 failure, 8 cancelled.

**Inference.** The public “Lean checked” signal does not attest the 202-result catalogue at the published revision. Some newest projects may still have passed inside cancelled/failed runs; this finding does **not** say the proofs are invalid.

**Alternative.** The final runs may have been cancelled manually after partial success; GitHub's badge reflects the latest workflow attempt rather than the last green subset. The failure may be runner/memory infrastructure (commit messages mention 32 GiB swap and repair pushes), not proof failure.

**Evidence.** `README.md:3`; badge URL; `sources/github/workflow_runs.json`; `sources/github/jobs/51430986641.json`; `sources/site/about.html:56`.

**Next check.** Run `workflow_dispatch` with `scope=all` on `fa9259a1` and publish a green run or per-record status; independently build the newest 18 projects (LeanVerification).

### SE-02 — Independent audit claim in 194/202 guides; only 45 carry the detailed SHA-256 + axiom footnote

**Observed.** **194/202** guides contain both “independent audit” and “complete proof checked by the Lean proof assistant”; **45/202** also contain both “SHA-256” and propext/axiom language, i.e. the detailed footnote describing extraction, pinned build, axiom restriction to `propext`, `Classical.choice`, `Quot.sound`, SHA-256 binding, and note comparison. **149/202** mention independent audit without the detailed footnote; **8/202** lack the phrase: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`. No auditor, report, per-file SHA-256 list, or axiom output is published. The repo tree outside `problems/` contains only `.github/workflows/lean.yml`, `.gitignore`, and `README.md`; the workflow has no axiom/hash check.

**Inference.** The 45 detailed claims are unverifiable from public artifacts; the 149 generic mentions are a weaker trust signal; the 8 without the phrase do not carry the claim at all. Either an internal independent audit occurred and its provenance is unpublished, or the claim is unsupported. The detailed procedure makes fabrication less likely than a generic “audited” badge, but does not make it checkable.

**Alternative.** A second-pass human or separate-agent audit was run outside the public repo; hashes/logs were retained privately.

**Evidence.** `problems/affine-recovery-gap/GUIDE.pdf` p.1 footnote; `problems/tetrablock-parrott-four-by-four/GUIDE.pdf` p.1; `problems/chowla-cosine-doubling/GUIDE.pdf` p.1; repo tree; `workflow_file_lean.yml`.

**Next check.** Publish the audit manifest (commit, per-project SHA-256, build log, axiom output, auditor/process) for the 45 detailed guides, or change their wording to “internally checked”; clarify or remove the 149 generic mentions and reconcile the 8 guides without the phrase.

### SE-03 — Core “fully autonomous” claim lacks method, model, and oversight disclosure

**Observed.** `about.html:35` says “Our goal is fully autonomous mathematical research”; `about.html:36` says “We are building Continuable Intelligence to pose its own questions…”; `README.md:16` says “Continuable Intelligence autonomously produces mathematical proofs”; `index.html:13` says “Autonomous mathematical research”. No methodology page, model/provider, prompt/agent architecture, human-review description, autonomy definition, failure rate, or evaluation is published. The repo contains no research harness or method files.

**Inference.** The artifacts demonstrate a curated Lean formalization collection, not autonomous question selection or proof discovery. The core claim is unverified, not disproven.

**Alternative.** A human-directed agentic pipeline produced drafts that humans curated; “autonomous” may mean proof-production/checking rather than end-to-end research.

**Evidence.** `sources/site/about.html:35-36`; `README.md:16`; `sources/site/index.html:13`.

**Next check.** Publish a methodology page with system/model, human-review steps, selection criteria, failure/withdrawal log, and a dated sample run.

### SE-04 — Project identity is a renamed individual-style GitHub User account with no legal entity or team disclosure

**Observed.** GitHub API: login `continuable-intelligence`, **type User**, id 741586, created 2011-04-20, display name “Artist 0.4”, 3 followers, 2 public repos, hireable. Org endpoint 404. The account was renamed: the initial project commit uses `741586+alvovich@users.noreply.github.com`, and the `RNT-LIGHT` README still links `github.com/alvovich/RNT-LIGHT`. The project repo was created 2026-12-02, has one contributor, 15 commits, 0 stars/forks/watchers, no license. Contact is a Google Form; MX is empty; no legal entity, team, owner, funding, or address is disclosed.

**Inference.** The project uses a long-standing personal account as its institutional anchor, which weakens accountability and continuity claims. This is not evidence of misconduct; pseudonymity can be legitimate.

**Alternative.** A deliberate pseudonymous collective using a maintainer's old account; the prior `RNT-LIGHT` repo (Apache-2.0, public project attribution) shows genuine technical continuity.

**Evidence.** `https://api.github.com/users/continuable-intelligence`; `sources/github/repo.json`; `sources/github/commits.json`; `https://github.com/continuable-intelligence/RNT-LIGHT`; `sources/site/contact.html:36`; `sources/site/network.txt:19-21`.

**Note.** This audit does not reproduce the personal name/email visible in the account's prior repo.

**Next check.** Publish an ownership/affiliation/funding statement; use a GitHub Organization or list maintainers; add an identity/contact page.

### SE-05 — Privacy/legal transparency incomplete despite strong consent engineering

**Observed.** The only privacy notice is a JS modal (`visits.js:98-114`); there is no privacy/terms link in any HTML nav/footer, `/privacy.html` and `/terms.html` are 404, and there is no controller identity, jurisdiction, legal basis, contact-retention statement, or terms. Contact name/email/message go to Google Forms (`contact.html:36-45`). The invitation lists 169 real names (`invitation.html:44-50`) without a specific notice or removal path beyond the general form.

**Inference.** Material transparency gaps exist if EU/UK visitors or named individuals are in scope. The modal is specific and reachable, which is better than many small sites.

**Alternative.** A small project relying on legitimate-interest disclosure; Google Forms/GA provide their own terms; a full policy may be planned.

**Evidence.** `sources/site/assets/visits.js:98-114`; live 404s; HTML grep; `sources/site/invitation.html:44-50`.

**Next check.** Publish `/privacy` and `/terms` with controller, purposes, retention, rights, subprocessors; footer links; name-index no-endorsement/removal notice.

### SE-06 — Security headers and hosting hygiene incomplete

**Observed.** No `Content-Security-Policy`, `X-Frame-Options`, `Permissions-Policy`, COOP, or CORP. HSTS is `max-age=31556926` without `includeSubDomains`/`preload` on the apex. `/.well-known/security.txt` is 404. `sotaresearch-org.web.app/catalogue.html` serves the same catalogue with no canonical link. Static hosting and escaped generated templates reduce exploitability; no XSS sink was found.

**Inference.** The contact page is a PII surface without defense-in-depth if first-party JS is compromised. The duplicate Firebase origin is a low-severity crawler/brand issue.

**Alternative.** Firebase-managed controls and the absence of auth/session/cookies before consent make the current risk low; a CSP may be intentionally omitted to avoid breaking the consent-gated Google tag.

**Evidence.** `MANIFEST.json files[0].headers`; live `curl -sSI` 2026-12-25; `sources/site/hosting.web.app/catalogue.html`; `visits.js:60-64`.

**Next check.** Add CSP (`script-src 'self'` plus `googletagmanager.com` after consent), `frame-ancestors`, `Permissions-Policy`, `security.txt`; canonicalize/redirect web.app; consider HSTS `includeSubDomains`.

### SE-07 — No license or terms for code, papers, or catalogue data

**Observed.** `repo.json license:null`; no `LICENSE` file; no site terms or copyright statement. The prior `RNT-LIGHT` repo is Apache-2.0. The 202 papers/guides, 4,232 Lean files, and catalogue data have no explicit reuse terms, even though `robots.txt` opts out of AI training.

**Inference.** Reuse, redistribution, and training rights are unclear; the omission looks like an oversight rather than policy, especially given the prior Apache-2.0 practice.

**Alternative.** Default copyright/all-rights-reserved may be intended; a license may be forthcoming; Lean/Mathlib dependencies carry their own licenses (not audited here).

**Evidence.** `sources/github/repo.json`; repo tree; site footers; `RNT-LIGHT` API license.

**Next check.** Add code license (Apache-2.0/MIT) and content/data license (CC BY 4.0); state AI-training position.

### SE-08 — Publication chronology predates the public repo and omits a withdrawn release

**Observed.** The site logs releases on 27 Nov, 4 Dec, 11 Dec, and 23 Dec (`about.html:43-46`). The public repo was created **2026-12-02T22:11:43Z**; the domain **2026-12-23T18:46:42Z**. No public artifact exists for 27 Nov or 4 Dec. Commit `e18ec6c6` says “Withdraw the publication of 21 December 2026: 13 results, 184 in the collection”; the site log omits the 21 Dec release entirely.

**Inference.** The release chronology is self-asserted and incomplete; the current 202 = 184 + 18, with a withdrawn 13-result release visible only in git history.

**Alternative.** The project was developed privately before the public repo; the dates are internal publication dates; the withdrawal was a documented quality correction visible in git.

**Evidence.** `about.html:43-46`; `repo.json created_at`; `commits.json`; `network.txt:88`.

**Next check.** Publish release tags/archives or an errata page explaining the withdrawal; label dates as internal or use public commit dates.

### SE-09 — 169-author index risks implied endorsement and lacks consent/removal notice

**Observed.** 169 real mathematicians are listed as “whose questions inspired this collection” (`invitation.html:34`), with 368 record links and 169/169 evidence URLs. Sample checks match arXiv author lists. The page disclaims ambiguous initials/surnames (`invitation.html:49`) but has no “no endorsement implied” statement, public consent/notification record, or specific removal process.

**Inference.** The framing can transfer authority from named authors to the project and creates a reputational/consent risk, even though the names are public authors of cited works and no private data is published.

**Alternative.** Standard scholarly credit; the invitation is a correction/contact mechanism; no misattribution was found in samples.

**Evidence.** `invitation.html:34-50`; `results.js:1435`; `papers.js evidence`; arXiv sample URLs.

**Next check.** Add no-endorsement statement and removal request path; audit all 169 mappings; notify living authors if outreach is intended.

### SE-10 — Citation and “research paper” signals exceed the underlying peer-review status

**Observed.** The site calls each PDF a research paper (`about.html:37`) and provides citation/BibTeX and ScholarlyArticle metadata. The BibTeX is `@misc` with `author = {{SOTA PROJECT}}`, title, year/date, Git revision note, and URL (`publication.js:66-86`); there is no venue, DOI, peer-review status, or individual author. Research pages emit `citation_*` meta and JSON-LD `ScholarlyArticle` (live check).

**Inference.** Readers may over-cite the notes as peer-reviewed research. Lean verification supports formal correctness of the stated declarations, not novelty/significance/peer review.

**Alternative.** “Paper” is used for a research note/preprint; commit-pinned citations are more reproducible than many preprints; Lean checking is a meaningful quality control.

**Evidence.** `about.html:37,69`; `publication.js:66-86`; live research page metadata; `citation.bib`.

**Next check.** Label “no peer-review status reported”; add venue/peer-review status; add a citation disclaimer; consider arXiv/Zenodo DOI.

### SE-11 — Metadata anomalies: fixed PDF timestamps, unsigned commits, no sitemap lastmod

**Observed.** 139/202 paper PDFs have `CreationDate=ModDate` exactly `Mon Nov 24 08:00:00 2025 PST`; 45 have `Thu Nov 26 16:xx 2025`; 18 have Dec 22–23 2026. No SHA-256 digest appears in any guide. All commits have `verification.verified=false`. `sitemap.xml` has no `lastmod`.

**Inference.** PDF metadata cannot establish creation date; most timestamps are a deterministic build epoch (likely `SOURCE_DATE_EPOCH`), not evidence of falsification. Unsigned commits do not cryptographically bind authorship.

**Alternative.** Reproducible-build fixed timestamps; unsigned commits normal for a small project; sitemap freshness optional.

**Evidence.** `pdfinfo` scan 2026-12-25; `papers.js`; `commits.json`; `sitemap.xml`; HTTP `Last-Modified 2026-12-25T01:01:48Z`.

**Next check.** Publish build provenance/`SOURCE_DATE_EPOCH`; sign release tags/commits; add sitemap `lastmod`.

### SE-12 — Public contact form and new brand create spam/impersonation surface

**Observed.** A public, unauthenticated Google Form accepts name/email/6000-char message with no visible CAPTCHA/honeypot (`contact.html:36-45`); `contact.js` posts directly to the form endpoint (`contact.js:35-38`); the invitation asks mathematicians to write (`invitation.html:35-39`); the domain is new and the legal identity undisclosed.

**Inference.** A credible pretext for impersonation/phishing and a spam surface exists. No abuse was observed.

**Alternative.** Google Forms may apply abuse detection; the project is low-traffic; a public contact form is normal.

**Evidence.** `contact.html:36-45`; `contact.js:35-38`; `invitation.html:35-39`; `network.txt:88`.

**Next check.** Add CAPTCHA/rate limiting or a dedicated email with DMARC; publish a verification page; monitor form abuse.

### SE-13 — Brand collision with unrelated “SOTA” research/benchmark sites

**Observed.** “SOTA RESEARCH” collides with unrelated SOTA2 Research benchmark pages (`sota2.com/research/sota`) and `sota.io`; the site does not disambiguate. This is a generic acronym, not a unique mark.

**Inference.** Search/name confusion risk, not evidence of deception.

**Alternative.** The domain `sotaresearch.org` is distinctive; current visibility is low.

**Evidence.** Web search 2026-12-25; `about.html` (no disambiguation).

**Next check.** Add About disambiguation and distinctive branding; run a trademark search if commercial use is intended.

### SE-14 — Substantive reproducible artifacts and privacy-positive controls verified

**Observed.** 202 unique records/10 fields/4 releases; 202 guides; 202 paper PDFs; 202/202 lean dirs; 210 roots; 4,232 `.lean`; 1,267 declarations; every record has at least one declaration; 210/210 Lean pins and 210/210 Mathlib rev; 169/169 names have evidence URLs; 368 links. Analytics is opt-in, GPC/DNT honored, ad features off, page identity fixed, cookies deleted on decline; contact posts with no-referrer/credentials omit; generated text is escaped; KaTeX `trust:false`.

**Inference.** The technical counts and pins are supported, and the privacy engineering is above the norm for a small static site. These are positive controls, not a judgment of mathematical quality.

**Alternative.** None material; counts are structural.

**Evidence.** `results.js:2-19`; `problems/*`; `visits.js`; `publication.js:1-12,112-126`.

**Next check.** Keep; add per-record build status and publish the audit manifest to convert these controls into independently checkable claims.

### SE-15 — No independent external corroboration found

**Observed.** 0 stars/forks/watchers, 0 issues, 0 PRs, 0 releases, 0 tags. Wayback CDX has no captures for either host. Web search returns only the repo and unrelated SOTA name collisions. No press, institutional, or independent review.

**Inference.** All substantive provenance is self-referential. This is expected for a two-day-old project and is not evidence of misconduct.

**Alternative.** The project is new/not indexed; private circulation or forthcoming coverage may exist outside the searched sources.

**Evidence.** `repo.json`; Wayback CDX 2026-12-25; web search.

**Next check.** Seek independent review/coverage; capture in a public archive; monitor external citations.

### SE-16 — “Workflow builds every project” overstates changed-only CI

**Observed.** `about.html:56` says the workflow “builds every project”. The Lean tab says “The workflow builds new or changed Lean projects. Identical projects retain their previous verification.” (`publication.js:123`). The workflow defaults to `scope=changed` and reuses prior successful groups.

**Inference.** The stronger wording overstates a qualified process, although every project may have been built at least once over time.

**Alternative.** “Every project” means coverage across runs, not each run; the Lean tab already qualifies the claim.

**Evidence.** `about.html:56`; `publication.js:123`; `workflow_file_lean.yml`.

**Next check.** Reword to “builds new or changed projects and retains prior verification”; publish coverage.

---

## 8. Method application log

All 20 assigned methods were read (`SKILL.md` + `workflow.md`) and applied within the defensive boundary. “Applied-limited” means the method was used but its evidence requirements could not be fully met from public sources; “N/A” means the method’s phenomenon is absent from the supplied evidence.

| # | Method | Status | Application and result | Limitation / rationale |
|---|---|---|---|---|
| 1 | `osint_integrity.source_vetting` | Applied | Four axes: identity partial (domain/repo/account linkage; no legal entity); access high for own artifacts; motive reputational/recruitment, funding undisclosed; track record <1 month public plus prior RNT-LIGHT. Rated **C provisional**. | No registrant, funding, or internal records; prior repo only partial track record. |
| 2 | `osint_integrity.claim_provenance_verification` | Applied | Traced 15 claims to site HTML, README, generated JS, repo files, and workflow runs. Flagged circular reporting: site and repo share one operator. Verdicts: verified (counts/pins/artifacts), partially supported (weekly/new), unverified (autonomy/audit), contradicted (badge). | No independent second origin exists; some claims only operator-asserted. |
| 3 | `osint_integrity.metadata_integrity_check` | Applied | WHOIS/DNS/TLS/HTTP headers, GitHub timestamps, PDF metadata, commit verification, sitemap. HTTP/GitHub chronology coherent; PDF timestamps fixed/unreliable; commits unsigned. Verdict: **mixed / insufficient for chronology from PDF metadata**. | PDF dates deterministic; no PKI signatures; WHOIS redacted. |
| 4 | `osint_integrity.sock_puppet_detection` | Applied-limited | Account baseline: one GitHub User, 2011, renamed, two repos, one contributor; no persona cluster, no multi-account amplification. Rename is an identity-transparency signal, not a sock-puppet indicator. | Cannot assess operator authenticity/intent from a single public account. |
| 5 | `osint_integrity.chain_of_custody_documentation` | Applied | MANIFEST records 30 artifacts with SHA-256 and timestamps. Gaps: 5 referenced assets absent (`pages.js`, `contact.js`, `contact.css`, KaTeX JS/CSS), 0 research pages captured, web.app duplicate `FileExistsError`. | No WARC; no hashes for PDFs/GitHub snapshot; live re-fetches outside manifest. |
| 6 | `osint_integrity.dataset_provenance_audit` | Applied | Catalogue dataset: 202 unique records, 10 fields, 4 releases, 169 authors, 368 links, generated from pinned Git snapshot; schema coverage and counts checked. **Fit with limitations**: usable as project index, not a representative math-research sample; no license. | No license; curated not representative; no sampling frame; math quality outside scope. |
| 7 | `cognitive_security.source_credibility_evaluation` | Applied | Source **C provisional**; claim-specific credibility 1 (pins/counts), 2 (structural artifacts), 4 (badge), 6 (autonomy/audit); combined **C3**. Usage bound: verify per result; do not treat as peer-reviewed. | Two-axis grade cannot replace missing independent review. |
| 8 | `cognitive_security.trust_and_credibility_modeling` | Applied | Competence strong/assurance weak; benevolence mixed; integrity mixed but improved by hedges. Trust-transfer paths: Lean, GitHub, 169 names, SOTA brand, privacy/audit theater. Exploitation vectors and hardening mapped. | Audience behavior not measured; no analytics/engagement data. |
| 9 | `cognitive_security.epistemic_security_posture_review` | Applied-limited | Public-evidence scorecard: source diversity 1/5; analytic challenge 1/5; feedback integrity 2/5; adversarial awareness 1/5; training/method disclosure 1/5; boundary management 2/5. Attack surfaces: self-verification, badge, audit, single account, contact PII, name attribution. | No internal documents, interviews, incidents, governance; scores provisional. |
| 10 | `cognitive_security.framing_and_priming_analysis` | Applied | Dominant frame: autonomous frontier research verified by Lean. Devices: frontier/autonomy, verification, volume, authority-by-association, omission. Severity medium. Alternative frames named. | No A/B versions or audience testing; frame effects inferred from text/genre. |
| 11 | `cognitive_security.emotional_manipulation_analysis` | Applied-limited | Affect inventory: hope/pride, curiosity, belonging, reciprocity. No fear, outrage, disgust, urgency, scarcity. Severity low; target audience mathematicians. | No audience measurement; legitimate pathos distinguished from manipulation. |
| 12 | `cognitive_security.astroturfing_detection` | **N/A** | No social campaign, multi-account cluster, engagement, or manufactured grassroots signal. 169 names are credited authors, not participants. | A static site with zero engagement cannot exhibit astroturfing in supplied evidence. |
| 13 | `cognitive_security.influence_operation_mapping` | **N/A** | No coordinated inauthentic behavior, ABCD campaign, or amplification infrastructure; single operator. | Mapping a one-operator publication as an influence operation would overreach. |
| 14 | `cognitive_security.logical_fallacy_detection` | Applied | Appeal to authority/association (Lean, GitHub, names); hasty generalization (202 artifacts → SOTA); card stacking (volume/verification without limitations). No formal fallacies. Severity **weakens**, not fatal. | Marketing language is not a formal argument; labels interpretive. |
| 15 | `cognitive_security.propaganda_technique_classification` | Applied-limited | Glittering generalities (“frontiers”, “fully autonomous”), transfer (Lean/GitHub/names), card stacking, repetition. No fear, bandwagon, name-calling, plain-folks. Low severity. | Advocacy/marketing register; intent attribution unsupported. |
| 16 | `critical_review.ethics_and_harms_review` | Applied | Harm register with affected parties, likelihood/severity, controls; consequentialist + deontological passes. Harms: reliance, attribution/consent, privacy, license, impersonation, AI-slop. Recommendation: use with conditions. | No operator intent/funding/user data; harms prospective. |
| 17 | `critical_review.threat_model_review` | Applied | Assets, actors, surfaces, trust boundaries, assumptions, mitigations. Gaps: CSP, security.txt, license, audit artifacts, identity, duplicate host. | No internal threat model to compare; derived expected model from public description. |
| 18 | `information_environment.platform_affordance_risk_assessment` | Applied-limited | Firebase static hosting, GitHub repo/CI, Google Forms, GA4. Low manipulation surface; impersonation/spam affordances; mitigations mapped. | No site-specific incident precedent; severity grounded in generic affordances. |
| 19 | `counterintelligence.elicitation_attempt_recognition` | Applied-limited | Invitation/contact pattern: flattery/ego appeal, shared mathematical values, quid pro quo (“formalize your results”), topic bracketing. No sensitive ask, no re-probing transcript. Risk low; defensive advice given. | No interaction transcript or target report; cannot assess a live conversation. |
| 20 | `counterintelligence.indicators_of_deception_analysis` | Applied | MOM: motive/opportunity/means present; POP: no prior deception found; MOSES: all channels operator-controlled; EVE: internal consistency high, assurance claims contradict badge/audit. Deception likelihood **low–moderate for trust inflation**; no fabricated data. | No insider access or independent channel; absence of indicators is not proof of accuracy. |

---

## 9. Limitations and unknowns

1. **Snapshot is not a full crawl.** Five apex HTML pages and 20 assets are saved, plus a `web.app` duplicate; `pages.js`, `contact.js`, `contact.css`, KaTeX JS/CSS and all 202 research pages are absent from `MANIFEST`; the `web.app` duplicate hit a `FileExistsError`. One research page was fetched live. Counts from `results.js`/`papers.js` compensate for the missing pages but not for a full server-side render.
2. **No server-side access.** Hosting logs, Google Form responses, analytics, and internal CI logs are unavailable; the 30-day retention and audit process cannot be verified.
3. **WHOIS registrant is redacted.** No corporate registry, trademark, DNS history, or certificate-transparency history was retrieved (`crt.sh` unavailable). The domain-to-GitHub link rests on site content, not registry data.
4. **Lean proof validity, mathematical correctness, and citation accuracy are outside this audit.** Only counts, pins, declarations, and sampled author mappings were checked. LeanVerification and CitationProvenance cover those surfaces separately.
5. **Search coverage is incomplete.** DuckDuckGo HTML returned no results; `web_search` may miss private/social mentions; Wayback has no captures.
6. **Personal identifiers are minimized.** The audit does not reproduce the personal name/email visible in the account's prior repo. No protected traits or private identity are inferred.
7. **No intent attribution.** The findings describe public artifacts and trust-signal gaps, not malice. The “deception” analysis is a checklist result, not an accusation.
8. **The independent audit may exist privately.** The finding is “unverifiable”, not “false”.

---

## 10. Next checks

1. **Reproduce builds** at `fa9259a1` for the newest 18 projects; publish per-project status; compare with LeanVerification.
2. **Obtain the audit manifest** (per-file SHA-256, build logs, axiom output, auditor/process) or retract the “independent audit” claim.
3. **Re-run GitHub Actions `scope=all`** on the pinned commit; publish a green badge or per-record status.
4. **Publish methodology**: system/model, human oversight, autonomy definition, selection criteria, failure/withdrawal log.
5. **Publish ownership/affiliation/funding** and a named maintainer or organization account.
6. **Publish `/privacy` and `/terms`** with controller, purposes, retention, rights, subprocessors; footer links; name-index no-endorsement/removal notice.
7. **Add licenses** (code/content/data), `security.txt`, CSP/frame-ancestors/Permissions-Policy; canonicalize or redirect the Firebase default domain.
8. **Publish release tags/archives/errata** for 27 Nov, 4 Dec, and the withdrawn 21 Dec release.
9. **Seek independent review/coverage** and a public archive capture.
10. **Audit all 169 name-to-source mappings**, not only the three sampled here.

---

## Annex A — Evidence quick index

| Fact | Evidence |
|---|---|
| Domain created 2026-12-23 | `sources/site/network.txt:88` |
| Firebase TXT/A record | `sources/site/network.txt:8,23` |
| TLS issuer/validity | live `openssl s_client`, 2026-12-25 |
| Repo created 2026-12-02 | `sources/github/repo.json` |
| Account type User, 2011 | `https://api.github.com/users/continuable-intelligence` |
| Account rename | `commits.json` initial `alvovich`; `RNT-LIGHT` README line 3 |
| No license | `repo.json license:null`; no `LICENSE` |
| 202 records/10 fields | `sources/site/assets/results.js:2-19,2143` |
| 169 names/368 links | `sources/site/invitation.html:44-50`; `results.js:1435` |
| 202 guides/papers, 210 roots | local clone scans 2026-12-25 |
| 210/210 Lean pin | `problems/*/lean/lean-toolchain` |
| 210/210 Mathlib rev | `problems/*/lean/lake-manifest.json` |
| Badge failing | badge URL, 2026-12-25 |
| Pinned run cancelled | `workflow_runs.json` `fa9259a1` |
| Last success 184 results | `workflow_runs.json` `e18ec6c6` |
| 194/202 audit mention; 45 detailed; 8 absent | normalized-whitespace `pdftotext` scan 2026-12-25 |
| No audit artifacts | repo tree outside `problems/` |
| Consent-gated GA | `visits.js:1,18-19,49-58,67-79` |
| Privacy modal text | `visits.js:98-114` |
| Contact to Google Forms | `contact.html:36-45`; `contact.js:35-38` |
| Missing security.txt/privacy/terms | live 404s, 2026-12-25 |
| No CSP/XFO/Permissions-Policy | `MANIFEST.json` headers; live `curl -I` |
| Robots AI policy | `robots.txt:1-23` |
| No external corroboration | 0 stars/forks; Wayback CDX empty; web search |
