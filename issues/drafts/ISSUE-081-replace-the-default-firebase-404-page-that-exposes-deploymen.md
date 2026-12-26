---
id: ISSUE-081
title: "Replace the default Firebase 404 page that exposes deployment troubleshooting and loads Google Fonts"
severity: minor
priority: P2
category: site
labels: ["bug", "site", "privacy", "accessibility"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/does-not-exist-scisec", "https://sotaresearch-org.web.app/does-not-exist-scisec", "https://sotaresearch.org/404.html", "https://sotaresearch.org/favicon.ico", "https://sotaresearch.org/.well-known/security.txt"]
source_finding_ids: []
source_candidate_ids: ["SCISEC-01"]
---

## Summary

Any missing path on either origin returns Firebase Hosting's default 21,376-byte 'Page Not Found' page. That page tells visitors 'You may have deployed the wrong directory for your application. Check your firebase.json...', links to firebase.google.com, loads a Roboto stylesheet from fonts.googleapis.com (no consent gate), lacks an html lang attribute, and offers no route back to the site. This is the response for every typo, including /favicon.ico and security.txt probes.

## Impact

Visitors hitting any missing URL see deployment troubleshooting and an unbranded third-party page instead of site navigation; Google Fonts loads without consent and the page lacks language metadata.

## Evidence

- `https://sotaresearch.org/does-not-exist-scisec` — HTTP/2 404, content-type text/html; charset=utf-8, content-length 21376, body sha256 a5209717d04e1213c517d38211b545d82963a4880c6524eb29713b8c4972df36.
- `https://sotaresearch-org.web.app/does-not-exist-scisec` — HTTP/2 404 with identical 21376-byte body sha256 a5209717d04e1213c517d38211b545d82963a4880c6524eb29713b8c4972df36.
- `https://sotaresearch.org/does-not-exist-scisec body` — Contains 'Page Not Found', 'This file does not exist...', 'You may have deployed the wrong directory for your application. Check your firebase.json and make sure the public directory is pointing to a directory that contains an index.html file.', 'You can also add a 404.html...'; head has <html> without lang and <link href='https://fonts.googleapis.com/css?family=Roboto'>; anchor href https://firebase.google.com.
- `https://sotaresearch.org/favicon.ico and /.well-known/security.txt` — Both return HTTP 404 with the same 21376-byte default Firebase page.

## Reproduction

curl -sS -D - https://sotaresearch.org/does-not-exist-scisec | sed -n '1,12p'
curl -sS https://sotaresearch.org/does-not-exist-scisec | grep -nE '<html|fonts.googleapis|deployed the wrong|firebase.google|Page Not Found'
Repeat against https://sotaresearch-org.web.app/does-not-exist-scisec.

## Expected vs actual

| | |
|---|---|
| **Expected** | A branded, accessible 404 page served with HTTP 404 and no third-party font request: <!doctype html><html lang="en">, charset/viewport, local or system fonts, site header and links to home/catalogue, no deployment troubleshooting text. |
| **Actual** | Default Firebase error page with maintainer deployment instructions, external Google Fonts, firebase.google.com link, no lang attribute, and no site navigation; identical on both origins. |

## Proposed fix

Add a static 404.html to the Firebase Hosting deployment with lang="en", charset/viewport, self-hosted/inline CSS (remove fonts.googleapis.com), minimal site header/footer and links to / and /catalogue.html. Configure Firebase Hosting to use it for not-found routes. Verify it is CSP-compatible once the security-header gap is addressed and that security.txt/privacy/terms still return their intended 404s without rendering the deployment text. Confirm on both canonical and web.app origins, or retire the web.app origin.

## Acceptance criteria

- [ ] Missing URL returns HTTP 404 with the custom branded page and <html lang="en">.
- [ ] Response and page contain no fonts.googleapis.com or firebase.google.com deployment-troubleshooting text.
- [ ] Custom page links to the catalogue/home and does not require third-party requests.
- [ ] Verified on both https://sotaresearch.org and https://sotaresearch-org.web.app.
