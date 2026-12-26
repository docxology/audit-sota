---
id: ISSUE-024
title: "Retire or redirect the duplicate web.app origin and align repository links/metadata to sotaresearch.org"
severity: medium
priority: P2
category: site
labels: ["site", "seo"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch-org.web.app/ (HTTP 200, byte-identical to canonical origin)", "https://sotaresearch-org.web.app/catalogue.html", "https://sotaresearch.org/ and https://sotaresearch.org/catalogue.html", "README.md:18 (links https://sotaresearch-org.web.app/catalogue.html)", "https://sotaresearch.org/assets/visits.js:6,14,32 (analytics origin hard-coded to https://sotaresearch.org)", "https://sotaresearch.org/sitemap.xml", "GitHub repository homepage/topics"]
source_finding_ids: ["CI-10", "CS01-08", "IE-PAR-04"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-02", "FRESH-CATALOGUE-DOCS-12", "FRESH-OPS-GOV-14"]
---

## Summary

The Firebase alias `sotaresearch-org.web.app` serves the same 200 OK site as `sotaresearch.org` with no redirect. Root, catalogue, robots.txt and sitemap are byte-identical; `README.md:18` links the `.web.app` catalogue, and `visits.js` hard-codes `https://sotaresearch.org` as the only analytics origin so the alias measures nothing. The alias is an indexable duplicate origin. The GitHub repository homepage is also null and topics are empty, and README.md:18 links the web.app mirror rather than the canonical site.

## Impact

Search engines and citers can index or share either origin, splitting links and canonical identity; README directs visitors to the Firebase alias rather than the branded domain; the two origins carry different HSTS policies, and analytics behavior differs.

## Evidence

- `curl -sSI https://sotaresearch-org.web.app/` and `https://sotaresearch.org/` — Both HTTP/2 200, `content-length: 2133`, same etag `"0ff46a11a5935d9d649cd75604f4a29e58114d8792f1801e701b5cc0165e54e8"`; no redirect or `Location` header.
- SHA-256 comparison of four live paths on both origins — `/` `71ae961e154a546854ae7492491c3f58737f134d81aed496b654ee8ee40da810`; `/catalogue.html` `aefd3dd8cba7103fd4be14d4ca19af96ecd9a34fa6d4c2f425b18a7fa5655b7a`; `/robots.txt` `9e788d8c9a249f3737c9de1bdf1bc14aa0309bdac9fbde101c1045da16c190c6`; `/sitemap.xml` `0864f9ec888a8cd8f08db9429a81d57957e0f46516d47bf391cf92a3db916901` — all identical on both hosts.
- `README.md:18` at d4a06d4 — `[Research website](https://sotaresearch-org.web.app/catalogue.html)`.
- `https://sotaresearch.org/assets/visits.js:6,14,32` — `const origin = 'https://sotaresearch.org'`; `eligible` requires `location.origin === origin`; `measure()` returns when `!eligible`, so the Google tag is not loaded on `.web.app`.
- `curl -sSI` headers on both origins — `.org` `Strict-Transport-Security: max-age=31556926`; `.web.app` `Strict-Transport-Security: max-age=31556926; includeSubDomains; preload` — different HSTS policies.
- `https://sotaresearch.org/assets/results.js` line 5 sets `"origin": "https://sotaresearch.org"`; `https://sotaresearch.org/sitemap.xml` uses only `https://sotaresearch.org/` URLs.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results --jq '{homepage,topics,has_projects}'` — `homepage: null`, `topics: []`, `has_projects: true`.

## Reproduction

```sh
for p in / /catalogue.html /robots.txt /sitemap.xml; do
  echo "== $p"
  for h in sotaresearch.org sotaresearch-org.web.app; do
    printf '%s ' "$h"; curl -sS "https://$h$p" | shasum -a 256
  done
done
for h in sotaresearch.org sotaresearch-org.web.app; do
  echo "== $h"
  curl -sSI "https://$h/" | tr -d '\r' | grep -iE 'HTTP/|location|strict-transport|etag'
done
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '18p' README.md
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results --jq '{homepage,topics,has_projects}'
curl -sS https://sotaresearch.org/assets/visits.js | sed -n '6p;14p;32p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | One canonical public origin: `.web.app` requests redirect (301/308) to `https://sotaresearch.org`, or the alias is removed; README links use the canonical origin. |
| **Actual** | Both origins return identical 200 responses with no redirect; README links `.web.app`; analytics is inert on the alias. |

## Proposed fix

Configure a Firebase Hosting redirect/host rule from `sotaresearch-org.web.app` to `sotaresearch.org`, or stop serving the alias; update `README.md:18` to `https://sotaresearch.org/catalogue.html`. Set the GitHub repository Homepage to `https://sotaresearch.org/` and add repository topics. Page-level canonical and social metadata gaps on other pages can be handled separately.

## Acceptance criteria

- [ ] Requests to https://sotaresearch-org.web.app/ redirect to https://sotaresearch.org/ with 301/308, or the alias is removed.
- [ ] README and public source no longer use the `.web.app` URL as a primary link.
- [ ] Analytics and HSTS behavior are consistent on the canonical origin (or the alias is removed).
- [ ] Repository homepage is set to the canonical https://sotaresearch.org/ and topics are populated.

## Notes / uncertainty

Fresh live probe on 2026-12-26 confirms the alias is active and byte-identical for four paths; `README.md:18` still links `.web.app` at d4a06d4; repository homepage is null and topics are empty. The two origins carry different HSTS policies (`.org` max-age=31556926; `.web.app` adds includeSubDomains and preload). Exact analytics fact: `eligible` is false on the alias and `measure()` returns before loading the tag. The root fix is redirecting/removing the alias plus the README link; page-level canonical/metadata gaps are separate.
