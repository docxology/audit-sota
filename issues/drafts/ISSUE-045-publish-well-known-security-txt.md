---
id: ISSUE-045
title: "Publish /.well-known/security.txt"
severity: minor
priority: P3
category: security
labels: ["security", "documentation"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/.well-known/security.txt (404)", "https://sotaresearch.org/security.txt (404)", "sources/site/MANIFEST.json (security.txt 404 entry)", "sources/site/network.txt:19-21 (no MX)"]
source_finding_ids: ["CR-15", "IE-PAR-05"]
source_candidate_ids: ["FRESH-SITE-FRONTEND-06"]
---

## Summary

Both standard security.txt locations return 404 and the repository has no SECURITY.md, so the project publishes no vulnerability-disclosure contact or policy. The live site has no published email address or MX record; its contact page uses a Google Form. Choosing a monitored contact (or enabling GitHub private vulnerability reporting) requires maintainer action.

## Impact

Security researchers or visitors who find a vulnerability have no standardized contact or policy; reports may go to the public issue tracker or nowhere. The absence also weakens transparency for a service that collects contact-form data.

## Evidence

- `curl -sS -o /dev/null -w '%{http_code}\n' https://sotaresearch.org/.well-known/security.txt` — 404 (HTML default Firebase page, not a security policy).
- `curl -sS -o /dev/null -w '%{http_code}\n' https://sotaresearch.org/security.txt` — 404.
- `curl -sS -o /dev/null -w '%{http_code}\n' https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/main/SECURITY.md` — 404; the repository has no SECURITY.md.
- `https://sotaresearch.org/contact.html` — only a Google Forms POST; no mailto link or published email address.
- `dig +short MX sotaresearch.org` — no MX record (checked 2026-12-26), so a mailto contact cannot currently be used.

## Reproduction

curl -sS -o /dev/null -w '%{http_code}\n' https://sotaresearch.org/.well-known/security.txt
curl -sS -o /dev/null -w '%{http_code}\n' https://sotaresearch.org/security.txt
curl -sS -o /dev/null -w '%{http_code}\n' https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/main/SECURITY.md
curl -sS https://sotaresearch.org/contact.html | grep -nE 'mailto:|action='
dig +short MX sotaresearch.org

## Expected vs actual

| | |
|---|---|
| **Expected** | A valid security.txt with Contact, Expires and Policy fields at `/.well-known/security.txt`, pointing to a monitored disclosure channel. |
| **Actual** | No file is served at either standard location; the repository has no SECURITY.md; the site publishes no email address and the domain has no MX record. |

## Proposed fix

Enable GitHub private vulnerability reporting for the repository (or designate a monitored contact), then publish `/.well-known/security.txt` with Contact set to that URL or address, an Expires date within one year, and Canonical and Policy fields. A mailto contact requires a working address; no MX is configured today. Optionally add a repository SECURITY.md pointing to the same channel.

## Acceptance criteria

- [ ] GET https://sotaresearch.org/.well-known/security.txt returns 200 text/plain with valid Contact, Expires, Canonical and Policy fields.
- [ ] The Contact channel is actually monitored and Expires is in the future.
- [ ] The repository SECURITY.md or site documents the same disclosure channel.

## Notes / uncertainty

Choosing a monitored security contact or enabling private vulnerability reporting requires maintainer input; there is currently no MX record or published email on the site. This issue concerns the site/repository vulnerability-disclosure surface and is distinct from general contribution templates and governance files.
