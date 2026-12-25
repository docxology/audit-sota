---
id: ISSUE-019
title: "Add CSP, frame-ancestors/X-Frame-Options and Permissions-Policy headers"
severity: medium
priority: P2
category: security
labels: ["security", "site"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/*", "https://sotaresearch-org.web.app/*", "sources/site/MANIFEST.json headers (only Referrer-Policy, HSTS, X-Content-Type-Options)", "sources/site/assets/visits.js:60-64 (consent-gated googletagmanager)", "sources/site/contact.html:36 (form-action docs.google.com)"]
source_finding_ids: ["CR-08", "SE-06"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-04"]
---

## Summary

Live responses on both origins carry Referrer-Policy, HSTS and X-Content-Type-Options but no Content-Security-Policy, no X-Frame-Options/frame-ancestors and no Permissions-Policy. The site renders generated HTML via innerHTML (with escaping), loads first-party JS plus consent-gated googletagmanager, and posts a contact form to Google Forms; a framing/XSS defense layer is missing.

## Impact

Visitors, especially those submitting the contact form, lack clickjacking and script-injection defense-in-depth; any future injection flaw or third-party compromise has fewer browser-enforced limits. The gap affects the PII contact surface on both public origins.

## Evidence

- `curl -sSI https://sotaresearch.org/ | tr -d '\r' | grep -iE 'HTTP/|content-security|x-frame|permissions-policy|referrer-policy|strict-transport|x-content-type'` — HTTP/2 200; referrer-policy: strict-origin-when-cross-origin; strict-transport-security: max-age=31556926; x-content-type-options: nosniff; no CSP, X-Frame-Options or Permissions-Policy.
- `curl -sSI https://sotaresearch-org.web.app/` — Same three security headers plus strict-transport-security: max-age=31556926; includeSubDomains; preload; no CSP, X-Frame-Options or Permissions-Policy.
- `sources/site/assets/visits.js:60-64` — Google tag script (https://www.googletagmanager.com/gtag/js?id=...) is appended dynamically only after opt-in; consent default is denied (lines 35-41).
- `sources/site/contact.html:36` — Form posts to https://docs.google.com/forms/d/e/.../formResponse; form-action must allow docs.google.com.
- `sources/site/MANIFEST.json index.html headers` — Captured headers show the same three security headers on the custom domain; no CSP/XFO/Permissions-Policy.

## Reproduction

Run `curl -sSI https://sotaresearch.org/` and `curl -sSI https://sotaresearch-org.web.app/`; inspect response headers for Content-Security-Policy, X-Frame-Options/frame-ancestors and Permissions-Policy.

## Expected vs actual

| | |
|---|---|
| **Expected** | Responses include a restrictive CSP (at least frame-ancestors 'none'), X-Frame-Options DENY or equivalent, and a Permissions-Policy disabling unused features (camera, microphone, geolocation). |
| **Actual** | None of those headers is present on either origin. |

## Proposed fix

Add headers in Firebase Hosting configuration (or a _headers-equivalent): X-Frame-Options: DENY and/or CSP frame-ancestors 'none'; CSP with default-src 'self', script-src 'self' https://www.googletagmanager.com (loaded only after consent), style-src 'self' 'unsafe-inline' only if required by inline style/SVG, img-src 'self' data:, connect-src to GA endpoints, form-action 'self' https://docs.google.com, frame-ancestors 'none'; Permissions-Policy: camera=(), microphone=(), geolocation=(). Roll CSP out in report-only mode first and verify the consent tag, KaTeX fonts, reader, privacy modal and contact POST. Avoid script-src 'unsafe-inline' if possible (only inline script is JSON data; no inline handlers found).

## Acceptance criteria

- [ ] CSP, X-Frame-Options (or frame-ancestors) and Permissions-Policy are present on both origins.
- [ ] Catalogue reader, comparison, KaTeX fonts, privacy modal and consent-gated Google tag work with no CSP violations.
- [ ] Contact form POST to docs.google.com still succeeds.

## Notes / uncertainty

Red-team CR-08/SE-06 confirmed; escaping and protocol allowlist are real mitigations and no full XSS-sink audit was repeated. Static hosting and no auth/pre-consent reduce exploitability; medium is defensible for the PII contact surface. Related but distinct from ISSUE-045 (security.txt) and ISSUE-018 (repo SECURITY.md).
