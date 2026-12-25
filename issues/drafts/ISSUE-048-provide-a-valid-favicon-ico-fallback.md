---
id: ISSUE-048
title: "Provide a valid /favicon.ico fallback"
severity: minor
priority: P3
category: site
labels: ["bug", "site"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/favicon.ico (404)", "https://sotaresearch.org/assets/ring.svg (200 image/svg+xml)", "sources/site/index.html:25 and about/catalogue/contact/invitation.html:9 (only SVG icon declared)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SITE-FRONTEND-05"]
---

## Summary

The site declares an SVG icon but `/favicon.ico` returns HTTP 404 with an HTML error page. Browsers, bookmark tools and crawlers that request the conventional root icon get the Firebase 404; Safari and older clients do not always use `<link rel="icon" type="image/svg+xml">`.

## Impact

Low: users may see a missing/default favicon in bookmarks or older browsers; crawlers and tooling requesting /favicon.ico receive an HTML 404 rather than an icon.

## Evidence

- `curl -sSI https://sotaresearch.org/favicon.ico` — HTTP/2 404; content-type: text/html; charset=utf-8.
- `curl -sS -o /dev/null -w '%{http_code} %{content_type}\n' https://sotaresearch.org/assets/ring.svg` — 200 image/svg+xml.
- `sources/site/index.html:25 and other static pages line 9` — Only `<link rel="icon" type="image/svg+xml" href="assets/ring.svg">`; no .ico, PNG fallback or apple-touch-icon.
- `sources/site/MANIFEST.json` — favicon.ico fetch recorded status 404 (fetched 2026-12-25T01:33:32Z).

## Reproduction

Run `curl -sSI https://sotaresearch.org/favicon.ico`; returns HTTP 404 HTML. `/assets/ring.svg` returns 200 image/svg+xml.

## Expected vs actual

| | |
|---|---|
| **Expected** | `/favicon.ico` returns a valid icon (or a 30x redirect to the SVG/PNG icon). |
| **Actual** | HTTP 404 HTML page. |

## Proposed fix

Add a 32x32/48x48 `/favicon.ico` generated from the ring mark (or redirect `/favicon.ico` to `/assets/ring.svg` if acceptable to the maintainer); optionally add apple-touch-icon metadata.

## Acceptance criteria

- [ ] GET https://sotaresearch.org/favicon.ico returns 200 with image/x-icon, or a 30x redirect to an icon image.

## Notes / uncertainty

Low impact; the declared SVG favicon works in modern browsers. Live probe confirmed 404 and ring.svg 200.
