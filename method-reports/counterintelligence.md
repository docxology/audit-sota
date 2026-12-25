# Counterintelligence Audit — SOTA RESEARCH (sotaresearch.org / continuable-intelligence)

**Audit:** counterintelligence lane, defensive posture.
**Target:** `https://sotaresearch.org` (snapshot 2026-12-25T01:33Z) and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`.
**Methods applied (8):** denial & deception detection; indicators of deception (MOM/POP/MOSES/EVE); adversary tradecraft profiling; honeypot & canary design; analytic process hardening; insider threat indicator review; elicitation attempt recognition; disinformation attribution.
**Outputs:** this file and `method-reports/counterintelligence.json`.

---

## 1. BLUF

The target presents a **four-release, 202-result mathematical catalogue with Lean-checked proofs**. I tested five pre-supplied anomalies as deception hypotheses and one additional one I found (domain age). **The result is a coherent picture of ordinary engineering plus marketing overstatement — not of deception.**

The decisive discriminator is not that the anomalies have benign explanations, but that **the target publishes the evidence that contradicts its own promotional claim**. The website says the workflow "builds every project" (`about.html:56`); the repository README, one click away, says accurately that it "builds new and changed Lean projects" and "reuses a successful check" (`README.md:460`); and the CI plan step prints, in the public log, `Building 13 of 210 Lake projects; reusing 197 verified projects` (`run-51438228280.log`). A deceiver staging a verification story does not publish the mechanism that falsifies it, in the same product, in a public log.

Four findings survive as real, reportable integrity issues independent of intent:

| | Issue | Severity |
|---|---|---|
| **CT-01** | "Builds every project" is false at the pinned revision (13/210 built; the rest reused; one group timed out) | medium |
| **CT-02** | A newly published 23 Dec result (`exact-query-all-gaps`) has **no completed CI build** at the advertised commit, across three attempts | medium |
| **CT-05** | A priority claim was **retracted in place** — "We settle the case of degree four of Borcea's variance conjecture for every p≥1" became "an independent Lean proof", with prior stronger work now cited — and no erratum records the change | medium |
| **CT-08** | The catalogue generator (`build-catalogue.cjs`) is **not published**; the site is not reproducible from the repo, although the Lean side is | low-medium |

Explicitly **not established:** any intent to deceive, any fabricated proof, any false attribution to a named mathematician, any coordinated inauthentic behaviour, any adversarial actor. Attribution is refused (method 8) for want of diagnostic evidence.

The single most diagnostic datum in the whole evidence set is registry-attested, not target-controlled: **`sotaresearch.org` was created 2026-12-23T18:46:42Z** (`sources/site/network.txt`). The site is ~2 days old at snapshot and postdates three of the four releases it reports. The "four-week publication programme" is a **retroactively rendered narrative**, not an observable publication history. That is a presentation issue of high confidence and low severity — not deception.

---

## 2. Scope, evidence base, limits

### 2.1 Evidence used (all local, read-only)

| Ref | Artifact | Note |
|---|---|---|
| `site/about.html` | About page: publication log, verification claim, citation guidance | self-published channel |
| `site/catalogue.html`, `site/assets/results.js` | Catalogue data: 202 records, 10 fields, 4 releases, 169 authors, `commit: fa9259a…` | generated file, self-published |
| `site/invitation.html`, `site/contact.html` | Outreach and contact channel | self-published |
| `site/network.txt` | DNS + WHOIS | **registry-attested** |
| `site/MANIFEST.json` | 30 fetch records with sha256 | snapshot provenance |
| `site/robots.txt`, `site/assets/visits.js` | Crawler policy, analytics consent | self-published |
| `github/repo.json`, `contributors.json`, `pinned_commit.json`, `branches.json` | Repo governance metadata | platform-attested |
| `github/workflow_runs.json`, `jobs/*.json`, `logs/*.log` | 15 runs, job outcomes, build logs | **platform-attested** |
| `github/workflow_file_lean.yml` | Workflow definition | source |
| clone `/Volumes/GitVault/Local/tmp/sota-source` | `git log`, `git diff b520eda..fa9259a`, `git tag`, `git ls-files` | source of record |

### 2.2 Evidence limits (material to every confidence rating below)

1. **Single snapshot.** One site fetch (2026-12-25T01:33Z) and one GitHub snapshot (01:34Z). I cannot observe what the site displayed between 21 Dec 21:56 and 22 Dec 03:32, so I **cannot confirm or refute** that a 197-result state was ever publicly visible. This is the largest single gap in the report.
2. **No deployment history.** The site is Firebase-hosted (`network.txt` TXT `hosting-site=sotaresearch-org`); Firebase release history is not public. Site-side change history is therefore unavailable; only the repo side is auditable.
3. **Target-controlled sources dominate.** Site pages, README, results.js and PDFs are all authored by the subject. Only WHOIS and GitHub Actions metadata are externally attested. MOSES (method 2) turns on exactly this asymmetry.
4. **Contact form behaviour unobserved.** `contact.html` references `assets/contact.js` and `assets/contact.css`, neither of which the crawler captured (`MANIFEST.json`). The form's client-side handling is therefore unknown; only the `action` URL and three `entry.*` field IDs are observable.
5. **Proof correctness is out of scope.** Whether the Lean proofs are true is the LeanVerification lane. I report only *build/verification process* facts.
6. **No platform/network data.** No account-network, no cross-platform presence, no server logs. Method 8 is therefore structurally unable to reach an attribution.

### 2.3 Evidence integrity (hardening control H-1, executed)

`MANIFEST.json` declares 30 fetches. I recomputed SHA-256 for every saved artifact: **27/27 saved files match their declared hash, 0 mismatches**; the 3 non-matching entries are the two 404s (`favicon.ico`, `/.well-known/security.txt`) and one save-path error (`hosting.web.app`, `FileExistsError`), none of which produced a saved artifact.

Hash pins for the artifacts this report leans on:

```
48ffb5ef…3ad56  site/about.html
3dbcec98…eb884  site/contact.html
e8354c66…89f17  site/invitation.html
25476249…fdd3932 site/assets/results.js
8429e1a0…1344f4 github/workflow_file_lean.yml
a2bd0114…758ba7 github/workflow_runs.json
926ac92f…fabff9 github/logs/run-51438228280.log
c5b6cd51…645c29 github/pinned_commit.json
```

---

## 3. Method coverage log

| # | Method | Applicability | Confidence | One-line outcome |
|---|---|---|---|---|
| 1 | `counterintelligence.denial_and_deception_detection` | **Applied** | medium-high | 4 scenarios constructed; all rated LOW as deception; one (verification overstatement) rated MEDIUM as *misleading presentation* |
| 2 | `counterintelligence.indicators_of_deception_analysis` | **Applied** | medium | MOM/POP/MOSES/EVE each documented; EVE = Low deception likelihood |
| 3 | `counterintelligence.adversary_tradecraft_profiling` | **Limited** — no adversary exists | low | Refused as actor profiling; converted to a 7-row **failure-mode** profile |
| 4 | `counterintelligence.honeypot_and_canary_design` | **Limited** — N/A for target | n/a | Not applicable to a third-party public site; adapted to 3 defensive canaries for *this audit* |
| 5 | `counterintelligence.analytic_process_hardening` | **Applied** to this audit | medium-high | 6-node vulnerability map; 8 pre-registered checks, 8 executed; 4 residual risks named |
| 6 | `counterintelligence.insider_threat_indicator_review` | **Limited** — no insider programme, no evidence | low | Baseline rating; no indicators; 6 controls listed |
| 7 | `counterintelligence.elicitation_attempt_recognition` | **Applied** (limited) | medium | 4 taxonomy hits in outreach text; **low** outward risk; the real risk is inbound, to respondents |
| 8 | `counterintelligence.disinformation_attribution` | **Not applicable** | n/a | No campaign artifacts, no candidate actors beyond the publisher; attribution refused with stated evidentiary standard |

---

## 4. Method 1 — Denial & Deception Detection

**Applicability:** applied. The evidence body is a complete, self-consistent, *convenient* picture (202 results, four releases, "proofs you can check") delivered through channels the subject fully controls. That is exactly the condition the method is for.

### 4.1 Evidence body and beneficiary

| Item | Source channel | Control | Arrival |
|---|---|---|---|
| Publication log (4 dates, +45/+50/+89/+18 = 202) | `about.html:41-48`, `README.md:9-14` | total | 25 Dec snapshot |
| Verification claim "builds every project" | `about.html:56` | total | 25 Dec |
| Withdrawal of 21 Dec release | `e18ec6c` commit title; run 11 title | total (but public) | 22 Dec 03:32 |
| Corrections to 5 republished results | `git diff b520eda..fa9259a` | total (but public) | 23 Dec 21:05 |
| Build outcomes | `workflow_runs.json`, `jobs/`, `logs/` | **platform** | 23–24 Dec |
| Domain creation 2026-12-23T18:46:42Z | WHOIS in `network.txt` | **registry** | 25 Dec |

Beneficiary of the current picture: the publisher, whose product claim ("fully autonomous mathematical research", `about.html`) is supported by a large, clean, verified-looking catalogue. That is a motive for **promotion**, which is not the same as a motive for deception. No monetisation, no token, no fundraising ask, no gated content, and analytics is opt-in consent-mode (`assets/visits.js`) — so the usual deception payoffs (fraud, data capture, audience monetisation) are absent from the observable surface.

### 4.2 Deception scenarios and their observable signatures

**D-1 "Launch theatre" — back-date a programme onto a 2-day-old site.**
Required to conceal: that the site and its log were created after the fact. Required to stage: a plausible four-release history, a consistent 202 total.
*Feasible?* Trivially — static HTML plus a generated JSON.
*Observable difference if real:* the site's registration and hosting history would predate the earliest release; an archive.org capture or third-party citation would exist for 27 Nov.
*Status:* **observed** — WHOIS creation 2026-12-23T18:46:42Z postdates the 27 Nov / 4 Dec / 11 Dec entries and even the repo creation (2026-12-02T22:11:43Z). No independent citation of any release was found in the snapshot.
*Plausibility as deception:* **LOW.** The site's own `sitemap.xml` and `results.js` pin the current commit and date every record; the log is transparently a *current-state* view. Back-dating a log is a normal act when a project builds its web presence late. Cost/benefit for a deceiver is poor: the git history immediately reveals the true timeline, and the repo was public from 2 Dec.

**D-2 "Verification laundering" — let unbuilt proofs inherit a green badge.**
Required to conceal: that 197 of 210 Lake projects were not built at HEAD and that one build group never finished.
*Observable difference if real:* the log would be silent about reuse; the badge would be presented as per-project assurance; the unbuilt project would not be identifiable.
*Status:* **partially observed** — the reuse is disclosed in the log (`Building 13 of 210 …; reusing 197 verified projects`) and in `README.md:460`, but the *site* claim "builds every project" is inconsistent with both. Group 1 (`exact-query-all-gaps/lean/ExactGapFamilyTwo`) was cancelled at exactly the 350-minute job limit in run 15, and again at 350 minutes in run 14.
*Plausibility as deception:* **LOW.** A deceiver would not print the reuse count. *Plausibility as overstatement:* **HIGH** (see CT-01/CT-02).

**D-3 "Silent correction" — withdraw an overclaim and republish without an erratum.**
Required to conceal: that an earlier public statement was wrong or overstated.
*Observable difference if real:* the republished text would differ from the withdrawn text in the *claim*, not merely the layout; and the difference would be visible only in git.
*Status:* **observed, and it cuts both ways.** Five same-named results were re-published with rewritten top-level READMEs. The clearest case, `borcea-one-variance-degree-four`:
- `b520eda` (21 Dec): "**We settle the case of degree four of Borcea's variance conjecture for every $p\ge1$**".
- `fa9259a` (23 Dec): "We give an **independent Lean proof** for every complex quartic… [Schubr, Theorem 1.3] **proves a stronger quartic bound**… The accompanying proof is independent of those developments."

So a priority claim was narrowed, *and the narrowing is truthful and cites the stronger prior work* (`zenodo.org/records/25109672`, plus Sendov/Shen/Yuan and Li). That is the signature of a correction, not of concealment. What is absent is any erratum, changelog entry, or withdrawal notice on the site or in the README table — the only record is a commit title (`e18ec6c`) and a CI run title (run 11).
*Plausibility as deception:* **LOW-MEDIUM.** The content moved toward accuracy, which is the opposite of a deception objective; but the *process* leaves a reader unable to distinguish consolidation from correction without reading git (CT-03/CT-04/CT-05).

**D-4 "Priority capture via invitation" — harvest unpublished work.**
Required to stage: an attractive, low-friction private channel aimed at exactly the 169 named authors.
*Status:* the channel exists (`invitation.html:35-39`, Google Form at `contact.html:36`). Treated in method 7.
*Plausibility as deception:* **LOW** — a public alternative channel is offered on the same page ("Discuss publicly on GitHub ↗", `invitation.html:39`), and no conversation, follow-up, or re-probing exists to analyse.

### 4.3 D&D verdict and caveat

Every scenario requires the subject to control only channels it already owns, so capability and opportunity are **HIGH** across the board. The discriminator is **motive plus self-contradiction**: the target publishes, in public and at its own initiative, the accurate mechanism description, the reuse counts, the withdrawal commit, the failing lint errors, and citations to stronger competing work. Those are all *costly* disclosures for a deceiver and *free* ones for an honest-but-promotional publisher.

**Caveat carried forward:** the "not deception" verdict is *not* a verdict of accuracy. Per the method's own discipline, absence of deception indicators is only evidence that I looked. Three things could overturn it, and they are the next checks in §11.

---

## 5. Method 2 — Indicators of Deception Analysis (MOM / POP / MOSES / EVE)

Applied in sequence, before synthesis, per the method.

### 5.1 MOM — Motive, Opportunity, Means

| Element | Assessment | Evidence |
|---|---|---|
| **Motive** | Promotion: **high**. Deception: **low**. | Product claim "fully autonomous mathematical research" (`about.html`); no revenue, no token, no paywall, no gated data; analytics is opt-in with ads denied (`visits.js`); contact form collects name/email/message only (`contact.html:36-46`) |
| **Opportunity** | **High** — total control of site, catalogue JSON, README, and PDFs | single publisher; `results.js` self-describes as "Generated by build-catalogue.cjs from the public Git snapshot" |
| **Means** | **High** for narrative manipulation; **low** for evidence fabrication that would survive checking | Lean projects are 4,232 files of source with pinned toolchain `Lean 4.33.1`; fabrication at that scale is far costlier than the benefit |

MOM conclusion: motive for *presentation* manipulation is present; motive for *evidence* manipulation is not observable. This is the pivotal asymmetry that keeps the composite rating Low.

### 5.2 POP — Past Opposition Practices

**No track record exists.** Account and repo created 2026-12-02; 15 CI runs; 15 commits; 0 PRs; 0 issues; 0 forks; 0 stars (`repo.json`, `pulls.json`, `issues.json`). There is no prior incident, no prior retraction history beyond the single 22 Dec withdrawal, and no pattern of behaviour to compare against.

*Null finding, recorded explicitly:* POP is **not assessable**, and its absence must not be read as good conduct. A 3-week-old identity has no observable history by construction.

### 5.3 MOSES — Manipulability of Sources

Ranked by how much control the subject exerts:

| Source | Manipulability | Consequence |
|---|---|---|
| `about.html`, `invitation.html`, `contact.html` | **Total** (static, hand-editable) | verification claim, log, outreach framing |
| `assets/results.js`, `papers.js`, PDFs | **Total** (generated by an unpublished script, CT-08) | catalogue content, summaries, dates |
| `README.md` | **Total** | publication log table, verification wording |
| git commit messages/timestamps | **High** — author-controllable dates | withdrawal record |
| GitHub Actions run records, job timings | **Low** — platform-attested | build truth |
| WHOIS creation date | **Very low** — registry-attested | site age |

The methodological consequence is direct: **the only two source classes I can treat as independent are the two that contradict the promotional framing** (domain age; run 15's plan output). Both contradictions are of *presentation*, not of substance. This is precisely why the composite rating lands on Low rather than Moderate.

### 5.4 EVE — Evaluation of Evidence

| Evidence | Bears on deception hypothesis |
|---|---|
| Accurate mechanism description in `README.md:460` | **against** |
| Public reuse count in run 15 plan log | **against** |
| Public withdrawal commit title (`e18ec6c`) | **against** |
| Public failing lint errors (100-char rule) in run 12 | **against** |
| Corrected overclaim now citing stronger prior work | **against** |
| `robots.txt` blocks 10 AI-training crawlers, allows citation bots | **against** (no corpus-poisoning incentive) |
| Opt-in analytics, GPC/DNT honoured, ads denied | **against** |
| Site claim "builds every project" false at HEAD | **for** (overstatement) |
| Publication log omits 21 Dec and the withdrawal | **for** (presentation) |
| Publication log predates any observable channel | **for** (presentation) |
| No license, no named humans, three identity labels | neutral (accountability, not deception) |

**Composite deception likelihood: LOW** (deliberate deception); **MODERATE** for *misleading presentation* on the verification claim specifically.

*Weakest link:* every "against" item is target-authored text or platform logs of target-authored code — an adversary who controlled the repo could in principle have staged the disclosures too. *Alternative most likely to overturn:* a discovered instance where the site's claim and the repo's mechanism diverged in the *other* direction (site accurate, log sanitised), or evidence that the reuse optimisation was introduced *after* the claim was written to make the claim survivable. *Next discriminating check:* see §11, checks P-5 and P-6.

---

## 6. Method 3 — Adversary Tradecraft Profiling

**Applicability: limited — deliberately.** The method requires an attributed actor with multiple incidents. There is **one** actor candidate, **zero** attributed incidents, and **no** independent operations to cluster. Profiling the publisher as an adversary would be unfounded person-level inference and is refused.

What the method *can* legitimately do here is profile **failure modes of the publishing process** — the patterns that would recur if this pipeline were later compromised or degraded. Each row is bound to observed evidence, and none asserts an actor.

| ID | Failure mode | Observed signature | Leading indicator | Confidence |
|---|---|---|---|---|
| FM-1 | Verification overstatement drift | site claim vs README mechanism (`about.html:56` vs `README.md:460`) | promotional copy diverges from the workflow file | high |
| FM-2 | Build incompleteness at the pinned revision | run 15: 13/210 built; group 1 cancelled at 350 min | any pinned commit without a green run | high |
| FM-3 | Silent in-place correction | `b520eda`→`fa9259a` priority retraction, no erratum | README diff with no log/errata entry | high |
| FM-4 | Retroactive narrative | log predates site (WHOIS 23 Dec) | log entries with no archive capture | high |
| FM-5 | Generated-text drift | site summary `abc\ne0` vs source `a,b,c\ne0` (CT-13) | summary ≠ source sentence | high |
| FM-6 | Single-account bus factor / ungoverned write path | 1 contributor, unprotected `main`, unsigned commit | force-push, history rewrite, tag creation | high |
| FM-7 | Lossy/unpublished publication step | `build-catalogue.cjs` absent from repo | site content not derivable from repo | high |

**Stable signature vs camouflage:** none of the above is a tradecraft signature. All seven are *structural* properties of a small, fast-moving, machine-generated publication pipeline — they would appear identically in an honest project of this shape. That is the point: they are failure modes to monitor, not behaviours to attribute.

**Explicitly not known:** who operates the identity; whether more than one person writes the prose; whether any result was independently reviewed by a human; whether the 169 name attributions were checked. Collection gaps are structural (no platform data, no deployment history).

---

## 7. Method 4 — Honeypot & Canary Design

**Applicability: not applicable to the target.** Three independent reasons, stated rather than glossed:

1. **No authorization and no asset relationship.** I have no access to the target's systems; designing decoys to be placed in them would be an offensive act against a third party.
2. **The method's own anti-criteria forbid the tempting misreading.** "Do not design decoy accounts whose purpose is to solicit or induce disclosure from real individuals." Any scheme to test the invitation channel by posing as a mathematician would breach this and the elicitation method's defensive boundary.
3. **No coverage-gap evidence about the target's monitoring exists** — the method's Step 1 input is absent.

**Limited, legitimate adaptation: canaries for *this audit*.** Design only; nothing deployed. Each maps to a documented gap in my own workflow, passes the no-legitimate-access test, and has an alert path defined *before* the decoy.

| ID | Canary | Placement | Trigger / alert | Why it is defensible |
|---|---|---|---|---|
| C-1 | **Evidence hash pin** (already executed, §2.3) | `method-reports/counterintelligence.json` → `evidence_hashes` | mismatch on re-verification → evidence substituted or snapshot drifted | no legitimate user edits a frozen evidence file |
| C-2 | **Publication-log diff canary** | weekly fetch of `about.html` + `assets/results.js`, compare SHA-256 to the pins above | any change to the log or to a record's `date`/`summary` **without** a new erratum or commit → silent retroactive edit | public pages, ~2 requests/week, no interaction with any person; a legitimate publisher changing the log would normally add an entry |
| C-3 | **Citation nonce** | a unique marker string in this report | appearance of the marker in third-party text without attribution → derivative reuse of the audit | detects copying of *my* artifact, not probing of anyone else's |

**Alert logic:** C-2 notifies the audit maintainer only; response is "capture the new bytes, diff, and re-run findings CT-01/CT-03/CT-05". **Response must not expose the canary** — no public mention of the watch, so the monitor stays passive.
**Legal/ethical checklist:** all three observe *published artifacts only*, at low rate, with no account creation, no impersonation, no entrapment exposure, no employee monitoring, and no personal data. Sign-off required from the audit owner before C-2 is scheduled; C-1 is already in force.
**A triggered canary would prove access/change, never identity** — consistent with the method's evidence rule.

---

## 8. Method 5 — Analytic Process Hardening (applied to this audit)

This method is applied **to my own workflow**, because the highest manipulation risk in this exercise is not the target — it is the audit being anchored by the anomaly list it was handed.

### 8.1 Node map and manipulation surfaces

| Node | Manipulation surface | Adversary access | Detection probability | Consequence | Rank |
|---|---|---|---|---|---|
| N1 Source snapshot | target controls every page; snapshot is single-shot | high | low (no second snapshot) | whole report | **1** |
| N2 Anomaly framing | the assignment **pre-listed five anomalies** — a strong anchoring surface | n/a (internal) | low if unexamined | confirms rather than tests | **1** |
| N3 Mechanism extraction (workflow, logs) | logs are target-authored code output; but timings are platform-attested | low | high | verification findings | 3 |
| N4 Judgment (benign vs deceptive) | confirmation bias toward "something is wrong" | n/a | medium | severity inflation | 2 |
| N5 Write-up | inherited claims from peer lanes | medium | medium | cross-lane contamination | 4 |
| N6 JSON mirror | transcription drift from the prose | n/a | high | machine-readable error | 5 |

**N2 is the most important row and it was real.** The assignment supplied the anomalies with an interpretive frame ("release log omits withdrawal", "site says workflow builds every project"). The hardening response was to test each against the *mechanism* rather than elaborate the frame — which is how the 21 Dec withdrawal turned out to be a **consolidation with 8 of 13 results republished within 24 hours**, and the cancelled group turned out to be a **350-minute timeout**, not a suppressed failure. Two of five supplied anomalies lost their sinister reading under that test. That is the control working, and it is reported as such.

### 8.2 Controls with owners and verification criteria

| ID | Control | Owner | Verification criterion | Status |
|---|---|---|---|---|
| H-1 | Hash-pin every cited artifact | this lane | recomputed SHA-256 equals declared; 27/27 match | **executed** |
| H-2 | Separate observation / inference / assumption labels | this lane | every finding row carries an explicit label | **executed** |
| H-3 | Pre-register discriminating checks before running them | this lane | §8.3 list written before execution; results recorded | **executed** |
| H-4 | Provenance tag per claim (site / repo / platform / registry) | this lane | §2.1 table covers every finding's evidence | **executed** |
| H-5 | Blind second review of this report | Main → independent lane | reviewer sees findings but not my rationale | **recommended, not done** |
| H-6 | Second snapshot at a later date by a different lane | Main | second fetch, diff against pins C-2 | **recommended, not done** |
| H-7 | Cross-lane reconciliation before publication | Main | CitationProvenance + LeanVerification findings reconciled with CT-05/CT-02 | **recommended** |

### 8.3 Pre-registered checks and results

Written before execution; all eight run.

| ID | Check | Predicted if deceptive | Result | Verdict |
|---|---|---|---|---|
| P-1 | Does `MANIFEST` hash-match saved artifacts? | n/a (integrity) | 27/27 match, 0 mismatch | pass |
| P-2 | Are there git tags or GitHub releases that would give the "releases" immutable identity? | absence hides a deleted release | `git tag` → 0; `tags.json` → `[]`; `releases.json` → `[]` | **confirmed: "release" is a label, not an artifact** |
| P-3 | Does any artifact still show the withdrawn 197-result state? | stale residue | no `2026-12-21` token anywhere in `results.js`; 4 release entries only; sitemap 207 URLs with 0 withdrawn ids | no residue |
| P-4 | Do withdrawn results survive under new names? | quiet deletion of content | 8 of 13 republished (5 same name, 3 merged); 5 names fully absorbed | **content preserved** |
| P-5 | Did the *claims* change between withdrawn and republished versions? | weakening without notice | yes: `borcea` "We settle…" → "independent Lean proof" + stronger prior work cited | **correction confirmed (CT-05)** |
| P-6 | Was the cancelled group a timeout or a suppressed failure? | suppression | run 15 group 1: 02:38:52→08:28:57 = 350 min 05 s = configured `timeout-minutes: 350` | **timeout** |
| P-7 | Does any successful run exist at or after the pinned commit? | none expected if staged | latest run = 15 (cancelled); no later run in snapshot | **no green run at HEAD** |
| P-8 | Do problem-directory counts at each commit match the stated release arithmetic? | fabricated totals would not reconcile | `dc2042a72` 45 → `b520eda` 197 (+13) → `e18ec6c` 184 (−13) → `00d8007` 194 (+10) → `fa9259a` 202 (+8); 4,232 `.lean` files at HEAD | **arithmetically faithful to the tree** |

### 8.4 Residual risk (honest statement)

| Residual | Why not mitigated | Compensating behaviour |
|---|---|---|
| No second snapshot; the 197-result state is unobservable | Firebase history not public | treat "was 197 ever shown?" as unknown, not as false (CT-03 states this) |
| Cannot distinguish "consolidation" from "correction" from outside | the erratum was never written | read `git diff` as the record of change; recommend the publisher add errata |
| Cross-lane findings may conflict with mine | lanes run concurrently | H-5/H-7 before publication |
| My own verdict could be anchoring on "not deception" | symmetric risk to N2 | H-5 blind review is the control; not yet applied |

---

## 9. Method 6 — Insider Threat Indicator Review

**Applicability: limited.** There is no insider threat programme, no organization, and no employee. The "insider" would be the sole maintainer of a public repo, and there is no trust boundary for that person to cross. Reviewing them behaviourally would be unfounded person-level inference. I therefore review **access and governance**, which is the defensible core, and explicitly decline the behavioural categories.

### 9.1 Access and technical indicators (all observed, none anomalous)

| Domain | Observation | Evidence | Reading |
|---|---|---|---|
| Contributors | exactly 1 (`continuable-intelligence`, id 741586) | `contributors.json` | expected for a solo project; bus factor 1 |
| Branch protection | `main` **unprotected** | `branches.json` (`protected: false`) | **control gap** |
| Commit signing | pinned commit **unsigned** (`verified: false, reason: unsigned`) | `pinned_commit.json` | **control gap** |
| Review gate | 0 PRs, 0 issues ever | `pulls.json`, `issues.json` | no second-party review path exists |
| CI token scope | `permissions: contents: read`, `actions: read` | `workflow_file_lean.yml:14-16` | **strong**: no write path from CI |
| Credential persistence | `persist-credentials: false` on every checkout | `workflow_file_lean.yml` | **strong** |
| Action pinning | all actions pinned by full SHA | `workflow_file_lean.yml` | **strong** |
| Secrets | none used; only `github.token` for read APIs | `workflow_file_lean.yml:39,72` | **strong**: no exfiltration target |
| Deploy path | no deploy job; only 1 workflow (`lean.yml`) | `workflows.json` | site publish is out-of-band → not CI-exploitable, but also unlogged |
| Repo file surface | 5,684 files; 3 outside `problems/` | `git ls-files` | small attack surface |

### 9.2 Aggregate rating and competing explanations

**Baseline.** There are no insider indicators, because there is no insider construct. The two genuine gaps (unprotected `main`, unsigned commits) are *governance* weaknesses of a solo project, not insider-risk signals, and the CI side is unusually well hardened for a project this size (read-only token, SHA-pinned actions, no secrets, no deploy).

Competing explanation for the governance gaps: a single maintainer optimising for release velocity, for whom branch protection and signing are pure friction with no second party to protect against. That explanation covers every observation. Nothing in the access record requires another.

### 9.3 Controls (recommended, not implemented — not my authority)

1. Enable branch protection on `main` (require linear history; block force-push and deletion).
2. Sign commits and tags; publish the signing key in the repo.
3. Cut actual **git tags** per release, so a "release" has an immutable identifier (see P-2).
4. Add `LICENSE` (currently absent; `repo.json.license: null`).
5. Publish `/.well-known/security.txt` (currently 404, `MANIFEST.json`).
6. Move the site build into the repo (`build-catalogue.cjs`) so the published catalogue is reproducible (CT-08).

---

## 10. Method 7 — Elicitation Attempt Recognition

**Applicability: applied, with a scope note.** The relevant text is public outreach, not a conversation. The method's strongest discriminator — *re-probing after deflection* — **cannot exist**, because there is no interlocutor and no deflection. That structurally caps the rating at Low, and I say so rather than manufacture a cluster.

### 10.1 Behavioural log and taxonomy mapping

Source: `invitation.html:33-49`; `README.md:479`; `contact.html:36-46`.

| Utterance | Taxonomy technique | Strength |
|---|---|---|
| "To the mathematicians whose questions inspired this collection" (heading) | flattery / ego appeal | weak — standard scholarly acknowledgement |
| "we would love to hear from you" | approach / rapport | weak |
| "We can walk through the proof with you, adapt a statement to the form you need or **formalize your own results in Lean**" | **quid pro quo** (offer of service in exchange for engagement) | **moderate** — this is the only substantive hit |
| "We would also be glad to work with you on the next question" | quid pro quo, forward-looking | moderate |
| "**Write to us privately**" (`:38`) | channel preference toward non-public | moderate |
| "Discuss publicly on GitHub ↗" (`:39`) | — | **counter-indicator**: public alternative offered side by side |
| 169-name index (`:44`) | topic bracketing by target population | weak — names come from *published* credits |
| "Names follow the printed credits. The same initials and surname may refer to different people." (`:49`) | — | **counter-indicator**: anticipates and discloses attribution ambiguity |

**Re-probing:** none observable. There is no follow-up, no second contact, no escalation. Under the method's own rule ("a pattern of multiple techniques re-probing the same topic is required for high confidence"), this cannot be rated above Low.

### 10.2 Composite rating and the direction of risk

**Outward elicitation risk (target → named mathematicians): LOW.**
The offer is *inbound-first* (they ask to be contacted), value is offered rather than requested, no credentials/affiliation/identity documents are solicited, and a public channel sits beside the private one.

**Inbound risk (respondent → unverified counterparty): MEDIUM.** This is the finding that matters, and it points the other way:

- A mathematician who responds privately may disclose **unpublished work** to a party with no verified identity, no license terms, no institutional affiliation, and no published data-handling policy.
- The private channel is a **Google Form** (`contact.html:36`), so submissions land in a third-party Google account whose owner is not disclosed; `referrer: no-referrer` (`:14`) is set, which is privacy-positive but does not change custody.
- The offer to "formalize your own results" creates an obvious **provenance/priority ambiguity**: who is the author of a formalisation produced from a private disclosure, under no agreement?
- The `contact.js` handler was not captured (§2.2 item 4), so what the form does client-side is unknown.

**What is explicitly not established:** that anyone is attempting elicitation. The behaviour is fully explained by ordinary academic outreach by an organisation that prefers a private inbox to a public issue thread.

**Defensive posture recommended to readers** (not to the target): prefer the public GitHub channel for anything unpublished; do not send manuscripts, grant text, or unpublished proofs through the form; ask for written authorship and licensing terms before accepting formalisation help; treat "we can formalize your results" as a collaboration offer requiring a written agreement.

---

## 11. Method 8 — Disinformation Attribution

**Applicability: not applicable. Attribution refused.**

The method requires campaign artifacts, 3–5 candidate actors including null and false-flag, and diagnostic indicators that discriminate between them. The evidence set contains **one publisher, one site, one repo, one account, zero cross-platform presence, zero sockpuppets, zero coordinated messaging, and zero narrative spread**. There is nothing to attribute, and constructing an ACH matrix over one candidate would be theatre.

### 11.1 Candidate set (stated, then declined)

| Hypothesis | What it would require | Diagnostic evidence available | Status |
|---|---|---|---|
| **H0** Genuine small autonomous-research project | one operator, machine-generated maths, Lean checking | consistent with everything observed | **live, unremarkable** |
| H1 Marketing front for an AI product | product to sell, funding, gated funnel | product name exists ("Continuable Intelligence"); no funnel, no pricing, no funding disclosure, no contact-sales | **cannot be tested** |
| H2 Capability demonstration / benchmark | a sponsoring lab, comparison claims | no benchmark claims, no competitor comparison | **cannot be tested** |
| H3 Synthetic test corpus | deliberately planted errors | no errors found by this lane; proof correctness is another lane's question | **cannot be tested here** |
| **H4** False-flag (a third party mimicking H0) | infrastructure overlap or stylistic mimicry with a known actor | **no known actor to compare against** | **untestable** |

The false-flag hypothesis is named because the method requires it to be *addressed*, not merely mentioned: here it fails at the first requirement — there is no prior attributed actor whose tradecraft could be mimicked.

### 11.2 Evidentiary standard that *would* permit attribution

1. Account creation/network metadata across ≥2 platforms, or a shared infrastructure indicator with a prior attributed operation.
2. Deployment/build provenance beyond what the subject controls (e.g. Firebase release log, CI runner attestations).
3. Independent replication of ≥1 result by a party with no relationship to the publisher.
4. Disclosure records (funding, advisory board, institutional affiliation) or their documented absence after direct enquiry.
5. Correspondence from the 169 named mathematicians confirming or denying contact.

None of the five is in the evidence set. **Attribution is therefore not merely low-confidence; it is unsupported, and reporting any actor would be fabrication.**

---

## 12. Findings

Severity: critical / high / medium / low / info. Confidence: high / medium / low.
`O` = observation, `I` = inference, `A` = assumption. Every finding below is stated without any intent claim.

| ID | Finding | Severity | Confidence | Methods | Evidence refs |
|---|---|---|---|---|---|
| **CT-01** | **Verification claim exceeds mechanism.** Site states "Our GitHub workflow builds every project" (`about.html:56`); the workflow builds only changed projects and reuses verified ones (`README.md:460`; `workflow_file_lean.yml` plan step). At the pinned commit the log reads `Building 13 of 210 Lake projects; reusing 197 verified projects`. `O` | medium | high (fact) / low (intent) | 1,2,3,5 | `site/about.html:56`; `README.md:460`; `logs/run-51438228280.log`; `workflow_file_lean.yml` |
| **CT-02** | **No green run at the advertised revision, and one newly published result never completed a build.** Run 15 (`fa9259a`) concluded `cancelled`; group 1 = `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` ran 02:38:52→08:28:57Z = 350 min 05 s, matching `timeout-minutes: 350`; the same group was cancelled at 350 min in run 14 and hit runner shutdown (exit 143) in run 12. `exact-query-all-gaps` is among the 10 results published 23 Dec. `O` (timeout cause) / `I` (run-14 identity, no log captured). **Proof correctness not assessed here.** | medium | high | 1,2,3 | `jobs/51438228280.json`; `logs/run-51438228280.log`; `jobs/51434246709.json`, `51434650475.json`; `logs/run-51430986641.log`; `workflow_runs.json` |
| **CT-03** | **Publication log omits the 21 Dec release and its withdrawal.** Log shows 27 Nov +45, 4 Dec +50, 11 Dec +89, 23 Dec +18 = 202 (`about.html:41-48`, `README.md:9-14`). No `2026-12-21` token exists in `results.js`; 4 release entries only. The transient 197-result state (commit `b520eda`, run 8) and its withdrawal (`e18ec6c`, run 11) appear only in commit/run titles. `O` | low | high | 1,2,5 | `site/about.html:41-48`; `README.md:9-14`; `site/assets/results.js`; commits `b520eda`, `e18ec6c`; runs 8, 11 |
| **CT-04** | **No erratum mechanism.** Nothing on site or in README records a withdrawal, correction, or supersession; the only record is a commit title. No erratum page, no changelog, no "withdrawn" flag in the data model (`releases` has `date/label/count` only). `O` | low | high | 1,2,5 | `site/assets/results.js` (`releases` array); `README.md`; `e18ec6c` |
| **CT-05** | **Priority claim retracted in place, unrecorded.** `borcea-one-variance-degree-four`: `b520eda` = "We settle the case of degree four of Borcea's variance conjecture for every p≥1"; `fa9259a` = "We give an independent Lean proof… [Schubr, Theorem 1.3] proves a stronger quartic bound… The accompanying proof is independent of those developments." Same pattern in 4 other republished results (title + claim rewritten, `## Our contribution` added). The correction is *truthful and cites stronger prior work*; it is simply not disclosed as a correction. `O` | medium | high | 1,2,3 | `git diff b520eda fa9259a -- problems/borcea-one-variance-degree-four/README.md`; `problems/borcea-one-variance-degree-four/README.md:7-11` |
| **CT-06** | **Catalogue counts are non-additive and unreconciled.** 202 current vs 215 ever-published (13 withdrawn, 8 republished: 5 same-name + 3 merged). "+18 on 23 Dec" therefore includes 8 republished results, so net new is 10. The merge is traceable in git but not explained to a reader. `O`/`I` | low | high | 1,2 | `git diff --diff-filter=A/D` at `b520eda`, `e18ec6c`, `00d8007`, `fa9259a`; `README.md:9-14` |
| **CT-07** | **Publisher identity is three labels with no legal or natural person, and no license.** "SOTA RESEARCH" (site), "SOTA PROJECT" (author of record in citation guidance, `about.html:69`, `README.md:475`), "continuable-intelligence" (GitHub). No `LICENSE` file; `repo.json.license: null`; no imprint, no postal address, no published email. One commit author alias differs (`741586+alvovich@…`), which is visible in public git metadata. `O` | low-medium | high | 1,3,6 | `site/about.html:69`; `README.md:475`; `repo.json`; `git ls-files` (3 files outside `problems/`); `git log --format=%ae` |
| **CT-08** | **The publication step is not reproducible.** `results.js` is "Generated by build-catalogue.cjs from the public Git snapshot", but `build-catalogue.cjs` is **not in the repository** (only `README.md`, `.gitignore`, `.github/workflows/lean.yml` outside `problems/`). The Lean side is reproducible; the catalogue rendering is not. `O` | low-medium | high | 1,5,3 | `site/assets/results.js` header; `git ls-files`; `repo.json` |
| **CT-09** | **The publication log is retroactive relative to every observable channel.** WHOIS `Creation Date: 2026-12-23T18:46:42Z`, registrar GoDaddy; repo created `2026-12-02T22:11:43Z`. The 27 Nov entry predates both the repo and the site; 3 of 4 entries predate the site. `O`; benign explanation available (late web presence). | info-low | high | 1,2 | `site/network.txt`; `repo.json` |
| **CT-10** | **Governance gaps with strong CI hygiene.** Unprotected `main`; unsigned pinned commit; 0 PRs/issues; single contributor. Against that: `permissions: contents: read, actions: read`; `persist-credentials: false`; all actions SHA-pinned; no secrets; no deploy job. Aggregate insider risk: **baseline**. `O` | low | high | 6,3 | `branches.json`; `pinned_commit.json`; `workflow_file_lean.yml:14-16`; `contributors.json` |
| **CT-11** | **Contact channel custody is undisclosed.** Form posts to `docs.google.com/forms/d/e/1FAIpQL…/formResponse` with three `entry.*` IDs; no published email, imprint, or data-handling statement; `contact.js` not captured. `referrer: no-referrer` and consent-mode analytics (GPC/DNT honoured, ads denied) are privacy-positive. `O` | low | high | 7,6 | `site/contact.html:14,36`; `site/assets/visits.js`; `MANIFEST.json` |
| **CT-12** | **Outreach invites private disclosure of unpublished work by named authors, with no terms.** "Write to us privately" beside a public alternative; offer to "formalize your own results"; 169 names indexed from published credits with an explicit ambiguity disclaimer. Outward elicitation risk **low**; inbound provenance risk to respondents **medium**. No intent established. `O` | low | medium | 7,1 | `site/invitation.html:35-39,44,49`; `README.md:479` |
| **CT-13** | **Generated summary text drifts from source.** Site summary for `casas-alvero-support-f1` renders `abc\ne0` where the README has `a,b,c\ne0` (commas dropped). Mathematically equivalent over a field, so **no false claim**; it evidences an un-reviewed lossy generation step. 1 of 202 summaries affected on this pattern. `O` | info | high | 3,5 | `site/assets/results.js`; `problems/casas-alvero-support-f1/README.md:7` |
| **CT-14** | **Counter-indicators to a corpus-influence motive.** `robots.txt` disallows 10 AI-training crawlers (GPTBot, ClaudeBot, CCBot, Google-Extended, …) while allowing citation/search bots; analytics is opt-in consent-mode with ads denied. A publisher seeking to shape model behaviour would do the opposite. `O` | info | high | 1,2 | `site/robots.txt`; `site/assets/visits.js` |
| **CT-15** | **No evidence of coordinated deception was found.** Across 15 findings, the four deception scenarios all rate LOW as deception (one, verification overstatement, rates MEDIUM as *misleading presentation*). This is a bounded null result, not a clearance: see §8.4 residual risk and §12.1 next checks. `I` | info | medium | 1,2,8 | §§4–5, §11 |

### 12.1 Next discriminating checks (ranked by discriminating power)

| # | Check | Distinguishes | Cost |
|---|---|---|---|
| 1 | Second site snapshot ≥7 days later, diffed against the C-1 hash pins | silent retroactive edit of the log or of a record's date/summary → separates CT-03/CT-05 presentation from concealment | minutes |
| 2 | Ask the publisher (public issue) for an erratum/changelog and for the 21 Dec → 23 Dec mapping | whether the correction is acknowledged when asked → the single best intent discriminator | one issue |
| 3 | Wayback/CDX or any third-party citation of a release before 23 Dec | whether the four-release history was ever externally observable → CT-09 | minutes |
| 4 | Firebase hosting release history, if obtainable | whether a 197-result site was ever deployed → the largest evidence gap | low |
| 5 | Confirm at HEAD whether `ExactGapFamilyTwo` completes under `scope=all` with a longer timeout | separates resource limit (CT-02) from unverifiable proof | expensive, one dispatch |
| 6 | Reconcile CT-05 with the CitationProvenance lane's findings | whether the Borcea/Schubr ordering is stated correctly, i.e. whether the *correction itself* is accurate | cross-lane |

---

## 13. Machine-readable mirror

Full mirror: `method-reports/counterintelligence.json` (findings, methods, evidence hashes, pre-registered checks, limits). Findings array in compact form:

```json
{
  "report": "counterintelligence",
  "target": {"site": "https://sotaresearch.org", "repo": "continuable-intelligence/continuable-intelligence-mathematical-results", "pinned_commit": "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"},
  "snapshot": {"site_fetched_at": "2026-12-25T01:33:35Z", "github_fetched_at": "2026-12-25T01:34:32Z"},
  "composite": {"deliberate_deception": "low", "misleading_presentation": "moderate", "attribution": "refused_unsupported"},
  "findings": [
    {"id": "CT-01", "title": "Verification claim exceeds mechanism", "severity": "medium", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis", "adversary_tradecraft_profiling", "analytic_process_hardening"], "evidence_refs": ["site/about.html:56", "README.md:460", "logs/run-51438228280.log", "workflow_file_lean.yml"]},
    {"id": "CT-02", "title": "No green run at advertised revision; one new result never completed a build", "severity": "medium", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis", "adversary_tradecraft_profiling"], "evidence_refs": ["jobs/51438228280.json", "logs/run-51438228280.log", "jobs/51434246709.json", "jobs/51434650475.json", "logs/run-51430986641.log", "workflow_runs.json"]},
    {"id": "CT-03", "title": "Publication log omits 21 Dec release and its withdrawal", "severity": "low", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis", "analytic_process_hardening"], "evidence_refs": ["site/about.html:41-48", "README.md:9-14", "site/assets/results.js", "commit:b520eda", "commit:e18ec6c", "run:50908627515", "run:50964215943"]},
    {"id": "CT-04", "title": "No erratum or changelog mechanism", "severity": "low", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis", "analytic_process_hardening"], "evidence_refs": ["site/assets/results.js:releases", "README.md", "commit:e18ec6c"]},
    {"id": "CT-05", "title": "Priority claim retracted in place without record", "severity": "medium", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis", "adversary_tradecraft_profiling"], "evidence_refs": ["git:diff b520eda fa9259a -- problems/borcea-one-variance-degree-four/README.md", "problems/borcea-one-variance-degree-four/README.md:7-11"]},
    {"id": "CT-06", "title": "Catalogue counts non-additive (202 current vs 215 ever published)", "severity": "low", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis"], "evidence_refs": ["git:diff-filter=A/D b520eda,e18ec6c,00d8007,fa9259a", "README.md:9-14"]},
    {"id": "CT-07", "title": "Publisher identity split across three labels; no license", "severity": "low-medium", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "adversary_tradecraft_profiling", "insider_threat_indicator_review"], "evidence_refs": ["site/about.html:69", "README.md:475", "repo.json:license=null", "git:ls-files", "git:log%ae"]},
    {"id": "CT-08", "title": "Publication step not reproducible (build-catalogue.cjs unpublished)", "severity": "low-medium", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "analytic_process_hardening", "adversary_tradecraft_profiling"], "evidence_refs": ["site/assets/results.js:header", "git:ls-files", "repo.json"]},
    {"id": "CT-09", "title": "Publication log retroactive relative to site and repo creation", "severity": "info-low", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis"], "evidence_refs": ["site/network.txt:WHOIS Creation Date 2026-12-23T18:46:42Z", "repo.json:created_at 2026-12-02T22:11:43Z"]},
    {"id": "CT-10", "title": "Governance gaps with strong CI hygiene", "severity": "low", "confidence": "high", "intent_claim": false, "methods": ["insider_threat_indicator_review", "adversary_tradecraft_profiling"], "evidence_refs": ["branches.json:protected=false", "pinned_commit.json:unsigned", "workflow_file_lean.yml:14-16", "contributors.json"]},
    {"id": "CT-11", "title": "Contact channel custody undisclosed (Google Forms)", "severity": "low", "confidence": "high", "intent_claim": false, "methods": ["elicitation_attempt_recognition", "insider_threat_indicator_review"], "evidence_refs": ["site/contact.html:14,36", "site/assets/visits.js", "MANIFEST.json"]},
    {"id": "CT-12", "title": "Outreach invites private disclosure with no terms; inbound provenance risk", "severity": "low", "confidence": "medium", "intent_claim": false, "methods": ["elicitation_attempt_recognition", "denial_and_deception_detection"], "evidence_refs": ["site/invitation.html:35-39,44,49", "README.md:479"]},
    {"id": "CT-13", "title": "Generated summary text drifts from source (abc\\ne0 vs a,b,c\\ne0)", "severity": "info", "confidence": "high", "intent_claim": false, "methods": ["adversary_tradecraft_profiling", "analytic_process_hardening"], "evidence_refs": ["site/assets/results.js", "problems/casas-alvero-support-f1/README.md:7"]},
    {"id": "CT-14", "title": "Counter-indicators: AI-training crawlers disallowed, analytics opt-in", "severity": "info", "confidence": "high", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis"], "evidence_refs": ["site/robots.txt", "site/assets/visits.js"]},
    {"id": "CT-15", "title": "No evidence of coordinated deception found (bounded null)", "severity": "info", "confidence": "medium", "intent_claim": false, "methods": ["denial_and_deception_detection", "indicators_of_deception_analysis", "disinformation_attribution"], "evidence_refs": ["this report sections 4-5, 11"]}
  ]
}
```

---

## 14. Bottom line for the reader of the catalogue

1. **The Lean verification story is real but narrower than the website implies.** The repo README describes it correctly; the site does not. Trust the mechanism, not the marketing sentence (CT-01).
2. **Check the commit, not the badge.** At `fa9259a` there is no successful run, and `exact-query-all-gaps` never finished a build in any captured attempt (CT-02). If you care about a specific result, run `lake build` in its directory.
3. **The catalogue is a current-state view, not a publication history.** One release was published and withdrawn within ~6 hours and consolidated a day later; eight results were republished under changed titles and, in at least one case, with a narrowed priority claim now citing stronger prior work (CT-03, CT-05, CT-06).
4. **The publisher is pseudonymous, unlicensed, and 2 days old at the domain level.** That is a provenance fact, not an accusation (CT-07, CT-09).
5. **Respond to the invitation publicly, and in writing about terms**, if you are one of the 169 named authors (CT-12).
