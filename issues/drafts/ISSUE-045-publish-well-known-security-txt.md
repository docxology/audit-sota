---
id: ISSUE-045
title: "Publish /.well-known/security.txt"
severity: minor
priority: P3
category: security
labels: ["security", "documentation"]
confidence: high
submit_ready: false
affected: ["https://sotaresearch.org/.well-known/security.txt (404)", "https://sotaresearch.org/security.txt (404)", "sources/site/MANIFEST.json (security.txt 404 entry)", "sources/site/network.txt:19-21 (no MX)"]
source_finding_ids: ["CR-15", "IE-PAR-05"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-06"]
---

## Summary

Both standard security.txt locations return 404 and the site publishes no vulnerability-disclosure contact or policy. This duplicates prior audit CR-15/IE-PAR-05; the live probe still shows 404. Choosing a monitored contact requires maintainer input because the domain has no MX record or published email.

## Impact

Security researchers or visitors who find a vulnerability have no standardized contact or policy; reports may go to the public issue tracker or nowhere. The absence also weakens the site's transparency for a service that collects contact-form data.

## Evidence

- `curl -sSI https://sotaresearch.org/.well-known/security.txt` — HTTP/2 404.
- `curl -sSI https://sotaresearch.org/security.txt` — HTTP/2 404.
- `sources/site/MANIFEST.json (security.txt entry)` — Fetch of https://sotaresearch.org/.well-known/security.txt recorded status 404, error 'HTTP Error 404: Not Found' (fetched 2026-12-25T01:33:33Z).
- `sources/site/network.txt:19-21` — MX section is empty; no email address on site; TXT only hosting-site=sotaresearch-org.

## Reproduction

Run `curl -sSI https://sotaresearch.org/.well-known/security.txt` and `/security.txt`; both return the Firebase 404 page.

## Expected vs actual

| | |
|---|---|
| **Expected** | A valid security.txt with Contact, Expires and Policy fields at /.well-known/security.txt. |
| **Actual** | No file is served at either standard location. |

## Proposed fix

Add `/.well-known/security.txt` with a monitored Contact (for example a GitHub private-vulnerability-reporting URL if enabled), an Expires date within one year, and Scope/Policy fields. A mailto contact requires a working address; no MX is configured.

## Acceptance criteria

- [ ] GET https://sotaresearch.org/.well-known/security.txt returns 200 text/plain with a working Contact field.
- [ ] The Contact channel is actually monitored and Expires is in the future.

## Notes / uncertainty

submit_ready false because choosing a monitored security contact requires maintainer input; there is currently no MX record or published email. Related but distinct from ISSUE-018 (repo SECURITY.md/issue templates). CR-15/IE-PAR-05 confirmed.
