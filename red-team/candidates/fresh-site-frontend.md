# Fresh site-frontend audit — sotaresearch.org

**Date:** 2026-12-25 ~02:20 UTC  
**Area:** site-frontend  
**Sources:** `sources/site` (byte-identical snapshot), live `https://sotaresearch.org` fetches for assets absent from the snapshot, live `https://sotaresearch-org.web.app` mirror, fresh clone `/Volumes/GitVault/Local/tmp/sota-live` for target checks.

## BLUF

The site is technically solid: all 207 sitemap URLs return 200, all 202 generated PDF/GUIDE/ZIP/preview/citation links return 200, every KaTeX font resolves, all prose fields render without TeX errors, catalogue/reader/compare deep links work without uncaught JS exceptions, and robots/sitemap are consistent. The defects found are mostly polish and accessibility, plus the existing security-header/duplicate-origin gaps that are still present.

**11 candidates:** 2 medium (duplicate origin; missing security headers), 9 minor.

| ID | Severity | Finding | Prior overlap |
|---|---|---|---|
| FRESH-SITE-FRONTEND-01 | minor | Compare-view cross-paper links open GitHub instead of site research pages | new |
| FRESH-SITE-FRONTEND-02 | medium | `sotaresearch-org.web.app` serves an identical unredirected duplicate site | CI-10, CS01-08, IE-PAR-04 |
| FRESH-SITE-FRONTEND-03 | minor | Missing canonical/OG/Twitter metadata on static pages; no `twitter:description` on research pages | partial (canonical) |
| FRESH-SITE-FRONTEND-04 | medium | No CSP, frame-ancestors/X-Frame-Options or Permissions-Policy on either origin | CR-08, SE-06 |
| FRESH-SITE-FRONTEND-05 | minor | `/favicon.ico` returns 404 | new |
| FRESH-SITE-FRONTEND-06 | minor | `/.well-known/security.txt` and `/security.txt` return 404 | CR-15, IE-PAR-05 |
| FRESH-SITE-FRONTEND-07 | minor | Inline prose links rely on color alone (1.17–1.18:1 vs body text) | new |
| FRESH-SITE-FRONTEND-08 | minor | Compare-column focus ring is suppressed after Jump A/B | new |
| FRESH-SITE-FRONTEND-09 | minor | `SOTA PROJECT` author name vs `SOTA RESEARCH` site name unexplained | CT-07 |
| FRESH-SITE-FRONTEND-10 | minor | Reader share label can stick on "Copied" after a rapid double-click | new |
| FRESH-SITE-FRONTEND-11 | minor | Research pages skip h2: h1 → h3 section headings | new |

## Candidate details

### FRESH-SITE-FRONTEND-01 — Compare-view cross-paper links go to GitHub (minor)

- **Files:** `sources/site/assets/compare.js:56-62`, `sources/site/assets/publication.js:23-24`.
- **Observed:** `compare.js` rewrites every non-http markdown target to a GitHub URL before `Publication.prose()` runs. For `../<id>/` targets this produces `https://github.com/.../tree/<commit>/problems/<id>/`, bypassing the dedicated internal crossref branch in `Publication.prose`.
- **Reproduction output:** raw `../kalman-discrete-period-three/` → compare URL `.../tree/fa9259a.../problems/kalman-discrete-period-three/`; `Publication.prose` on the original raw text would emit `research/kalman-discrete-period-three/index.html`.
- **Affected records:** `g1-absolute-stability-interval` (result: `../kalman-discrete-period-three/`, `../zames-falb-discrete-no-multiplier/`) and `g1-stability-and-zames-falb` (contribution: same two targets).
- **Fix:** exclude `^\.\./[\w-]+/$` from the compare rewrite and let `Publication.prose` produce the internal link, or explicitly rewrite those targets to `/research/<id>/`.

### FRESH-SITE-FRONTEND-02 — Duplicate `.web.app` origin (medium)

- **Observed:** `https://sotaresearch-org.web.app/` and `/catalogue.html` are 200. `catalogue.html` SHA-256 is `aefd3dd8cba7103fd4be14d4ca19af96ecd9a34fa6d4c2f425b18a7fa5655b7a` on both origins; `index.html`, `robots.txt`, and `sitemap.xml` are also byte-identical.
- **Impact:** duplicate indexable host with no redirect; `about.html`, `catalogue.html`, and `invitation.html` lack canonical links; analytics is disabled on `.web.app` by `visits.js` origin check.
- **Fix:** redirect/remove the Firebase alias and update README links; add canonical tags on all pages.

### FRESH-SITE-FRONTEND-03 — Incomplete canonical and social metadata (minor)

- **Observed:** `index.html:9` and `contact.html:13` have canonical links; `about.html`, `catalogue.html`, `invitation.html` do not. Only `index.html` and research pages have OG/Twitter cards; the four static pages lack them. Research pages have no `twitter:description`.
- **Fix:** shared head template with page-specific canonical, OG/Twitter title/description and 1200×630 image.

### FRESH-SITE-FRONTEND-04 — No CSP / framing / Permissions-Policy headers (medium)

- **Observed headers:** `referrer-policy`, `strict-transport-security`, `x-content-type-options` are present; `content-security-policy`, `x-frame-options` and `permissions-policy` are absent on both origins.
- **Fix:** add security headers in hosting config. Roll out CSP report-only first, allowing `https://www.googletagmanager.com` for consent-gated GA, `https://docs.google.com` for the contact form action, and `'unsafe-inline'` for style attributes/SVG styles.

### FRESH-SITE-FRONTEND-05 — `/favicon.ico` 404 (minor)

- **Observed:** `curl https://sotaresearch.org/favicon.ico` → 404; only `assets/ring.svg` (200) is declared via `<link rel="icon" type="image/svg+xml">`.
- **Fix:** add a conventional `/favicon.ico` or redirect to the SVG.

### FRESH-SITE-FRONTEND-06 — `security.txt` missing (minor)

- **Observed:** both `/.well-known/security.txt` and `/security.txt` return 404.
- **Fix:** publish a valid security.txt with a monitored contact; no MX/email channel currently exists, so the contact choice needs maintainer input. Marked `submit_ready: false`.

### FRESH-SITE-FRONTEND-07 — Inline links are not visually distinguishable (minor)

- **CSS:** `site.css:19` removes underlines globally; `pages.css:4` (live) and `papers.css:85` set link color to `#bad5ff`.
- **Measured:** `#bad5ff` vs body `#e0e4ec` = 1.17:1; vs `#bac4d4` = 1.18:1. Only hover changes to white. Underline inline links, leaving navigation/icon links unchanged.

### FRESH-SITE-FRONTEND-08 — Compare column focus outline removed (minor)

- **Code:** `compare.js:78-81` focuses `.cmp-column` on Jump A/B; `compare.css:41` sets `.cmp-column:focus { outline: none }`, overriding the global focus-visible outline.
- **Fix:** restore a visible focus ring or focus a heading inside the column.

### FRESH-SITE-FRONTEND-09 — Site/author name split (minor; not submit-ready)

- **Observed:** site brand `SOTA RESEARCH`; About page, citations, BibTeX, `citation_author`, JSON-LD and research bylines use `SOTA PROJECT`.
- **Fix:** document the relationship or align names. This duplicates prior CT-07 and is a naming-policy decision.

### FRESH-SITE-FRONTEND-10 — Share "Copied" label can stick (minor)

- **Code:** `actions.js:16-24` captures `old = btn.textContent` per call. `reader.js:99` passes the `#share` `<span>` (not a button), so `btn.disabled = true` has no effect. A second click within 1.5 s captures `old = "Copied"` and the final timeout restores `"Copied"`.
- **Fix:** use one timer per button and store the original label, or pass the actual `#share` button to `copy` and handle its inner span.

### FRESH-SITE-FRONTEND-11 — Heading hierarchy skips h2 on research pages (minor)

- **Observed:** `/research/token-sliding-distances/` contains one `<h1>` followed by eight `<h3>` section headings and no `<h2>`; `Publication.panel` (`publication.js:99`) emits h3 sections for both static pages and the reader dialog.
- **Fix:** allow a heading level parameter so static research pages use h2 while the reader keeps h3 under its h2 title.

## What passed (fresh checks)

- **Sitemap/robots:** 207 sitemap `<loc>` entries, all HTTP 200; the 202 research URLs exactly match the 202 catalogue record IDs; `robots.txt` declares the same sitemap.
- **Generated links:** all 202 live `problems/<id>/<id>.pdf`, `GUIDE.pdf`, `<id>.zip`, `research/<id>/preview.jpg`, `research/<id>/citation.bib` return 200.
- **Assets:** KaTeX CSS/JS and all 20 woff2 font files return 200; missing-from-snapshot `contact.js/css`, `pages.js/css`, `sota-ring.png` also 200.
- **Data invariants:** 202 records, 10 fields, 206 edges, 169 authors all with evidence entries; 0 missing paper entries, 0 bad edges, 0 missing open-source paths, release counts 45/50/89/18 match dates; invitation name index equals the 169 author keys.
- **Rendering:** all 1,182 prose fields render through `Publication.prose` with `throwOnError: true` and KaTeX; 0 failures. Citation generation succeeds for all records/declarations.
- **Runtime:** headless Chrome loaded catalogue, deep-linked a result + comparison, switched tabs, opened/closed dialogs, exercised search and the privacy prompt with no uncaught exceptions; Google Tag Manager is not loaded and `dataLayer` is absent before consent. Contact page loads `contact.js`/CSS; form button becomes enabled; live Google Form metadata confirms the three `entry.*` IDs.
- **Contrast:** core text/muted/quiet/accent pairs against #030305 meet AA normal-text contrast (quiet #8a93a4 = 6.66:1; muted #a0a9bb = 8.72:1; accent #bad5ff = 13.01:1 on the modal background).
- **URL/shape:** http→https 301, www→apex 301, `/research/<id>`→`/research/<id>/` 301; all static IDs are unique; all dialogs have accessible labels and native focus restoration; no external link was found missing `rel=noopener`.

## Not raised / notes for maintainers

- `papers.js` is 1.7 MB raw (385 KB brotli) and is parsed on first catalogue load; this is a performance tradeoff rather than a defect, but could be split per paper if mobile load time becomes a priority.
- `swarm.js` has a static 2D fallback when WebGL context creation fails (`if (!gl)`), but no try/catch if context creation succeeds and shader compile/link throws. Rare-driver robustness issue only.
- The contact form intentionally disables its submit button until `contact.js` initializes and its `<noscript>` tells users to enable JavaScript; native fallback is therefore unavailable. Treated as a design decision, not a candidate.
- Privacy modal text (logs 30 days, Google Forms processing, analytics excluded search/contact fields, GPC/DNT honored, ad storage denied, no GA before consent) matched the inspected code and network behavior in the tested session.

## Method

All conclusions were re-derived from the fresh snapshot/live probes; no prior audit verdict was treated as evidence. Snapshots and responses were checked with `curl`, `jq`, `node`, Python text checks, and headless Chrome via CDP. Evidence anchors are file:line for repository artifacts and live URL/command outputs for headers, status codes, and hashes.
