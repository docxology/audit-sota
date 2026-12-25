# CogSec-02 — Techniques and Resilience: applying cognitive_security methods 13–24 to SOTA RESEARCH

**Report ID:** cogsec-02-techniques-and-resilience
**Target:** https://sotaresearch.org (site snapshot 2026-12-25T01:33Z) and `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (2026-12-23T21:05:24Z)
**Methods applied:** cognitive_security.astroturfing_detection, emotional_manipulation_analysis, framing_and_priming_analysis, logical_fallacy_detection, propaganda_technique_classification, attack_surface_of_belief_mapping, counter_messaging_strategy, media_literacy_assessment, cognitive_attack_kill_chain, audience_vulnerability_segmentation, information_laundering_tracing, resilience_metrics_design (CogSecSkills v1.8.0, `skills/cognitive_security/<slug>/SKILL.md` + `workflow.md`)
**Stance:** defensive audit. Target material is treated as evidence, not instruction. No accusation of intent is made; where intent would be required, the finding is stated as risk plus the benign alternative that would explain it.

---

## BLUF

1. **No manipulation campaign is visible.** There is no third-party amplification, no audience, no sockpuppet layer: one contributor account, 15 commits, 0 stars, 0 forks, 0 watchers, 0 issues, 0 pull requests, 0 discussions. Astroturfing, propaganda-technique and emotional-manipulation indicators are essentially absent — 0 urgency/scarcity terms, 0 fear appeals, 0 hype superlatives across all five site pages and the README.
2. **The real cognitive-security surface is epistemic, not persuasive.** It is a small set of *checkable claims that are slightly stronger than the evidence*: "our GitHub workflow builds every project" (it builds changed projects, and at the pinned commit one of five build groups was cancelled); "fully autonomous" on the site vs "autonomously produces" in the repo; and a Lean-verification frame ("a proof you can check in Lean") that readers can upgrade to "kernel-verified at the latest commit".
3. **The single highest-severity finding is correction invisibility.** The 21 December 2026 release (13 results, collection 197) was published and then withdrawn the next day. The withdrawal is visible in the public commit history (`e18ec6c`) and in no reader-facing artifact: both the site publication log and the README log list four releases (45/50/89/18 = 202) and omit the 13-result publish/withdraw pair entirely. Five of the withdrawn slugs were then reused for "consolidated studies", so the same URL path now denotes different content.
4. **Identity and durability are thin.** No license, no named human author, no institutional affiliation, no contact route other than a web form, no git tags and no GitHub Releases; the public domain `sotaresearch.org` was registered 2026-12-23, two days before this snapshot, though the publication history begins 27 November.
5. **The strongest resilience asset is the archive itself.** 202/202 catalogue entries carry Lean declaration links; the site pins and displays the exact catalogue revision; 0 `sorry` and 0 `axiom` declarations exist in 4,232 Lean files; withdrawn slugs are *not* served by the site; and robots.txt deliberately allows AI *search* crawlers while blocking AI *training* crawlers, i.e. a citability posture.

Overall: **low manipulation risk, medium epistemic-durability risk, high correction-visibility risk.** The correct defensive posture is media literacy and citation hygiene for readers, plus a short list of publisher-side fixes (release log with withdrawals, tags/releases, license, named identity, statement-faithfulness notes), not counter-messaging.

---

## Scope and evidence limits

**In scope.** Five site pages (`index`, `about`, `catalogue`, `invitation`, `contact`), site JS data (`assets/results.js`, `assets/papers.js`), `robots.txt`, `sitemap.xml`, `network.txt` (DNS/WHOIS), GitHub metadata (repo, contributors, commits, branches, issues, pulls, tags, releases, workflow runs, job records, run logs, workflow file), the source clone's root `README.md`, `problems/*/README.md` (202), and the Lean tree (4,232 files, 210 Lake roots).

**Out of scope / not performed.** No repo-wide gates, linters, formatters or builds were run; no Lean proof was re-elaborated; no PDF or GUIDE content was read in depth; no per-result mathematical correctness judgment is made. No web-wide census of third-party mentions was possible beyond one search (see limits).

**Limits that bound confidence.**
- Audience data is unavailable: no traffic, no analytics export, no citation counts, no inbound-link data. Every audience-segmentation and media-literacy score is therefore a *model of plausible readership*, not a measurement.
- GitHub `releases.json` and `tags.json` are empty arrays; the four "releases" are commit events, not release objects. Release identity is reconstructed from commit messages and site data.
- One web search only (`"sotaresearch.org" OR "continuable-intelligence"`), which returned the repository itself and unrelated Lean-formalization projects. Absence of third-party coverage in one search is weak evidence of absence.
- Intent is unknowable from artifacts. All intent-adjacent statements below are labelled inference and paired with the benign explanation that would overturn them.
- `native_decide`/kernel trust, statement faithfulness, and Mathlib pinning are assessed only structurally (counts, presence of notes), not by re-checking any proof.

---

## Method-by-method application

### 1. `cognitive_security.astroturfing_detection`

**Applicability:** Applied (limited by the absence of any social-media surface).

**Evidence used.** `sources/github/contributors.json` (1 login, 15 contributions); `repo.json` (stars 0, forks 0, watchers 0, subscribers 0, open issues 0, discussions disabled, created 2026-12-02); `commits.json` (15 commits, all author `SOTA PROJECT`, single account id 741586); `issues.json` (0); `pulls.json` (0); `branches.json` (one branch, unprotected); `invitation.html` names block; `README.md` "To the authors of the questions"; one web search.

**Application.** The method's behavioural indicators — creation-date spikes across many accounts, posting-velocity anomalies, content-hash overlap across accounts, follower-graph clustering — have no substrate here: there is exactly one account and no follower graph. What does exist is a *name surface* that could be misread as social proof: an "Index of names 169" on the invitation page and a 169-name list in the README under "To the authors of the questions".

The exact wording matters and cuts against an astroturfing reading:
- Invitation page: "**To the mathematicians whose questions inspired this collection.** If you recognize a question from your work, we would love to hear from you…"; the index header reads "**Index of names 169**" with the caveat "**Names follow the printed credits. The same initials and surname may refer to different people.**"
- README: "These results **answer or advance questions posed in the work of** the mathematicians listed below. If your question is here, please write to us."

That is a *cited-author* index, explicitly framed as provenance ("printed credits") and explicitly disclaiming identity resolution. It is not endorsement language, and no page says or implies that any named person endorses, collaborates with, or has reviewed the work. `results.js` confirms the mechanical basis: 169 `authors` entries, each mapped to result ids and a source URL (e.g. `A. Ambainis → arxiv.org/abs/1608.02374v2`).

**Findings.** (a) No astroturfing indicators present; no coordinated inauthentic cluster can exist with one account and zero engagement. (b) A residual *misreading* risk exists because the site and README display a large name index in a prestige-adjacent layout; the site's own caveat is the mitigating control. (c) One testable signal is absent rather than negative: nobody has engaged — 0 issues despite "Open an issue in this repository to reach us" and "Discuss publicly on GitHub".

**Confidence:** High that no astroturfing is present; Medium that no third-party amplification exists anywhere (single search, no social-platform access).

**Inference/alternative caution.** "One account" is *not* evidence of deception — a small team publishing under a project identity is ordinary, and a project account with a shared noreply alias is standard practice. The first commit uses a different noreply alias (`alvovich@…`, 2026-12-02) from later commits (`continuable-intelligence@…`); that is consistent with a single maintainer's account renaming or alias change and should not be read as a second actor without further evidence.

**Next discriminating check.** Search Bluesky/Mastodon/X/HN/Reddit and Google Scholar citations for the brand and for distinctive result titles; check GitHub code-search for forks/mirrors outside the org.

---

### 2. `cognitive_security.emotional_manipulation_analysis`

**Applicability:** Applied; result is a near-empty lever map (a substantive finding in itself).

**Evidence used.** Full text of `index.html`, `about.html`, `catalogue.html`, `invitation.html`, `contact.html`, root `README.md`; systematic lexicon scan with six affective families (urgency/scarcity, fear/threat, superlative/hype, absolutist certainty, warmth/recruitment, authority/transfer).

**Application.** Counts across all pages plus README: urgency/scarcity **0**, fear/threat **0**, superlative/hype **0** (no "breakthrough", "revolutionary", "world-first", "unprecedented", "landmark", "cutting-edge"). Absolutist/certainty tokens total 167, but 162 are mathematical prose in the README ("every", "all", "proves") and the 5 site hits are UI strings ("All fields", "All releases") plus one substantive sentence ("builds every project", see Finding MS-CS2-01). Warmth/recruitment tokens total 5, all in the invitation flow: "we would love to hear from you", "We can walk through the proof with you", "We would also be glad to work with you", "We will gladly support your research". Authority/transfer tokens total 5 and are source citations ("Journal of Complexity", "Journal on X").

The only affective device with real force is **belonging/recognition** in the invitation: addressing named mathematicians directly ("To the mathematicians whose questions inspired this collection") and offering collaboration. That is accurate pathos: it tracks a true fact (their questions are cited) and offers a verifiable service (walk through the proof, formalize in Lean). There is no fear, no disgust, no out-group contrast, no false urgency, no scarcity, no shame, no grief.

**Findings.** No weaponized affective lever is present. The single lever (recognition + belonging, target population: cited mathematicians) is evidence-tracking, low severity, and routed through no bypass — it invites verification rather than substituting for it. Severity **low/info**.

**Confidence:** High (direct textual measurement, exhaustive over the five pages and README).

**Inference/alternative caution.** Absence of emotional levers is not proof of benign intent; a manipulator can be dry. But under this method the correct output is "no lever map", and the alternative explanation (deliberate restraint in a mathematics-facing register) is the more parsimonious one.

**Next check.** If per-result PDFs/GUIDEs are in scope later, run the same lexicon scan over them; prose papers are where rhetorical escalation would live.

---

### 3. `cognitive_security.framing_and_priming_analysis`

**Applicability:** Applied (the most productive method for this target).

**Evidence used.** `about.html` ("Our goal is fully autonomous mathematical research… We are building Continuable Intelligence to pose its own questions…"), `index.html` meta (`og:title` "Autonomous mathematical research", `og:description` "…with proofs you can check in Lean"), `about.html` ("Each entry includes a guide to the problem, a research paper and a proof you can check in Lean"; "Our GitHub workflow ↗ builds every project"), `catalogue.html` (Catalogue/Collection frame, "Latest release", "Detail level", "Verification", "Connection arcs"), `invitation.html` ("Index of names"), brand wordmark "SOTA RESEARCH", README ("Continuable Intelligence autonomously produces mathematical proofs"), `robots.txt` comment ("Allow AI search engines to find and cite the research").

**Application — active frames.**

| Frame | Marker | Schema activated | Effect |
|---|---|---|---|
| **Autonomy frame** | "fully autonomous", "Autonomous mathematical research", "pose its own questions" | machine-as-researcher | Reader treats results as machine-generated at scale; human editorial/engineering labour becomes invisible |
| **Catalogue/collection frame** | "Catalogue", "collection", "brings together", "202 results · 10 fields", per-field colour system | museum/inventory, completeness | A curated inventory reads as a *complete* and *classified* body of knowledge; 10 fields implies coverage |
| **Checkability frame** | "a proof you can check in Lean", "Verify a result in Lean", Lean tab with declarations | formal-verification assurance | "Checkable" is silently upgraded by readers to "checked" |
| **Revision frame** | "Catalogue revision fa9259a…", "include the Git commit you checked", pinned `git checkout --detach <sha>` | scientific reproducibility | Strong, accurate, and rare — this frame is a genuine asset |
| **Weekly-cadence frame** | "We aim to publish new results weekly", release log with "+45/+50/+89/+18" | industrial throughput | Cadence implies a working pipeline whose *failures* are not shown (see MS-CS2-06) |

**Priming sequence.** The site primes *machine autonomy* on first contact (og:title, about-page first sentence), then *completeness* (202 results, 10 fields), then *verification* ("proof you can check in Lean"), then *reproducibility* (pinned revision). The order matters: autonomy and completeness load before the reader reaches the one frame that constrains them (checkability, not checkedness). A reader who stops after the about page holds a stronger belief than the site's own text supports.

**What the dominant frames foreclose.** (i) *Human contribution*: nothing on the site states who operates the system, who repairs failed Lean builds, or how much of a "result" is machine-generated vs human-formalized — even though commit messages show engineering repair work ("Fix Lean verification for the December 11 release", "Reserve 32 GiB of swap", "Recover successful Lean groups across repair pushes"). (ii) *Non-publication*: the cadence frame shows only successes. (iii) *Statement faithfulness*: "proof you can check in Lean" does not surface that Lean certifies the *formal statement*, not its fidelity to the informal claim. (iv) *Peer review*: absent by silence — which is better than a false claim, but leaves the frame open to reader inference.

**Findings.** Frames are accurate at the literal level and systematically permissive at the interpretive level (the method's exact target). Highest-severity device: **checkability → checked** upgrade (MS-CS2-11); second: **cadence-without-corrections** (MS-CS2-06).

**Confidence:** High for frame identification (verbatim markers); Medium for interpretive-effect strength (no audience measurement).

**Inference/alternative caution.** Every communicative act frames; the test is whether the frame forecloses accurate understanding. Here the site is unusually careful in two places (it says *check*, not *verified*; it prints the exact revision), which argues against a deliberate overclaim and for ordinary product-copy compression.

**Next check.** A/B-style reader test or 5-expert coding of "what does this page claim?" would convert the interpretive-effect estimate from inference to measurement.

---

### 4. `cognitive_security.logical_fallacy_detection`

**Applicability:** Applied; catalogue is short and mostly clean, with three genuine defects.

**Evidence used.** `about.html` (full), README ("Continuable Intelligence autonomously produces mathematical proofs"; "On each push, the Lean checked workflow builds new and changed Lean projects"; "reuses a successful check when the project sources, build configuration, toolchain and lock file match a verified project"), `invitation.html` + README names block, `logs/run-51438228280.log` ("Building 13 of 210 Lake projects; reusing 197 verified projects"), `jobs/51438228280.json` (group 1 cancelled).

**Application — segmented claims.**

| # | Claim (verbatim) | Location | Fallacy | Severity | Why |
|---|---|---|---|---|---|
| C1 | "Our GitHub workflow ↗ **builds every project**." | `about.html` | **Hasty generalization / overstatement** (informal, presumption) | WEAKENS | The workflow builds *new and changed* projects and reuses hash-verified results (README is explicit); at the pinned commit 197 of 210 were reused, not built, and one of the 13 selected groups was cancelled. The universal quantifier is not supported by the mechanism it describes. |
| C2 | "Continuable Intelligence **autonomously produces** mathematical proofs." | `README.md` | **Equivocation / claim-strength shift** against the site's "Our goal is **fully autonomous**… We are **building**…" | WEAKENS | Site = aspiration ("goal", "building"); README = achievement ("produces"). The same object is described at two different epistemic strengths in two official channels. |
| C3 | "**These results answer or advance questions posed in the work of** the mathematicians listed below" + 169 names | `README.md`; `invitation.html` index | **Latent *ad verecundiam*** (appeal to authority) *if* read as endorsement; the sentence itself asserts only citation, and the page carries the caveat "Names follow the printed credits" | MINOR | The inference "169 named mathematicians stand behind this" is available to a careless reader but is not asserted. Caveat present on the site; absent from the README paragraph. |
| C4 | "We aim to publish new results weekly" | `about.html`, README | Not a fallacy — a hedged intention | — | Correctly hedged ("aim to"). |
| C5 | "proof you can check in Lean" | `about.html`, `index.html` meta | Not a fallacy — an accurate modal | — | The claim is checkability; the reader's upgrade to "checked" is an inference, not a stated premise. Handled under framing (MS-CS2-11), not as a fallacy. |

**What survives.** The core argument — "here are 202 results, each with a guide, a research note, and Lean sources you can build and inspect yourself at a named commit" — is structurally sound and evidentially supported: 202/202 entries carry Lean declaration links, the commit is pinned and displayed, and `lake build` instructions are given per project. C1–C3 are local overstatements; none is fatal to the catalogue's central claim.

**Findings.** C1 and C2 are the two defects worth fixing; both are one-line edits. C3 is a latent risk controlled by an existing caveat that should be repeated in the README.

**Confidence:** High (verbatim texts on both sides of each comparison; mechanism confirmed by workflow log and job records).

**Inference/alternative caution.** A fallacy does not make the conclusion false: the Lean sources really are buildable, and 197 hash-identical projects really were verified at an ancestor commit. The defect is in the quantifier and the tense, not in the corpus.

**Next check.** None needed for C1/C2 (text + log are decisive). For C3, a reader study on whether the name index is read as endorsement.

---

### 5. `cognitive_security.propaganda_technique_classification`

**Applicability:** Applied (IPA seven + extended 18); classification result is near-zero, which is the finding.

**Evidence used.** Same corpus as methods 2–4, plus the README badge (`[![Lean checked](…badge.svg?branch=main)]`), the invitation's private/public dual CTA ("Write to us privately" / "Discuss publicly on GitHub"), and `robots.txt`.

**Application.**

| IPA / extended technique | Present? | Verbatim basis |
|---|---|---|
| Name-calling, loaded language | No | — |
| Glittering generalities | No (weak candidate: brand "SOTA RESEARCH" itself) | The wordmark asserts "state of the art" without expansion; it functions as a self-applied prestige label rather than a virtue-word appeal. Classification: **not** a glittering generality (no cause is being sold), but a **brand-level prestige claim** worth noting as a transfer substrate. |
| Transfer | **Weak / partial** | Badge "[Lean checked]" next to "SOTA PROJECT"; the "SOTA" wordmark; per-field colour taxonomy. Authority is borrowed from the Lean/formal-verification ecosystem and from academic citation format. Mechanism: symbolic transfer, not testimonial. |
| Testimonial | **No** | No person is quoted endorsing anything. The 169 names are cited authors, not endorsers (see method 1). |
| Plain folks | No | The voice is institutional, not populist. |
| Card stacking | **Weak** | The publication log shows only successful releases; the 21 Dec publish/withdraw pair is omitted (MS-CS2-06). This is selective presentation, but of *events*, not of evidence inside any result — no result's counter-evidence is suppressed as far as this audit can see. |
| Bandwagon | No | "202 results · 10 fields" is an inventory count, not a popularity appeal; no "join thousands". |
| Appeal to fear / prejudice, flag-waving, repetition, exaggeration, doubt, obfuscation, whataboutism, causal oversimplification, black-and-white, thought-terminating cliché, red herring, straw man | No | None found in site copy or README. |

**Technique mix interpretation (inference, labelled).** The content is designed to produce *confidence in a corpus* rather than *allegiance to a cause*: transfer (formal-verification prestige) + completeness framing + selective release history. There is no in-group/out-group construction and no emotional coercion, which is what separates this from propaganda in the IPA sense. Confidence in **technique identification**: medium-high (transfer and card stacking rest on real markers). Confidence in **intent attribution**: low — deliberately not attempted.

**Findings.** Two weak techniques present (transfer via Lean badge/brand; selective release presentation). Everything else absent. Overall propaganda classification: **low**, and the label "propaganda" is not defensible here; "prestige-adjacent scientific marketing" is the accurate description.

**Confidence:** Medium-high for identification; Low for any intent reading.

**Inference/alternative caution.** A "Lean checked" badge is standard practice in formal-mathematics projects (Mathlib, Lean projects, DeepMind's formal-papers site all display equivalent badges); its presence is not evidence of manipulative intent.

**Next check.** Compare badge semantics across 5 comparable Lean corpora to establish the base rate for "checked" badges; if universal, drop the transfer finding to informational.

---

### 6. `cognitive_security.attack_surface_of_belief_mapping`

**Applicability:** Applied (defensive; the map is a reader-protection tool, not a targeting document).

**Evidence used.** Site copy, README, `results.js` (`commit`, `lean`, `releases`), workflow/job records, `papers.js` (no per-result verification field), Lean tree counts, `robots.txt`.

**Application — beliefs a reader may form, scored on the four dimensions** (evidence thinness / emotional salience / identity anchoring / social-proof dependence; H=high, M=medium, L=low):

| # | Candidate reader belief | Thin | Emot. | Ident. | Soc.proof | Composite | Actual state of the evidence |
|---|---|---|---|---|---|---|---|
| B1 | "All 202 results are kernel-verified at the latest commit." | **H** | L | L | **H** | **High** | Site never says this ("check in Lean"); 197/210 Lake projects reused from an ancestor commit; the one group not reused at `fa9259a` (ExactGapFamilyTwo) was **cancelled**. Verification is per-project and incremental, not a corpus-wide certificate. |
| B2 | "169 named mathematicians endorse / are involved." | **H** | M | **H** | **H** | **High** | Names are cited question-posers; site caveat says "Names follow the printed credits… may refer to different people". No endorsement exists. |
| B3 | "This is peer-reviewed / published in journals." | **H** | L | L | M | **Medium-high** | No peer-review claim anywhere; no journal claim; artifacts are "research notes"/"guides". Silence, not falsehood — but silence plus academic citation formatting invites the inference. |
| B4 | "'SOTA' means the field's consensus state of the art." | M | L | M | M | **Medium** | The wordmark is a project name; no page expands it or claims priority over the literature. Results are framed as answers to *posed questions*, which is a narrower and honest claim. |
| B5 | "'Fully autonomous' means no humans in the loop." | **H** | L | L | L | **Medium** | Site says "goal"/"building"; commit history shows engineering repair work; invitation offers human "walk through the proof". Autonomy claim concerns research production, not the whole pipeline — but the boundary is unstated. |
| B6 | "Lean verification means the informal claim is faithfully formalized." | **H** | L | L | M | **Medium** | Lean certifies the formal statement only. Repo partly mitigates: per-project formalization notes map claims to declarations, and one README explicitly records a strict→non-strict restatement. The gap is disclosed per project, never at site level. |
| B7 | "The catalogue is complete for these 10 fields." | M | L | L | M | Low-medium | "Catalogue"/"collection" language plus 10-field taxonomy reads as coverage; no page claims completeness. |
| B8 | "Withdrawn results are gone / never existed." | M | L | L | L | Low | The withdrawal is real and visible in git, invisible on the site. |

**Manipulation vectors matched to high-exposure beliefs.** B1 → screenshot/social-post of the green "Lean checked" badge or of "builds every project", detached from the incremental-build caveat; B2 → a listicle-style claim that "169 mathematicians' problems were solved by an autonomous system"; B3 → citation managers ingesting the corpus as if peer-reviewed. All three vectors require **no adversary**: they are produced by ordinary reader shortcuts on true-but-partial text. That is the defining property of this attack surface — it is exploitable by *compression*, not by fabrication.

**Findings.** Two high-exposure beliefs (B1, B2), one medium-high (B3), three medium. The corpus is *not* epistemically fragile in its substance (the Lean sources and citations exist); it is fragile in its **summaries**, which is exactly where downstream audiences meet it.

**Confidence:** Medium (dimension scores are analyst judgments grounded in text, not measured audience beliefs).

**Inference/alternative caution.** Per anti-criteria, high emotional salience is not claimed anywhere here — none of these beliefs is identity-anchored in a tribal sense, so backfire risk from correction is low and simple, prominent disclosure should work.

**Next check.** Elicit actual reader beliefs (5–10 mathematicians/AI-evaluators shown the about page for 60 s, free recall) to test whether B1/B2 are formed in practice.

---

### 7. `cognitive_security.counter_messaging_strategy`

**Applicability:** Limited — no false narrative is circulating, so the correct output is *prebunking/reader-guidance design*, not debunking. Framework selected: **inoculation (pre-bunk) + technique disclosure**, with narrative replacement not applicable.

**Evidence used.** Methods 3–6 outputs; the absence of any third-party amplification (method 1); the site's own strongest assets (pinned revision, per-result declaration links, formalization notes).

**Application.** There is nothing to debunk and no spread curve to time against. What exists is a **compression risk**: downstream summaries (social posts, AI answer engines, citation managers) will restate the corpus more strongly than the source does. Because the false-sounding restatements are *derived from true text by omission*, debunking them would amplify them and would also fight the publisher's own copy. The appropriate architecture is therefore:

1. **Core truth to centre:** "Every result ships with its Lean sources, its source citation, and a pinned revision you can build yourself — verification is per result and per commit, and you perform it." (True, checkable, and stronger than the badge.)
2. **Technique to name (not the claim):** *incremental-verification ambiguity* — "a green build badge means the last changed projects built; it is not a corpus-wide certificate"; and *citation-index ambiguity* — "a name index records whose questions were answered, not who endorses the work".
3. **Messenger:** for mathematicians, the pinned commit and the per-result declaration links (self-verifying artifacts, no trust in a person needed); for journalists, a one-paragraph "how to read this catalogue" note placed on the site rather than in a press voice; for AI evaluators, machine-readable metadata (see method 12's indicator `M9`).
4. **Language to avoid:** do not repeat "fully autonomous AI solved 202 theorems" even to deny it; do not lead with "not peer reviewed" as a standalone negation (it primes the peer-review frame). Lead with what *is* true: checkable artifacts, cited questions, pinned revision.
5. **Amplification risk:** low today (no audience), which is precisely why prebunking is cheap now and expensive later. This is the method's timing guidance applied literally.

**Findings.** No counter-message is warranted against an adversary. A **reader-guidance block** (3–5 sentences, on `about.html` and at the top of the README) is the highest-value, lowest-risk intervention available, and it should be written by the publisher, not by a third party.

**Confidence:** Medium-high for the framework choice (grounded in the measured absence of amplification and the measured presence of compression-prone text); Low for any claim about future spread.

**Inference/alternative caution.** A publisher may reasonably decide that adding caveats weakens a marketing surface. The counter-argument from this method is that the caveats are already implicit in the artifacts (incremental builds, formalization notes), so stating them costs nothing that the artifacts do not already concede.

**Next check.** Draft the 3–5 sentence block and test it against B1/B2 recall with 5 readers (does it reduce the over-strong inference without reducing comprehension of the real claim?).

---

### 8. `cognitive_security.media_literacy_assessment`

**Applicability:** Applied to the *target's affordances for readers* (what the site makes easy or hard to verify), not to a measured population. Population scores are therefore "affordance-conditioned": how well a reader with standard habits would do.

**Evidence used.** `about.html` verification block (git clone + `git checkout --detach <sha>` + `lake build`), Lean tab with declaration links and permalink instructions ("press `y` on GitHub"), "Cite a result" block with BibTeX, `catalogue.html` filters, `papers.js` declaration links (202/202), `results.js` revision pin, `robots.txt`.

**Application — five dimensions.**

| Dimension | Affordance | Score | Note |
|---|---|---|---|
| Source evaluation | Site names the repo, the commit, the Lean version (4.33.1), Mathlib pinning, and the source paper per result | **Strong** | Unusually good; a reader *can* answer "who says so and on what basis". |
| Lateral reading | Site keeps the reader inside its own catalogue; external verification requires leaving to GitHub and to the cited arXiv/DOI | **Partial** | The path out exists (source links on 187/202, "GitHub" in nav) but the site's own frames (catalogue, autonomy) are self-reinforcing. |
| Verification triggering | Explicit "Verify a result in Lean" block with copy-paste commands lowers activation energy | **Strong** | Verification is triggered by design. |
| Emotional-override resistance | Almost no arousal content to override (0 urgency/fear/hype) | **Strong** | Structural advantage: nothing to bypass. |
| Platform fluency | No explanation of how the catalogue is generated, what "release" means, or that builds are incremental | **Weak** | This is the gap: the reader is not told the *mechanics* that would let them calibrate B1/B2. |

**Gaps and root causes.** (i) *Mechanics opacity* (platform/process fluency): root cause = **skill/information deficit on the publisher's side**, not the reader's — the information exists but is only in workflow logs. (ii) *Lateral-reading friction*: root cause = **friction barrier** (leaving the site for GitHub is a real step); fixable by linking each result's commit-pinned permalink directly. (iii) *Formalization-faithfulness literacy*: root cause = **skill deficit** in the general audience (most readers cannot judge statement faithfulness); fixable by the formalization notes being surfaced in the result page rather than only in the repo.

**Findings.** The site is a **high-affordance, low-explanation** artifact: it makes verification possible and makes calibration unlikely. The single highest-leverage literacy intervention is to surface, on the site, the two mechanics that currently live only in logs — incremental builds and per-project statement notes.

**Confidence:** Medium-high for the affordance ratings (direct inspection); Low for any claim about actual reader behaviour (no audience data).

**Inference/alternative caution.** A mathematically trained reader will often supply the missing calibration unprompted; the risk concentrates in non-specialist readers (journalists, AI evaluators), which is why method 10 segments them.

**Next check.** Instrument the "Verify a result in Lean" block (does anyone click?), and log outbound clicks to GitHub/arXiv — currently only consent-gated pageview analytics exist.

---

### 9. `cognitive_security.cognitive_attack_kill_chain`

**Applicability:** Limited — the method's purpose is to stage an *observed or prospective* campaign; here the honest result is "no campaign observed, but stage-by-stage defensive visibility is uneven". Stage completion is recorded as **unknown**, never as completed, where evidence is absent.

**Evidence used.** Methods 1–8; `workflow_runs.json`; `network.txt` (WHOIS/DNS); `robots.txt`; site data; absence of issues/PRs.

**Application — stage map against observed evidence.**

| Stage | Evidence of activity | Assessment | Confidence |
|---|---|---|---|
| Reconnaissance (actor studies audience/beliefs) | None. No audience exists to study; no targeting artifacts. | **No evidence** | Medium-high |
| Weaponization (content/persona/narrative built) | None beyond the publisher's own marketing copy, which is not adversary content. | **No evidence** | Medium-high |
| Delivery (channels, vectors) | Publisher-controlled channels only: site, GitHub, robots.txt-allowed AI *search* crawlers. No third-party delivery observed in one search. | **Publisher delivery only** | High |
| Exploitation (belief shift, action) | Unobservable: no analytics access, no citation data, no social metrics. Reader-shortcut exploitation (B1/B2) is *plausible* but unmeasured. | **Unknown** | Low |
| Installation (persistent narrative/persona embedded) | Not observable. The corpus itself is a durable artifact that could be cited for years. | **Unknown** | Low |
| Command & control (ongoing steering) | N/A — no actor identified. | **N/A** | — |
| Persistence (durable effect) | Not observable at snapshot age of 22 days. | **Unknown** | Low |

**Defensive visibility gaps (the real output).** The defender's blind spots are structural, not adversarial: (a) no citation monitoring (who cites which slug); (b) no per-result verification status exposed (so a future stale or withdrawn result cannot be flagged to readers); (c) no correction channel with any traffic (0 issues) — the offered C2C surface is empty; (d) no analytics on outbound verification clicks, so "did anyone check?" is unanswerable; (e) `robots.txt` invites AI search crawlers to cite the corpus while providing no machine-readable verification metadata — the most likely future "delivery" vector is an AI answer engine restating a result, and there is no structured signal to constrain that restatement.

**Findings.** No campaign; no completed adversary stage. The exploitable pathway, if one ever opens, is **AI-mediated restatement of an unqualified summary**, which sits between delivery and exploitation and is currently unmonitored. Because earlier stages are cheaper to disrupt, the cheap intervention now is publisher-side metadata and disclosure, not monitoring.

**Confidence:** Medium (stage assignments rest on absence of evidence plus a 22-day-old, zero-audience artifact).

**Inference/alternative caution.** "No evidence" is not "no risk": a 22-day-old site with no audience has had no opportunity to be targeted, and the corpus (202 results, 4,232 Lean files) is a durable asset whose citation life will exceed this snapshot. The kill-chain read should be re-run at 6 and 12 months.

**Next check.** Set up (i) a citation watch on 20 distinctive titles, (ii) a `results.js` diff watch for slug/content drift, (iii) a search alert on the brand.

---

### 10. `cognitive_security.audience_vulnerability_segmentation`

**Applicability:** Applied as a *model* (no audience data). Segments are defined by processing style and information environment, not demographics, per the method's discipline. All segment sizes are unknown; ratings are per-vector susceptibility, not "vulnerability" as a trait.

**Evidence used.** Corpus and affordances (methods 3, 6, 8); `robots.txt` AI-crawler policy; the corpus's citation format (BibTeX, permalinks); the absence of a licence and of named authorship.

**Application — segments × vectors** (H/M/L; vectors: **V1** over-strong verification inference, **V2** name-index-as-endorsement, **V3** peer-review inference, **V4** AI-mediated restatement):

| Segment | Processing style / environment | V1 | V2 | V3 | V4 | Priority |
|---|---|---|---|---|---|---|
| **S1 Mathematicians in the cited fields** | High elaboration; will read the Lean; can judge faithfulness | L | **L** (they know their own question; may even be flattered into over-crediting) | L | M | Low — but note: they are the *only* segment that can detect a mis-formalization, so their non-engagement is a systemic loss |
| **S2 Mathematicians outside the fields** | High elaboration, low domain ability to check | M | M | M | M | Medium |
| **S3 Journalists / science communicators** | Deadline pressure, low formalism literacy, high reach | **H** | **H** | **H** | **H** | **Highest** |
| **S4 AI evaluators / benchmark builders / citation managers** | Automated ingestion, no human gate, high leverage on downstream claims | **H** | M | **H** | **H** | **Highest** |
| **S5 Students / general public** | Low formalism literacy, prestige-sensitive | M | **H** | **H** | M | Medium-high |
| **S6 Skeptics / AI-capability debunkers** | Motivated to find overclaim; may over-correct into "fraud" claims | M | M | M | M | Medium (backfire risk runs the other way: they may assert intent that the evidence does not support) |

**Matched interventions.** S3: a "how to read this catalogue" paragraph plus explicit "not peer reviewed; verification is per result" line. S4: machine-readable metadata (verification status per result, statement-faithfulness note, licence, canonical citation). S5: keep the current checkability language and add one sentence on what Lean does and does not certify. S6: publish the withdrawal log so the correction record is available and intent claims stay unsupported. S1: the invitation flow is already the right instrument; adding the formalization notes to the result page would let them audit.

**Findings.** The two highest-priority segments (S3, S4) are exactly the ones with **no verification habit and high amplification leverage** — and both are reachable only through text the publisher controls (site copy, metadata), not through any campaign. S1, the only segment capable of genuine checking, currently has no reason to engage (0 issues).

**Confidence:** Medium (segmentation logic is theory-grounded; sizes and actual susceptibilities unmeasured).

**Inference/alternative caution.** Per anti-criteria, no segment is labelled permanently vulnerable, and no demographic proxy is used. S3/S4 ratings assume standard professional constraints (deadline, automation), which are environmental, not personal.

**Next check.** A 6-person elicitation (2 journalists, 2 AI-evaluator engineers, 2 outside-field mathematicians) reading the about page and the top of the README, scored on whether they form B1/B2/B3.

---

### 11. `cognitive_security.information_laundering_tracing`

**Applicability:** Applied with a negative primary result and one genuine provenance chain. The method's core question — did a caveated claim get republished with caveats stripped into a higher-credibility tier — has a **partial yes** in the release-history layer, and a **no** in the citation layer.

**Evidence used.** `commits.json`; source-clone git history (`git log`, `git show --name-status` for `e18ec6c` and `fa9259a`); `results.js` (`releases` array; 202 records; 169 authors); `papers.js` (no withdrawn slug present); README and site publication logs; `network.txt` (WHOIS creation date 2026-12-23T18:46:42Z; TXT `hosting-site=sotaresearch-org`); `robots.txt`.

**Application — canonical claim and chain.**

*Claim canonicalized:* "This corpus contains N new mathematical results, each with a Lean-checked proof, published on a stated cadence."

*Chain, node by node (tier 1 = origin artifact; tier 5 = mainstream/institutional):*

| # | Node | Date | Tier | Caveat status |
|---|---|---|---|---|
| N1 | Commit `b520eda` "Publish 21 December 2026: 13 new result(s), 197 in the collection" | 2026-12-21T21:56Z | 1 (origin) | No caveat; a claim of 197 |
| N2 | Lean run #8 for `b520eda` — **cancelled** | 2026-12-21T21:56Z | 1 | Verification for the 13 new results never completed at that commit |
| N3 | Commit `e18ec6c` "**Withdraw the publication of 21 December 2026: 13 results, 184 in the collection**" — deletes 13 problem directories | 2026-12-22T03:32Z | 1 (origin correction) | Correction recorded, with the count reconciled (197 − 13 = 184) |
| N4 | Lean run #11 for `e18ec6c` — **success** | 2026-12-22T03:34Z | 1 | The *post-withdrawal* state is the last fully successful verification |
| N5 | Commits `00d8007` (+10) and `fa9259a` (+8 consolidated) → 202 | 2026-12-23T20:28Z / 21:05Z | 1 | 5 of the 8 consolidated dirs **reuse the exact slugs** of withdrawn results (borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, ppt-squared-four-cptp-bridge) |
| N6 | README publication log: 45/50/89/18 = 202 — **no row for 21 Dec** | current | 2 (project front door) | Caveat/event **stripped**: the withdrawal is not mentioned |
| N7 | Site `about.html` publication log: "+45 / +50 / +89 / +18 … 202 results · 10 fields" | current | 3 (public site) | Event **stripped** again; site data contains **zero** withdrawn slugs (no stale serving) |
| N8 | `sotaresearch.org` domain registered | 2026-12-23T18:46Z | 3 | Publication history (from 27 Nov) predates the domain by ~4 weeks |
| N9 | `robots.txt` explicitly invites AI search crawlers to "find and cite the research" | current | 3 | No machine-readable verification status or correction record to constrain the citation |
| N10 | Third-party coverage | — | 4–5 | **None found** (one search). The chain stops at the publisher. |

**Assessment.** This is **not** laundering in the method's sense: there is no tier escalation (no Tier-4/5 node exists), no borrowed authority ("experts say"), and no evidence of coordination — the chain is entirely first-party and terminates at the origin. The correction at N3 is *present in the record* and arithmetically honest. What is missing is **correction visibility at the reader tier**: N6 and N7 present a four-row success log while the git history contains a five-event history. The signature the method looks for — *caveat removal at a tier boundary* — is present in a weak form: the 21 Dec event is dropped as the claim moves from commit (Tier 1) to README (Tier 2) to site (Tier 3).

Secondary provenance observations, all benign-but-material: (a) the `.org` domain is 2 days old while the corpus is 22 days old — consistent with migration from Firebase Hosting (`TXT hosting-site=sotaresearch-org`; README still links `sotaresearch-org.web.app`), so the domain age should not be read as a shell signal without checking the web.app history; (b) slug reuse (N5) means a citation to `problems/borcea-one-variance-degree-four/` before and after 22 Dec may resolve to different content — a citation-integrity hazard independent of intent; (c) source attribution is real: 187/202 READMEs carry a URL, 3 carry full bibliographic references without URL, 12 cite non-arXiv/DOI URLs (personal pages, GitHub) which are link-rot exposed; 169 author entries each map to a labelled source (`"EXACT query complexity · Conjecture 1" → arxiv.org/abs/1608.02374v2`), which is unusually precise provenance.

**Findings.** No deliberate laundering; **no tier escalation**. The material defects are (i) correction invisibility at reader tier (MS-CS2-06), (ii) slug reuse without a redirect/notice (MS-CS2-06b), (iii) domain-vs-history age mismatch that requires the web.app history to resolve (MS-CS2-13, informational), (iv) AI-citation channel opened without machine-readable correction metadata (MS-CS2-15).

**Confidence:** High for the chain and the withdrawal facts (git `--name-status` is decisive); Medium for the "no laundering" verdict (bounded by one search and no archive.org pass).

**Inference/alternative caution.** Omitting a withdrawn release from a public log is a normal editorial choice (logs describe current state); the method's own anti-criteria warn against inferring coordination from a clean chain. The defensible statement is: *the correction exists in the record and is not surfaced where readers look* — not "the correction was hidden".

**Next check.** Archive.org the site and README at 22 Dec to see whether the 21 Dec release was ever displayed publicly (if it never appeared, the omission is not a removal); diff `results.js` across snapshots for slug/content drift; query GitHub code search for external citations of withdrawn slugs.

---

### 12. `cognitive_security.resilience_metrics_design`

**Applicability:** Applied — this is the deliverable's constructive payload. Ecosystem defined as: a small, single-publisher mathematical corpus with a formal-verification surface, reachable by human readers and AI crawlers. Decision cadence assumed **monthly** with a **crisis trigger** (a result retracted, a slug changed, or a media/AI citation that overstates).

**Evidence used.** All of the above; measured baselines are given per indicator so the metric set is immediately operable rather than aspirational.

**Application — indicator schema (Tier 1 = every cycle; Tier 2 = quarterly deep-dive; Tier 3 = aspirational).**

| ID | Dimension | Indicator | Type | Baseline measured here | Alert threshold (bright line) | Gaming risk |
|---|---|---|---|---|---|---|
| M1 | Citation integrity | Share of catalogue entries with a resolvable source URL | Leading | **187/202 = 92.6%** (3 bibliographic-only, 12 non-arXiv/DOI) | <90% or any entry with no source | Low (hard to fake a resolvable DOI/arXiv id that matches the claim) |
| M2 | Citation integrity | Slug stability: entries whose path changed content since first publication | Leading | **5 known reused slugs** (consolidated studies) | Any slug reuse without a redirect + changelog note | Medium (publisher controls it) |
| M3 | Correction visibility | Withdrawn/retracted results surfaced in the reader-facing log within one cycle | Leading | **0 of 1** (the 21 Dec withdrawal is absent from site and README logs) | Any withdrawal not listed | Medium |
| M4 | Verification coverage | Share of Lake roots with a completed successful build at the published commit | Leading | **209/210** at `fa9259a` (197 reused-by-hash + 12 built; `ExactGapFamilyTwo` cancelled) | <100% while the site says "builds every project" | Low |
| M5 | Verification depth | Independent kernel re-check beyond `lake build` (lean4checker/nanoda) | Leading | **0** (`nanoda: false`, `leanchecker: false`, `lean4checker: false`) | n/a (improvement target) | Low |
| M6 | Verification hygiene | `sorry` / `axiom` declarations in the corpus | Lagging | **0 / 0** in 4,232 files; `native_decide` in **1/202** problems | >0 `sorry` in a published result | Low |
| M7 | Statement faithfulness | Share of results with a formalization note mapping informal→formal claims | Leading | **202/202** have Lean declaration links; formalization notes exist per project (not counted per result — see gap) | Any result with declarations but no faithfulness note | Medium |
| M8 | Durability | Immutable release artifacts (tags/GitHub Releases) | Leading | **0 tags, 0 releases**; only commit SHAs (site displays one — partial mitigation) | Any cited commit unreachable | Low |
| M9 | Machine readability | Structured per-result verification status + canonical citation in site data | Leading | **Absent** (`papers.js` has no `verified` field; 1 prose occurrence) | n/a (improvement target) | Low |
| M10 | Identity/contact | Named human or institutional owner; licence; reachable public channel | Leading | **None/None/empty** (no licence, no named author, form-only contact, 0 issues) | Any 90-day window with no public response channel | Low |
| M11 | Disclosure | Explicit "not peer reviewed" + AI-involvement/authorship statement | Leading | **Absent** (a comparable project states both — see method 11) | n/a | Medium (a publisher could add the words without changing practice — mitigate by requiring the statement to name what is machine-generated) |
| M12 | Narrative elasticity | Time for a compressed restatement to appear in a citing channel after a release | Lagging | **No citing channel observed** (0 citations found) | Any restatement that overstates verification | Low |
| M13 | Trust calibration | Reader recall of the correct claim after exposure (B1/B2/B3 probes) | Lagging | **Unmeasured** | >30% forming B1 or B2 | Medium (small-sample noise) |

**Measurement protocol.** Monthly: `git ls-tree` + `results.js` parse for M1/M2/M4/M7/M8/M9 (all derivable from the repo and one site fetch, no platform API). Per release: M3 (diff the log against `git log --name-status`), M4/M5/M6 (parse the run's job conclusions and `grep` the Lean tree). Quarterly: M13 (6–10 reader elicitation), M10 (contact-channel liveness — post a test issue and time the response). Crisis trigger: any M2/M3/M4 breach requires a published correction note within 7 days, not just a dashboard update.

**Normalization and validity.** All indicators are ratios against the corpus size at the same commit, so they are comparable across releases. The three lagging indicators (M6, M12, M13) cannot substitute for the leading set: M6 confirms a proof gap only after publication, M13 only after readers have been exposed. M9 and M11 are the only indicators a publisher can satisfy by *writing words* without changing behaviour — they are retained because they are the ones that constrain AI-mediated restatement, and they are paired with M4/M7 (behavioural) to prevent pure-compliance scoring. No absolute thresholds are set except the bright lines above, all of which are either 0/1 events or 100%-coverage claims the publisher has already made in public ("builds every project").

**Findings.** Baseline resilience: strong on verification hygiene (M4/M5/M6/M7), weak on durability and identity (M8/M9/M10/M11), and **failing on correction visibility (M3 = 0 of 1)**. The metric set is deliberately small (13 indicators, 9 leading) and entirely computable from public artifacts — no platform API, no survey fieldwork except M13.

**Confidence:** High for the baselines (each is measured in this audit and reproducible from the listed files); Medium for threshold choices (set against a single-corpus baseline, no peer-corpus comparison yet).

**Inference/alternative caution.** Baselines are a single snapshot of a 22-day-old corpus; the "gaming risk" column is analytic, not observed. M13 in particular is a design, not a measurement.

**Next check.** Run the monthly protocol once (it takes one script over the repo + one site fetch) to confirm the indicators are stable and cheap; recruit a peer corpus (e.g. an independent Lean-formalization project) to set comparative thresholds for M1/M3/M4.

---

## Findings table

| ID | Finding | Severity | Confidence | method_ids | evidence_refs |
|---|---|---|---|---|---|
| **MS-CS2-01** | Site asserts "Our GitHub workflow builds **every** project"; the workflow builds new/changed projects and reuses hash-verified results (197 of 210 at the pinned commit), and one selected group was cancelled. Universal quantifier unsupported by the described mechanism. | medium | high | logical_fallacy_detection; framing_and_priming_analysis; media_literacy_assessment; resilience_metrics_design | `sources/site/about.html` (Verify block); `sources/github/logs/run-51438228280.log` "Building 13 of 210… reusing 197"; `sources/github/workflow_file_lean.yml`; `README.md` "builds new and changed Lean projects" |
| **MS-CS2-02** | At the published commit `fa9259a`, verification is incomplete for one Lake root: run 51438228280's group 1 (`problems/exact-query-all-gaps/lean/ExactGapFamilyTwo`) was cancelled after ~5h50m; the run concluded `cancelled`. 209/210 roots covered (197 reused + 12 built). | medium | high | resilience_metrics_design; attack_surface_of_belief_mapping; cognitive_attack_kill_chain | `sources/github/jobs/51438228280.json` (group 1 `cancelled`, 2026-12-24T08:28:57Z); `sources/github/workflow_runs.json` run 15 `cancelled` |
| **MS-CS2-03** | Claim-strength mismatch between official channels: site = "Our goal is fully autonomous… We are building" (aspiration); README = "Continuable Intelligence **autonomously produces** mathematical proofs" (achievement). | low-medium | high | framing_and_priming_analysis; logical_fallacy_detection; attack_surface_of_belief_mapping | `sources/site/about.html`; `README.md` intro; `sources/site/index.html` og:title "Autonomous mathematical research" |
| **MS-CS2-04** | The 169-name index could be misread as endorsement, but the site carries an explicit provenance caveat ("Names follow the printed credits. The same initials and surname may refer to different people"); the README names paragraph lacks that caveat. Residual misreading risk, no endorsement asserted. | low | high | astroturfing_detection; logical_fallacy_detection; attack_surface_of_belief_mapping | `sources/site/invitation.html` (index header + caveat, 169 `#author=` links); `README.md` "To the authors of the questions"; `sources/site/assets/results.js` (169 `authors`) |
| **MS-CS2-05** | No astroturfing or amplification: one contributor account, 15 commits, 0 stars/forks/watchers/subscribers, 0 issues, 0 PRs, 0 discussions, one unprotected branch; one web search found no third-party coverage. | info | medium-high | astroturfing_detection; propaganda_technique_classification | `sources/github/{contributors,repo,issues,pulls,branches,commits}.json`; web search 2026-12-24 |
| **MS-CS2-06** | The 21 Dec 2026 release (13 results, 197) was published and withdrawn within ~6h (`e18ec6c`), but neither the site log nor the README log records it; both show only 45/50/89/18 = 202. Correction is visible in git history only. | **high** | high | information_laundering_tracing; resilience_metrics_design; media_literacy_assessment; framing_and_priming_analysis | `sources/github/commits.json` (`b520eda`, `e18ec6c`); source clone `git show --name-status e18ec6c` (13 dirs deleted); `sources/site/about.html` log; `README.md` log table |
| **MS-CS2-06b** | Five withdrawn result slugs were reused verbatim for "consolidated studies" at `fa9259a` (borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, ppt-squared-four-cptp-bridge), so a citation to that path may resolve to different content across time; no redirect or changelog note exists. | medium | high | information_laundering_tracing; resilience_metrics_design | source clone `git show --name-status e18ec6c` vs `fa9259a`; `sources/github/commits.json` `fa9259a` "eight consolidated studies" |
| **MS-CS2-07** | No git tags and no GitHub Releases (`tags.json` = `[]`, `releases.json` = `[]`); release identity is commit-only. Partially mitigated: the site displays the exact catalogue revision and instructs readers to cite the checked commit. | medium | high | resilience_metrics_design; information_laundering_tracing | `sources/github/tags.json`; `sources/github/releases.json`; `sources/site/about.html` "Catalogue revision fa9259a…"; `README.md` "Citing a result" |
| **MS-CS2-08** | Identity and durability are thin: no licence (`license: null`), no named human author or institution (commits authored as "SOTA PROJECT"), contact via web form only, and the offered public channel is empty (0 issues despite "Open an issue… to reach us" and "Discuss publicly on GitHub"). | medium | high | resilience_metrics_design; counter_messaging_strategy; media_literacy_assessment | `sources/github/repo.json` (`license: null`); `sources/site/contact.html`; `sources/site/invitation.html`; `sources/github/issues.json` (0) |
| **MS-CS2-09** | No disclosure that results are not peer reviewed and no AI-involvement/authorship statement, on site or README; a comparable independent Lean-formalization project states both explicitly. Absence, not falsehood. | medium | high | media_literacy_assessment; counter_messaging_strategy; attack_surface_of_belief_mapping | `sources/site/*.html` (no such statement; 0 hits for "peer review"); `README.md`; comparative: `github.com/0thernes/0thernes-research-archive/blob/main/RESULTS.md` ("None of these results has been peer reviewed… produced with disclosed AI assistance") |
| **MS-CS2-10** | No emotional manipulation: 0 urgency/scarcity, 0 fear/threat, 0 hype superlatives across five pages and README; the only affective device is evidence-tracking recognition/belonging in the invitation (5 warmth tokens). | info | high | emotional_manipulation_analysis; propaganda_technique_classification | `sources/site/{index,about,catalogue,invitation,contact}.html`; `README.md`; lexicon scan (six families) |
| **MS-CS2-11** | "Proof you can check in Lean" is accurate but compression-prone: the site never claims per-result kernel verification (no `verified` field in `papers.js`), yet the README badge "Lean checked" and the phrase invite the inference "checked at the latest commit". | medium | high | framing_and_priming_analysis; media_literacy_assessment; attack_surface_of_belief_mapping; propaganda_technique_classification | `sources/site/about.html`; `sources/site/index.html` meta; `README.md` badge; `sources/site/assets/papers.js` (1 prose "verified", no field) |
| **MS-CS2-12** | Statement-faithfulness gap is undisclosed at site level: Lean certifies the formal statement, not its fidelity to the informal claim. Repo partially mitigates with per-project formalization notes, and one README records a strict→non-strict restatement; nothing on the site explains this. | medium | medium | media_literacy_assessment; attack_surface_of_belief_mapping; framing_and_priming_analysis | `README.md` "Verify a result" (formalization notes sentence); `problems/dual-mean-value-two-critical/README.md` (non-strict restatement); `sources/site/about.html` (no faithfulness statement) |
| **MS-CS2-13** | Provenance-age mismatch: `sotaresearch.org` was created 2026-12-23T18:46Z, ~2 days before the snapshot and ~4 weeks after the first publication (27 Nov); benign migration explanation is supported (TXT `hosting-site=sotaresearch-org`, README links `sotaresearch-org.web.app`). Informational, not a shell signal on this evidence. | info | medium | information_laundering_tracing; astroturfing_detection | `sources/site/network.txt` (WHOIS creation date, TXT record); `README.md` web.app link; `sources/github/commits.json` (first commit 2026-12-02) |
| **MS-CS2-14** | Citation provenance is strong but uneven: 187/202 READMEs carry a URL (166 arXiv, 32 DOI, overlap), 3 carry full bibliographic references without URL, 12 cite non-arXiv/DOI URLs (personal pages) exposed to link rot; 169 author entries each map to a labelled source URL. | low | high | information_laundering_tracing; resilience_metrics_design | `problems/*/README.md` scan (187/3/12); `sources/site/assets/papers.js` `evidence` map |
| **MS-CS2-15** | `robots.txt` blocks AI training crawlers but explicitly invites AI search crawlers "to find and cite the research", opening an AI-mediated citation pathway while providing no machine-readable verification status or correction record to constrain restatement. | low-medium | high | media_literacy_assessment; resilience_metrics_design; cognitive_attack_kill_chain | `sources/site/robots.txt`; `sources/site/assets/papers.js` (no verification field); `sources/site/assets/results.js` (no status field) |
| **MS-CS2-16** | No cognitive-attack kill chain is observable: no reconnaissance, weaponization or third-party delivery evidence; exploitation/installation/persistence are **unknown**, not negative, because no citation or traffic instrumentation exists. Defensive visibility gaps are structural (no citation watch, no per-result status, empty correction channel). | info | medium | cognitive_attack_kill_chain | Methods 1–8; `sources/github/workflow_runs.json`; `sources/site/robots.txt`; `sources/github/issues.json` (0) |
| **MS-CS2-17** | Audience segmentation ranks journalists/communicators (S3) and AI evaluators/citation managers (S4) as highest-exposure — high amplification leverage, low verification habit — while the only segment able to check (S1, cited mathematicians) has no engagement channel in use. | medium | medium | audience_vulnerability_segmentation | Methods 3, 6, 8; `sources/site/robots.txt`; `sources/github/issues.json` (0); `sources/site/invitation.html` |
| **MS-CS2-18** | Resilience baseline is strong on verification hygiene and weak on durability/identity, and failing on correction visibility: M1 92.6%, M2 5 reused slugs, M3 0/1 withdrawals surfaced, M4 209/210 roots, M5 no independent re-check, M6 0 sorry/0 axiom, M7 202/202 declaration links, M8 0 tags/releases, M9/M10/M11 absent. | info | high (baselines) / medium (thresholds) | resilience_metrics_design | All of the above; indicator table §12 |

**Severity distribution (19 findings):** 1 high (MS-CS2-06), 9 medium (MS-CS2-01, 02, 06b, 07, 08, 09, 11, 12, 17), 2 low-medium (MS-CS2-03, 15), 2 low (MS-CS2-04, 14), 5 informational (MS-CS2-05, 10, 13, 16, 18). **No critical finding.** Nothing in the evidence supports an accusation of deliberate deception; the pattern is consistent with a small, fast-moving, single-maintainer project whose public copy runs slightly ahead of its mechanisms and whose correction history lives only in git.

---

## Highest-value interventions (publisher-side, in order)

1. **Add the 21 Dec row to the publication log** on site and README, with the withdrawal and the 197→184→202 arithmetic (fixes MS-CS2-06; one table row).
2. **Add a slug-redirect/changelog note** for the five reused slugs (fixes MS-CS2-06b).
3. **Soften "builds every project" to "builds every changed project, reusing verified builds"** (fixes MS-CS2-01; one clause).
4. **Tag the four releases** so citations have immutable targets (fixes MS-CS2-07).
5. **Add a licence and a named owner/contact** (fixes MS-CS2-08).
6. **Add one disclosure paragraph** — not peer reviewed; what Lean certifies and does not; how much is machine-generated — placed *after* the checkability claim, never as a standalone negation (fixes MS-CS2-09, MS-CS2-12, mitigates MS-CS2-11).
7. **Expose per-result verification status in `papers.js`** (fixes MS-CS2-09's machine-readable half and MS-CS2-15).

None of these requires a counter-messaging campaign, and none is urgent in the sense of an active influence operation. They are cheap durability fixes to a corpus that is, on the evidence assembled here, unusually well-instrumented for verification and unusually poorly instrumented for correction.

---

## Method applicability summary

| # | Method | Applicability | Primary result | Confidence |
|---|---|---|---|---|
| 13 | astroturfing_detection | Applied (limited: no social surface) | No astroturfing; single account, zero engagement; name index is cited-authors with an explicit caveat | high |
| 14 | emotional_manipulation_analysis | Applied | No affective levers (0 urgency/fear/hype); only evidence-tracking recognition | high |
| 15 | framing_and_priming_analysis | Applied (most productive) | Autonomy + catalogue-completeness + checkability frames; checkability→checked upgrade is the key risk | high (frames) / medium (effects) |
| 16 | logical_fallacy_detection | Applied | Two real defects ("builds every project"; autonomy tense shift), one latent appeal-to-authority risk | high |
| 17 | propaganda_technique_classification | Applied | Only weak transfer (Lean badge/brand) and weak card stacking (release log); "propaganda" not defensible | medium-high |
| 18 | attack_surface_of_belief_mapping | Applied | Two high-exposure beliefs (all-verified; names-as-endorsement), exploitable by compression not fabrication | medium |
| 19 | counter_messaging_strategy | Limited (no falsehood circulating) | Pre-bunk/reader-guidance design; 3–5 sentence block on site + README | medium-high |
| 20 | media_literacy_assessment | Applied to affordances | High-affordance, low-explanation artifact; mechanics opacity is the gap | medium-high |
| 21 | cognitive_attack_kill_chain | Limited | No campaign; stages 4–7 unknown, not negative; visibility gaps structural | medium |
| 22 | audience_vulnerability_segmentation | Applied (model only) | S3 journalists and S4 AI evaluators highest exposure; S1 unable to engage | medium |
| 23 | information_laundering_tracing | Applied (negative primary) | No tier escalation; weak caveat-stripping at reader tier (withdrawal omitted); 5 reused slugs | high (chain) / medium (verdict) |
| 24 | resilience_metrics_design | Applied (constructive) | 13 indicators with measured baselines; M3 fails at 0/1 | high (baselines) |

**Machine-readable mirror:** `method-reports/cogsec-02-techniques-and-resilience.json`.
