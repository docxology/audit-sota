# RT Site / OSINT integrity — adversarial re-verification

**Part:** `rt-site-osint` · **Sources:** `site-entity` (16), `method:osint-integrity` (22) · **Checked:** 38/38
**Target:** `sotaresearch.org` and `github.com/continuable-intelligence/continuable-intelligence-mathematical-results` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`
**Fresh clone:** `/Volumes/GitVault/Local/tmp/sota-live` (HEAD/tree `ad6a2adb53f24cebe37bbd030cd6cf1b0f4bd622`, clean, 15 commits)
**Red-team probe date:** 2026-12-25 ~02:20 UTC

## BLUF

- **The central trust-signal findings are confirmed.** The live “Lean checked” badge is failing, there is no green CI run at the published revision, the 202-result catalogue is not attested by a current green build, and one Lake project (`ExactGapFamilyTwo`) has no completed public CI build. The “independent audit” wording is present in 194/202 rendered guides, with only 45 carrying the detailed SHA-256/axiom footnote and 8 lacking “independent audit”; no audit artifacts or workflow checks exist. The “fully autonomous” claim remains unverified.
- **Most structural, identity, privacy and metadata facts reproduce exactly.** Live pages match `sources/site` hashes; domain creation, TLS dates, repo metadata, account id/name/username, 202 records/guides/notes, 210 Lean roots, 1,267 declarations, 169 names/368 refs (132 distinct records), 0 dangling refs, missing generator and privacy/security gaps all re-derived.
- **Seven findings need correction (mostly wording/counts), and six are exact duplicates of site findings.** No finding is refuted. Several severity fields were inconsistent between duplicate/overlapping sources; three were lowered (169-author index, fixed note timestamps, peer-review/citation signals) and one method-report duplicate was raised to match its canonical high-severity autonomy finding.
- **Bottom line unchanged:** treat the corpus as checkable formal artifacts, not as an all-green or peer-reviewed attestation. The main unresolved claims are the private audit, autonomy/human oversight, the unbuilt ExactGapFamilyTwo project, and the incomplete publication chronology.

## Top errors / corrections

1. **SE-11 year error (RT-SITE-OSINT-01).** Evidence said 45 note PDFs had `Thu Nov 26 16:xx 2025`. Actual `pdfinfo`: all 45 are `Thu Nov 26 16:00:00 2026 PST`; 139 notes are `2025-11-24 08:00 PST`; 18 notes vary Dec 22–23 2026; 6 guides share the 2025-11-24 placeholder. Low severity and anomaly conclusion unchanged.
2. **SE-08 “no public artifact for first two dates” (RT-SITE-OSINT-02).** Commit `99d5fe0f` (“Publish 50 new results”) is `2026-12-04T17:06:13-08:00` / `2026-12-05T01:06:13Z`, so the 4 Dec release *does* have a public commit on 4 Dec Pacific (5 Dec UTC). Only 27 Nov lacks a pre-repo public artifact. The withdrawal commit `e18ec6c6` is 21 Dec 19:32 PST / 22 Dec 03:32 UTC; the finding mixed local release labels with UTC commit dates.
3. **OS-01 age overstatement (RT-SITE-OSINT-03).** Domain `2026-12-23T18:46:42Z`, TLS notBefore `2026-12-24T01:08:50Z`; at capture/re-probe this is ~31 h and ~25 h (1.1–1.3 days), not a full 2 days. The domain still cannot corroborate pre-23-Dec dates.
4. **SE-01/OS-04 last-green-run nuance (RT-SITE-OSINT-04).** Run `50964215943` at `e18ec6c` has conclusion success but built zero projects (`scope: 13 project(s) changed`, count=0, build skipped). The last substantive successful build was run `50927171072` on `e7d8a14` at 197 results (the 13 later-withdrawn studies). Neither covers the 18 newest results; the conclusion is strengthened.
5. **Severity inconsistencies (RT-SITE-OSINT-05).** Same/overlapping claims were rated differently: autonomy high (`SE-03`) vs medium (`OS-18`); 169-author index medium (`SE-09`) vs low (`OS-20`); fixed note-PDF timestamps medium (`OS-03`) vs low (`SE-11`). Harmonized: autonomy high, 169-author index low, fixed timestamps low.
6. **Two severity inflations (RT-SITE-OSINT-06).** `SE-10` (medium→low): live meta/BibTeX/JSON-LD make no venue/DOI/peer-review claim; `@misc` and `ScholarlyArticle` are standard for preprints/notes. `OS-13` (medium→low): citing 2026 preprints in a Dec 2026 project is expected; recency is a caveat, not a demonstrated defect.
7. **Positive-control count (RT-SITE-OSINT-07).** Prior report prose says 24 lakefiles use the `v4.33.1` tag alias; actual count is **25/210** manifests (`185` exact rev + `25` tag alias), all resolving to Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`. The all-pins-match finding holds.

## Non-CONFIRMED claims

| ID | Verdict | Severity | Correction / canonical |
|---|---|---|---|
| SE-08 | CORRECTED | medium → medium | Only 27 Nov lacks pre-repo artifact; 4 Dec commit `99d5fe0` is public on 4 Dec Pacific (5 Dec UTC); withdrawal `e18ec6c` is 21 Dec Pacific / 22 Dec UTC; 21 Dec row still omitted from site/README log. |
| SE-09 | CORRECTED | medium → low | 169 names; 368 refs map to **132 distinct records**, 368 URLs, 169/169 evidence URLs; sampled arXiv matches hold; no endorsement/removal notice. Low because public authors/standard scholarly credit. |
| SE-10 | CORRECTED | medium → low | Site says “paper”/Paper PDF and uses `@misc` + `ScholarlyArticle`; no venue/journal/DOI/peer-review claim. Risk of over-citation is mild. |
| SE-11 | CORRECTED | low → low | 45 notes are 2026-11-26 16:00 PST (not 2025); other counts (139/6/18 placeholder/epoch/varied; 0 sitemap lastmod; 0 SHA-256; 15 unsigned) confirmed. |
| OS-01 | CORRECTED | medium → medium | Domain ~31 h and TLS ~25 h old at capture (not 2 days); still cannot corroborate pre-23-Dec dates. |
| OS-03 | CORRECTED | medium → low | Note PDF CreationDate fixed/placeholder for 184/202 (139+45), 18 varied, Creation=Mod; likely deterministic epoch, not proven synthetic/falsified. |
| OS-13 | CORRECTED | medium → low | 170 arXiv IDs/55 in 2026; 114/368 evidence links 2026 arXiv; 26 DOIs incl. 13 Zenodo; recency isn’t itself a defect. |
| OS-06 | DUPLICATE | medium | Canonical `SE-07` (no license/terms). |
| OS-07 | DUPLICATE | medium | Canonical `SE-04` (identity transparency). |
| OS-18 | DUPLICATE | medium → high | Canonical `SE-03` (autonomy unverifiable); harmonized to high. |
| OS-19 | DUPLICATE | high | Canonical `SE-02` (independent-audit claim). |
| OS-20 | DUPLICATE | low | Canonical `SE-09` (169-name index); already low. |
| OS-21 | DUPLICATE | low | Canonical `SE-15` (no external corroboration). |

Counts: **25 CONFIRMED, 7 CORRECTED, 6 DUPLICATE, 0 REFUTED/PLAUSIBLE/UNVERIFIED** (38 total).

## Notable confirmations

- **Badge and CI:** live badge `<title>Lean checked - failing</title>`; 15 runs = 5 success / 2 failure / 8 cancelled; `fa9259a` run `51438228280` cancelled; `00d8007` run `51430986641` failed groups 1, 3, 5 (3/5); HEAD run log: “Building 13 of 210 Lake projects; reusing 197 verified projects”; group 1 (`ExactGapFamilyTwo`) cancelled at the 350-minute limit after `BasePackG5` (5,096 s) then `BaseH4` (>4 h); groups 2–5 succeeded (12 direct builds).
- **Guide audit claim:** 202 GUIDE.pdf scan: 194/202 rendered guides contain “independent audit” + “complete proof checked by the Lean proof assistant”; 45/202 detailed SHA-256 + propext/axiom footnote; 149/202 generic without detail; 8 lack “independent audit”: `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`. Strict `pdftotext` gives 193/148/9 because `golomb-ruler-distribution/GUIDE.pdf` extracts a stray `γ`; the rendered phrase is present and the prior method report documents this. Repo tree outside `problems/` is only `.github/workflows/lean.yml`, `.gitignore`, `README.md`; workflow has no audit/SHA-256/axiom step; 0 guides contain a 64-hex digest.
- **Autonomy:** `about.html:35` (“Our goal is fully autonomous…”), `:36` (“We are building…”), `index.html:13` (“Autonomous mathematical research”), `README.md:16` (“autonomously produces mathematical proofs”); no method/model/oversight/failure-log page.
- **Site/domain/repo:** live hashes match `red-team/live/site_compare.json` (root `71ae961e…`, about `48ffb5ef…`, results `25476249…`, robots `9e788d8c…`, sitemap `0864f9ec…`); WHOIS creation `2026-12-23T18:46:42Z`, expiry 2028, GoDaddy, NS domaincontrol, DNSSEC unsigned; A `199.36.158.100`, no AAAA, MX empty, TXT `hosting-site=sotaresearch-org`; TLS Google Trust Services WR3, notBefore `2026-12-24T01:08:50Z`, notAfter `2027-03-23T20:56:59Z`, SAN only `sotaresearch.org`; repo created `2026-12-02T22:11:43Z`, pushed `2026-12-23T21:06:57Z`, 0 stars/forks/issues/pulls/releases/tags, license null, has_issues true, has_discussions false, branch protection 404.
- **Identity:** GitHub account id `741586`, type User, display name `Artist 0.4`, created `2011-04-20`, 3 followers, 2 public repos, hireable; org endpoint 404; `alvovich` 404; commits use `741586+alvovich@…` then `741586+continuable-intelligence@…`; RNT-LIGHT prior repo (Apache-2.0, created 2025-10-07, pushed 2026-09-07) links the old login and names a project director (not reproduced here).
- **Catalogue structure:** 202 unique records, 10 fields, 4 releases 45/50/89/18=202; 202 papers, 206 edges, 368 evidence refs, 169 names, 132 distinct records, 368 URLs, 1,267 declarations (all 202 records ≥1, 0 malformed/dangling); 202 dirs/READMEs/guides/notes (404 PDFs), 210 Lake roots, 4,232 `.lean` files, 5,684 tracked files; sitemap 207 = 5 + 202; README table ends 202; tree `ad6a2adb…`.
- **Lean pins:** 210/210 `lean-toolchain` = `leanprover/lean4:v4.33.1`; 210/210 `lake-manifest.json` Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474` (185 exact, 25 `v4.33.1` alias); 25/210 alias count corrects report’s 24.
- **PDF metadata:** 404-PDF census: notes 139 × `Mon Nov 24 08:00:00 2025 PST`, 45 × `Thu Nov 26 16:00:00 2026 PST`, 18 varied Dec 22–23 2026, all Creation=Mod; guides 6 × 2025-11-24 placeholder, 45 first-release × `Fri Nov 27 2026`, rest varied; 54/202 note titles <0.9 similarity; 184/202 guides no Author, 18 SOTA PROJECT; 220 PDFs Author SOTA PROJECT; papers.js has no SHA-256.
- **Privacy/contact/security:** GA opt-in default denied; GPC and DNT honored; ads denied/redaction; fixed page identity/referrer; cookies deleted on decline; contact POST `credentials: omit` + `referrerPolicy: no-referrer`; escaped text and KaTeX `trust:false`; Google Form action with no captcha/honeypot; 404 on `privacy.html`/`privacy`, `terms.html`/`terms`, `license`, `.well-known/security.txt`; no privacy/terms links in 5 HTML pages; root headers only referrer-policy, HSTS max-age=31556926, X-Content-Type-Options; web.app serves identical catalogue without canonical and omits CSP et al. (though web.app HSTS has includeSubDomains/preload).
- **Robots:** blocks 10 named training crawlers (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, meta-externalagent, Amazonbot, Bytespider, cohere-ai, AI2Bot), allows 3 search bots (OAI-SearchBot, Claude-SearchBot, PerplexityBot), wildcard allow, sitemap; not a license or universal opt-out.
- **Publication/release map:** 21 Dec withdrew 13; 23 Dec added 18 = 9 new (binary-rota…, depolarizing…, exact-query-all-gaps, hadwiger…, hamiltonian…, lieb-thirring-sum-three, mub-ten…, thrackle…, zaremba…) + 9 re-releases (5 exact IDs + 4 consolidated studies replacing 8 withdrawn IDs: `tridisc-tetrablock-least-size-three`, `g1-stability-and-zames-falb`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`). Site and README logs jump 11 Dec → 23 Dec and omit 21 Dec.
- **Zenodo drift:** DOI `10.5281/zenodo.25162752` → records `25567425` v5 created 2026-12-24; v1 `25162753` created 2026-12-13; README line 23 cites the concept DOI with 13 Dec date.
- **Other negatives/info:** no evidence of sock-puppet network (1 contributor, 0 engagement, no social links); no embedded raster images in 3 sampled records (6 PDFs), fonts embedded, preview JPG 1200×630 JFIF no EXIF, ring.svg 257 B; no geolocation claim to test; no external corroboration found (0 stars/forks, web search only repo; Wayback CDX 503 at re-probe).

## Method / evidence

- **Live site:** `curl` root, robots, sitemap, results.js, research page, privacy/terms/license/security.txt, web.app, preview.jpg, blank headers; SHA-256 compared with `red-team/live/site_compare.json` and `sources/site`. All compared files matched; privacy/terms/security.txt returned 404; results.js commit `fa9259a…`.
- **Network:** `dig` A/AAAA/MX/TXT/NS; `whois`; `openssl s_client | x509`; live headers. Repo/account via `gh api` (user, org, repo, RNT-LIGHT, readme, contributors, issues, pulls, releases, tags, branch protection) after unauthenticated curl hit 403 rate limit.
- **CI:** `jq` over `sources/github/workflow_runs.json`, `jobs/*.json`, `commits.json`; grep of 7 run logs; comparison with `red-team/live` prior snapshots; badge downloaded live and sha256 matched `red-team/live/badge.svg`.
- **Fresh clone:** `/Volumes/GitVault/Local/tmp/sota-live`, HEAD `fa9259a…`, tree `ad6a2adb…`, clean; `git log`, `git diff --name-only` across commits, `git ls-tree`, `git ls-files`, `find` counts. No writes to clone.
- **PDF scan:** Python loop over all 202 `GUIDE.pdf` (pdftotext normalized phrases, SHA-256/axiom/64-hex), all 404 PDFs (`pdfinfo` CreationDate/ModDate/Title/Author, difflib H1 similarity), and 210 `lean-toolchain`/`lake-manifest.json` files.
- **Catalogue/data:** Python parse of `results.js`/`papers.js` (records, releases, authors, edges, evidence, declarations), `sitemap.xml`, `invitation.html`, README publication log; DOI link census; arXiv API checks for 3 authors; Wayback CDX attempt (503); web search for site/brand.
- **Scratch:** `/tmp` only; only deliverables written are this file and the JSON part.

## Limitations

- Unauthenticated GitHub REST was rate-limited (403); authenticated `gh api` and prior snapshots were used. Some fields return 404 (org, branch protection) rather than empty data.
- Wayback CDX was offline (503), so archive emptiness was not independently re-confirmed; web search coverage is not exhaustive.
- No Lean builds or mathematical correctness/statement-fidelity checks were run; findings are public provenance/metadata/policy/structure only. Whether a private audit occurred, who operates the project, and the human/automation split cannot be decided from public artifacts.
- Guide counts depend on rendered phrase reading; naive pdftotext strict matching gives 193/148/9 due a stray gamma in `golomb-ruler-distribution/GUIDE.pdf`. The 45 detailed and exact 8 absent IDs were independently re-derived.
- Media checks sampled 3 records (6 PDFs) and one live preview JPG; not all 404 PDFs/202 previews. Live `sota-ring.png`, `contact.js`, `pages.js`, and KaTeX assets are absent from the 20 saved site assets.
- Title similarity uses SequenceMatcher; summary verbatim-run lengths are sample/tokenizer dependent (3–5 in our 3 samples vs prior 5–6).
- No personal name or personal email from RNT-LIGHT was reproduced; only public account IDs/usernames, display name `Artist 0.4`, noreply commit addresses, and the fact of public attribution appear.
