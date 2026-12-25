# Curator summary — ops-site

- **Curator:** `ops-site`
- **Assigned candidates:** 18 (8 ops/governance, 10 site/frontend)
- **Output:** 18 private issue drafts; 0 merged; 0 dropped; coverage = 18/18.
- **Severity:** 3 major, 6 medium, 9 minor.
- **Submit-ready:** 17 true; 1 false (`SITE-06`, monitored security contact requires maintainer input).

No live GitHub writes, commits, or target modifications were made. Live site probes on 2026-12-24/25 confirmed headers, 404s, byte-identical duplicate origin, and that live JS/CSS match the audit snapshot.

## Draft issue index

| temp_id | Source candidate | Severity | Priority | Title |
|---|---|---|---|---|
| OPS-01 | FRESH-OPS-GOV-01 | major | P1 | Add a LICENSE and state reuse terms for the Lean code, papers, and catalogue data |
| OPS-06 | FRESH-OPS-GOV-06 | major | P0 | Publish the independent-audit evidence or qualify the audit claim in the guides |
| OPS-07 | FRESH-OPS-GOV-07 | major | P1 | Disclose the method, model, and human-oversight boundary behind the autonomy claim |
| OPS-08 | FRESH-OPS-GOV-08 | medium | P2 | Add SECURITY.md, issue templates, and contributing guidance |
| OPS-10 | FRESH-OPS-GOV-10 | medium | P2 | Publish the site catalogue generator and data schema so the site can be rebuilt from the repository |
| OPS-12 | FRESH-OPS-GOV-12 | medium | P2 | Publish a standalone privacy policy and terms page with controller, retention, and contact details |
| OPS-13 | FRESH-OPS-GOV-13 | medium | P2 | Enable branch protection and signed commits for main |
| OPS-15 | FRESH-OPS-GOV-15 | minor | P3 | Add an automated link and citation integrity check |
| SITE-01 | FRESH-SITE-FRONTEND-01 | minor | P3 | Fix cross-paper links in the Compare view so they open site pages, not GitHub |
| SITE-02 | FRESH-SITE-FRONTEND-02 | medium | P2 | Retire or redirect the duplicate sotaresearch-org.web.app origin |
| SITE-03 | FRESH-SITE-FRONTEND-03 | minor | P3 | Add canonical and social metadata to catalogue, about, invitation and contact pages |
| SITE-04 | FRESH-SITE-FRONTEND-04 | medium | P2 | Add CSP, frame-ancestors/X-Frame-Options and Permissions-Policy headers |
| SITE-05 | FRESH-SITE-FRONTEND-05 | minor | P3 | Provide a valid /favicon.ico fallback |
| SITE-06 | FRESH-SITE-FRONTEND-06 | minor | P3 | Publish /.well-known/security.txt |
| SITE-07 | FRESH-SITE-FRONTEND-07 | minor | P3 | Give inline prose links a non-color visual cue |
| SITE-08 | FRESH-SITE-FRONTEND-08 | minor | P3 | Restore a visible focus indicator on compare columns |
| SITE-10 | FRESH-SITE-FRONTEND-10 | minor | P3 | Keep the reader Copy button label from sticking after rapid clicks |
| SITE-11 | FRESH-SITE-FRONTEND-11 | minor | P3 | Use a logical heading hierarchy on static research pages |

## Corrections applied to stale candidate figures

- **Guide audit counts (OPS-06):** corrected from `194/45/149/8` to canonical **195/202 mention independent audit; 45 detailed SHA-256+propext footnote; 150 generic-only; 7 absent**. Removed `lieb-thirring-sum-three` from the absent list (it contains the sentence under `pdftotext -raw`/rendered reading); canonical absent ids are `borcea-one-variance-degree-four`, `bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`.
- **Autonomy severity (OPS-07):** candidate was medium; rated **major** consistent with red-team SE-03/OS-18 high, while framing the issue strictly as missing methodology/oversight disclosure (no intent claim).
- **README author count (OPS-15):** candidate cited 172 author entries; actual README author list has **169 names** (202 internal problem links, 5 unique external URLs; 306 arXiv/DOI link occurrences across 187 record READMEs).
- **Share button line (SITE-10):** candidate cited `catalogue.html:130-131`; actual `#share` markup is on **line 129**.
- **Duplicate-origin analytics (SITE-02):** code fact is `eligible = location.origin === origin && title` (visits.js:14) and `measure()` returns when `!eligible`; phrased without the candidate's broader "privacy modal reports analytics off" claim.

## Live verification highlights

- Both `https://sotaresearch.org/` and `https://sotaresearch-org.web.app/` return HTTP 200 with same etag/content-length; `/`, `/catalogue.html`, `/robots.txt`, `/sitemap.xml` sha256 are identical across origins; no redirect.
- No CSP, X-Frame-Options/frame-ancestors, or Permissions-Policy on either origin; only Referrer-Policy, HSTS and X-Content-Type-Options.
- `/privacy`, `/privacy.html`, `/terms`, `/terms.html`, `/license`, `/LICENSE`, `/favicon.ico`, `/security.txt`, `/.well-known/security.txt` all 404.
- Live `compare.js`, `reader.js`, `actions.js`, `compare.css`, `site.css`, `papers.css`, `publication.js`, `visits.js` hashes equal `sources/site/assets/*`.
- Static pages confirmed: index has canonical + OG/Twitter; contact has canonical only; about/catalogue/invitation have no canonical or social tags; research page has canonical + OG/Twitter without `twitter:description`, headings = 1 h1 / 8 h3 / 0 h2.

## Merges / overlaps

No candidates were merged or dropped. Distinct fixes were kept separate per root cause:

- **OPS-01 vs OPS-12:** license/reuse terms vs privacy/controller terms (cross-referenced; coordinate the site terms page).
- **OPS-08 vs SITE-06:** repo SECURITY.md/issue templates vs site `security.txt` (different artifacts; SITE-06 not submit-ready).
- **SITE-02 vs SITE-03:** duplicate-origin redirect vs template canonical/social metadata (canonical overlap cross-referenced).
- **SITE-04 vs SITE-06 vs OPS-08:** security headers, site security.txt, repo security docs remain distinct.
- **OPS-13:** branch protection/signing kept separate from security docs.
- **SITE-07/SITE-08/SITE-11:** itemized accessibility issues (link cues, focus indicator, heading hierarchy) because fixes and affected components differ.
