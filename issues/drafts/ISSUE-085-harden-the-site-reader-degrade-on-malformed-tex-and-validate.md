---
id: ISSUE-085
title: "Harden the site reader: degrade on malformed TeX and validate external link schemes"
severity: minor
priority: P3
category: site
labels: ["site", "security", "bug"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/assets/publication.js:5-6,10,26-29", "https://sotaresearch.org/assets/catalogue.js:178"]
source_finding_ids: ["CI-12"]
source_candidate_ids: ["W2-MATH-08"]
---

## Summary

publication.js calls KaTeX renderToString with throwOnError:true, unlike catalogue.js which uses throwOnError:false, so any malformed TeX in a record would abort the reader panel. Its external() helper interpolates a URL into href with HTML escaping only, without the http/https scheme check applied by prose() to inline Markdown links.

## Impact

A future malformed formula could break the reader for a record, and any non-http(s) URL reaching external() would render an unsafe link; current data has no malformed TeX or hostile URLs, so this is hardening.

## Evidence

- `publication.js:10` — mathlib.renderToString(tex,{trust:false,throwOnError:true,displayMode:block})
- `catalogue.js:178` — katex.render(part, span, {throwOnError:false, trust:false});
- `publication.js:5-6` — external(url,label,cls='') returns `<a class="${cls}" href="${esc(url)}" ...>` with no URL scheme validation.
- `publication.js:26-28` — prose() constructs new URL(path, base) and throws Error('Unsupported reference') unless protocol is https: or http:.

## Reproduction

curl -s https://sotaresearch.org/assets/publication.js | sed -n '5,11p;22,30p'
curl -s https://sotaresearch.org/assets/catalogue.js | sed -n '176,179p'

## Expected vs actual

| | |
|---|---|
| **Expected** | Malformed TeX renders an error placeholder without aborting the panel, and external link helpers enforce http/https (or explicit allowed relative forms) before building href. |
| **Actual** | throwOnError:true can abort the panel; external() accepts arbitrary URL strings with HTML escaping only. |

## Proposed fix

Use throwOnError:false with an error placeholder or wrap math() in try/catch; validate `new URL(url, location.href)` protocol in external() to http/https (or explicit relative paths); add JS tests for both.

## Acceptance criteria

- [ ] A malformed TeX string renders an error placeholder without throwing.
- [ ] external() rejects non-http(s) schemes such as javascript: while keeping expected links working.
- [ ] Existing catalogue rendering is unaffected.
