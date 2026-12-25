---
id: ISSUE-047
title: "Add canonical and social metadata to catalogue, about, invitation and contact pages"
severity: minor
priority: P3
category: site
labels: ["site", "seo", "metadata"]
confidence: high
submit_ready: true
affected: ["sources/site/catalogue.html (no canonical, og:, twitter:)", "sources/site/about.html (no canonical, og:, twitter:)", "sources/site/invitation.html (no canonical, og:, twitter:)", "sources/site/contact.html (canonical only; no og:/twitter:)", "all 202 /research/<id>/ pages (twitter:description missing)", "https://sotaresearch.org/research/token-sliding-distances/ (example)"]
source_finding_ids: ["CI-10", "CS01-08"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-03"]
---

## Summary

Canonical and Open Graph/Twitter metadata are inconsistent across static pages. about.html, catalogue.html and invitation.html have no canonical link and no social card tags; contact.html has a canonical link only; index.html and research pages have canonical + OG/Twitter, but research pages omit twitter:description.

## Impact

Missing canonical links leave static pages open to duplicate-origin indexing (especially with the live .web.app alias), and shared catalogue/about/invitation/contact URLs lack controlled titles, descriptions and preview images; research-page shares omit a description.

## Evidence

- `sources/site/index.html:9-24` — index.html has canonical and og:type/site_name/url/title/description/image(+type/width/height/alt) plus twitter:card/title/description/image(+alt).
- `sources/site/about.html, catalogue.html, invitation.html` — No rel=canonical, og: or twitter: tags (grep matches none).
- `sources/site/contact.html:13` — Has `<link rel="canonical" href="https://sotaresearch.org/contact.html">` only; no og:/twitter: tags.
- `live https://sotaresearch.org/research/token-sliding-distances/ lines 7-14` — Has canonical + og:type/site_name/url/title/description/image(+width/height/alt) + twitter:card/title/image, but no twitter:description.
- `sources/site/sitemap.xml` — 207 locs: 5 static pages + 202 research pages; 3 of the 5 static pages lack canonical tags.

## Reproduction

Fetch https://sotaresearch.org/about.html, /catalogue.html, /invitation.html, /contact.html, /index.html and a research page; grep the head for `<link rel="canonical"`, `og:`, and `twitter:`.

## Expected vs actual

| | |
|---|---|
| **Expected** | Every indexable HTML page has a self-referential canonical URL on https://sotaresearch.org plus matching og/twitter metadata where social sharing is intended; the research template includes twitter:description. |
| **Actual** | Catalogue/about/invitation lack canonical and social tags; contact lacks social tags; research pages lack twitter:description. |

## Proposed fix

Add a shared head block to the static-page template: page-specific canonical, og:type/url/title/description/image, twitter:card/title/description/image (e.g. 1200x630 sota-ring.png or page preview). Add twitter:description to the research page template. Avoid divergent canonical implementations with the ISSUE-024 redirect.

## Acceptance criteria

- [ ] Every page in sitemap.xml has a correct canonical link to https://sotaresearch.org/... .
- [ ] Sharing catalogue/about/invitation/contact URLs produces a controlled title, description and 1200x630 image, or the omission is explicitly documented.
- [ ] Research pages include twitter:description.

## Notes / uncertainty

Canonical portion overlaps ISSUE-024 (duplicate .web.app origin); social metadata is a separate template defect. CI-10/CS01-08 confirmed. Live static pages and research page match snapshot metadata.
