---
id: ISSUE-024
title: "Retire or redirect the duplicate web.app origin and align repository links/metadata to sotaresearch.org"
severity: medium
priority: P2
category: site
labels: ["site", "seo"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch-org.web.app/ (200, byte-identical to canonical origin)", "https://sotaresearch-org.web.app/catalogue.html", "https://sotaresearch.org/ and https://sotaresearch.org/catalogue.html", "README.md:18 (links https://sotaresearch-org.web.app/catalogue.html)", "all pages and assets served from both origins", "sources/site/assets/visits.js:6,14 (analytics origin hard-coded to https://sotaresearch.org)", "README.md:18", "sources/github/repo.json", "sources/site/assets/results.js origin", "sources/site/sitemap.xml", "GitHub repository homepage/topics"]
source_finding_ids: ["CI-10", "CS01-08", "IE-PAR-04"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-02", "FRESH-CATALOGUE-DOCS-12", "FRESH-OPS-GOV-14"]
---

## Summary

The Firebase alias sotaresearch-org.web.app serves the same 200 OK site as sotaresearch.org with no redirect. Root, catalogue, robots.txt and sitemap are byte-identical; README.md:18 links the .web.app catalogue, and visits.js hard-codes https://sotaresearch.org as the only analytics origin so the alias measures nothing. The alias is an indexable duplicate origin; pages missing canonical tags are tracked in ISSUE-047. The GitHub repository homepage is also null and topics are empty, and README.md:18 links the web.app mirror rather than the canonical site.

## Impact

Search engines and citers can index or share either origin, splitting links and canonical identity; README directs visitors to the Firebase alias rather than the branded domain; the two origins carry different HSTS policies, and analytics behavior differs.

## Evidence

- `curl -sSI https://sotaresearch-org.web.app/ and https://sotaresearch.org/` — Both HTTP/2 200, content-length 2133, same etag "0ff46a11a5935d9d649cd75604f4a29e58114d8792f1801e701b5cc0165e54e8"; no redirect or Location header.
- `sha256 comparison of four live paths on both origins` — / 71ae961e...; /catalogue.html aefd3dd8cba7103fd4be14d4ca19af96ecd9a34fa6d4c2f425b18a7fa5655b7a; /robots.txt 9e788d8c...; /sitemap.xml 0864f9ec... — all SAME on both hosts.
- `README.md:18 (fa9259a)` — Links https://sotaresearch-org.web.app/catalogue.html as 'Research website'; results.js origin is https://sotaresearch.org.
- `sources/site/assets/visits.js:6,14,32 (live identical)` — `const origin = 'https://sotaresearch.org'`; `const eligible = location.origin === origin && title`; `measure()` returns when !eligible, so the Google tag is not loaded on .web.app.
- `curl -sSI headers on both origins` — .org Strict-Transport-Security: max-age=31556926; .web.app: max-age=31556926; includeSubDomains; preload — different HSTS policies.
- `README.md:18` — [Research website](https://sotaresearch-org.web.app/catalogue.html)
- `sources/site/assets/results.js` — origin: "https://sotaresearch.org"
- `sources/site/sitemap.xml` — All URLs use https://sotaresearch.org/.
- `curl -sSI https://sotaresearch.org/catalogue.html and https://sotaresearch-org.web.app/catalogue.html` — Both HTTP 200; no redirect observed; prior audit reported identical etag 8dc9e8e3ce3cb79ff969f525163ada9aa39f469b4eb27e2799b6c41cde2d23ae.
- `sources/github/repo.json` — homepage=null, topics=[], has_projects=true.

## Reproduction

Compare `curl -sSI https://sotaresearch.org/` with `curl -sSI https://sotaresearch-org.web.app/`; hash /catalogue.html, /robots.txt and /sitemap.xml from both hosts; check README.md:18 and `visits.js` origin logic.

## Expected vs actual

| | |
|---|---|
| **Expected** | One canonical public origin: .web.app requests redirect (301/308) to https://sotaresearch.org, or the alias is removed; README links use the canonical origin. |
| **Actual** | Both origins return identical 200 responses with no redirect; README links .web.app; analytics is inert on the alias. |

## Proposed fix

Configure a Firebase Hosting redirect/host rule from sotaresearch-org.web.app to sotaresearch.org, or stop serving the alias; update README.md:18 to https://sotaresearch.org/catalogue.html. Canonical tags on all pages are addressed in ISSUE-047. Set the GitHub repository Homepage to https://sotaresearch.org/ and add repository topics; update README.md:18 to the canonical origin.

## Acceptance criteria

- [ ] Requests to https://sotaresearch-org.web.app/ redirect to https://sotaresearch.org/ with 301/308, or the alias is removed.
- [ ] README and public source no longer use the .web.app URL as a primary link.
- [ ] Analytics and HSTS behavior are consistent on the canonical origin.
- [ ] Repository homepage is set to the canonical https://sotaresearch.org/ and topics are populated.
- [ ] README.md:18 and legacy-host redirect are handled by ISSUE-024.
- [ ] Repository homepage is https://sotaresearch.org/ and topics are populated; README.md links the canonical origin.

## Notes / uncertainty

Fresh live probe confirms alias active and byte-identical for four paths. Canonical-tag portion overlaps ISSUE-047; this issue's root fix is redirect/remove alias plus README link. CI-10/CS01-08 confirmed; IE-PAR-04 notes duplicate host. Candidate said privacy modal reports analytics off on alias; exact code fact is that eligible is false and measure() returns before loading the tag.

Absorbed ISSUE-024 (previous candidate IDs ISSUE-024, ISSUE-024): README mirror link and repository homepage/topics.
