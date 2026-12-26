---
id: ISSUE-019
title: "Add CSP, frame-ancestors/X-Frame-Options and Permissions-Policy headers"
severity: medium
priority: P2
category: security
labels: ["security", "site"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/* and https://sotaresearch-org.web.app/* response headers (Referrer-Policy, HSTS, X-Content-Type-Options only)", "https://sotaresearch.org/assets/visits.js:32-40,60-64 (consent-gated googletagmanager)", "https://sotaresearch.org/contact.html:36 (form-action docs.google.com)", "https://sotaresearch.org/catalogue.html:11,17 (first-party KaTeX assets)"]
source_finding_ids: ["CR-08", "SE-06"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-04"]
---

## Summary

Live responses on both origins carry Referrer-Policy, HSTS and X-Content-Type-Options but no Content-Security-Policy, no X-Frame-Options/frame-ancestors and no Permissions-Policy. The site renders generated HTML via innerHTML (with escaping), loads first-party JS plus consent-gated googletagmanager, and posts a contact form to Google Forms; a framing/XSS defense layer is missing.

## Impact

Visitors, especially those submitting the contact form, lack clickjacking and script-injection defense-in-depth; any future injection flaw or third-party compromise has fewer browser-enforced limits. The gap affects the PII contact surface on both public origins.

## Evidence

- `curl -sSI https://sotaresearch.org/ | tr -d '\r' | grep -iE 'HTTP/|content-security|x-frame|permissions-policy|referrer-policy|strict-transport|x-content-type'` — HTTP/2 200; `referrer-policy: strict-origin-when-cross-origin`; `strict-transport-security: max-age=31556926`; `x-content-type-options: nosniff`; no CSP, X-Frame-Options or Permissions-Policy.
- `curl -sSI https://sotaresearch-org.web.app/` — Same three security headers plus `strict-transport-security: max-age=31556926; includeSubDomains; preload`; no CSP, X-Frame-Options or Permissions-Policy.
- `https://sotaresearch.org/assets/visits.js:32-40,60-64` — Consent defaults to denied and the Google tag script (`https://www.googletagmanager.com/gtag/js?id=...`) is appended dynamically only after opt-in.
- `https://sotaresearch.org/contact.html:36` — Form posts to `https://docs.google.com/forms/d/e/.../formResponse`; `form-action` must allow `docs.google.com`.
- `https://sotaresearch.org/catalogue.html:11,17` — Loads first-party `assets/katex/katex.min.css` and `assets/katex/katex.min.js`; CSP rules must allow those scripts/styles and any KaTeX font files.
- The static HTML contains no inline script blocks or inline event handlers; scripts are first-party files plus the consent-gated Google tag.

## Reproduction

```sh
for host in sotaresearch.org sotaresearch-org.web.app; do
  echo "== $host"
  curl -sSI "https://$host/" | tr -d '\r' | grep -iE 'HTTP/|content-security|x-frame|permissions-policy|referrer-policy|strict-transport|x-content-type'
done
curl -sS https://sotaresearch.org/assets/visits.js | sed -n '32,40p;60,64p'
curl -sS https://sotaresearch.org/contact.html | grep -n '<form'
curl -sS https://sotaresearch.org/catalogue.html | sed -n '11p;17p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Responses include a restrictive CSP (at least frame-ancestors 'none'), X-Frame-Options DENY or equivalent, and a Permissions-Policy disabling unused features (camera, microphone, geolocation). |
| **Actual** | None of those headers is present on either origin. |

## Proposed fix

Add headers in Firebase Hosting configuration: `X-Frame-Options: DENY` and/or CSP `frame-ancestors 'none'`; CSP with `default-src 'self'`, `script-src 'self' https://www.googletagmanager.com` (loaded only after consent), `style-src 'self' 'unsafe-inline'` only if required by inline style/SVG, `img-src 'self' data:`, `connect-src` to GA endpoints, `form-action 'self' https://docs.google.com`, `frame-ancestors 'none'`; `Permissions-Policy: camera=(), microphone=(), geolocation=()`. Roll CSP out in report-only mode first and verify the consent tag, KaTeX fonts, reader, privacy modal and contact POST. Avoid `script-src 'unsafe-inline'` if possible (no inline script blocks or inline handlers were found).

## Acceptance criteria

- [ ] CSP, X-Frame-Options (or frame-ancestors) and Permissions-Policy are present on both origins.
- [ ] Catalogue reader, comparison, KaTeX fonts, privacy modal and consent-gated Google tag work with no CSP violations.
- [ ] Contact form POST to docs.google.com still succeeds.

## Notes / uncertainty

Verified live on 2026-12-26: both origins return HTTP 200 with only Referrer-Policy, HSTS and X-Content-Type-Options; no CSP, X-Frame-Options/frame-ancestors or Permissions-Policy. Escaping and a protocol allowlist are already present; no full XSS-sink audit was repeated. Static hosting and no auth/pre-consent reduce exploitability; medium is defensible for the PII contact surface. The site's security.txt gap is tracked separately.
