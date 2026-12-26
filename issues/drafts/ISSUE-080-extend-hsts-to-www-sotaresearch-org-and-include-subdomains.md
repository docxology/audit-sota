---
id: ISSUE-080
title: "Extend HSTS to www.sotaresearch.org and include subdomains"
severity: minor
priority: P2
category: security
labels: ["security", "site", "headers"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/", "https://www.sotaresearch.org/", "http://www.sotaresearch.org/", "https://sotaresearch-org.web.app/ (comparison)"]
source_finding_ids: []
source_candidate_ids: ["SCISEC-03"]
---

## Summary

The canonical apex sends Strict-Transport-Security: max-age=31556926 without includeSubDomains or preload. https://www.sotaresearch.org/ is a live 301 to the apex but sends no HSTS header at all, and http://www.sotaresearch.org/ redirects to https://www.sotaresearch.org/ rather than directly to the canonical host. A visitor who first reaches www over HTTP therefore gets no HSTS upgrade/protection on that hop or subsequent http://www requests. The 31556926 max-age is one year and web.app sends includeSubDomains; preload, so policies are inconsistent across hosts.

## Impact

Visitors who start on www over HTTP or HTTPS lack HSTS protection and a single-hop canonical redirect; subdomains are not covered by a preload-eligible policy.

## Evidence

- `curl -sSI https://sotaresearch.org/ | grep -i strict-transport-security` — strict-transport-security: max-age=31556926 (no includeSubDomains, no preload).
- `curl -sSI https://www.sotaresearch.org/` — HTTP/2 301, location: https://sotaresearch.org/; headers include referrer-policy and x-content-type-options but no strict-transport-security.
- `curl -sS -D - http://www.sotaresearch.org/ -o /dev/null` — HTTP/1.1 301 Moved Permanently, Location: https://www.sotaresearch.org/ (not directly https://sotaresearch.org/), no HSTS.
- `curl -sSI https://sotaresearch-org.web.app/ | grep -i strict-transport-security` — strict-transport-security: max-age=31556926; includeSubDomains; preload.

## Reproduction

curl -sSI https://sotaresearch.org/ | grep -i strict-transport-security
curl -sSI https://www.sotaresearch.org/ | grep -iE '^HTTP/|^location:|^strict-transport-security:'
curl -sS -D - -o /dev/null http://www.sotaresearch.org/ | sed -n '1,12p'

## Expected vs actual

| | |
|---|---|
| **Expected** | Canonical apex HSTS includes includeSubDomains (and preload where appropriate), and www responses carry HSTS or HTTP www redirects directly to https://sotaresearch.org/ in a single hop; all live subdomains are HTTPS-only. |
| **Actual** | Apex lacks includeSubDomains; https://www responds no HSTS; http://www redirects to https://www; www is not covered by a preload-eligible policy. |

## Proposed fix

After confirming every live subdomain is HTTPS-only, set Strict-Transport-Security: max-age=31556926; includeSubDomains; preload on both apex and www responses (or at least includeSubDomains on apex plus HSTS on www). Configure the HTTP www redirect to target https://sotaresearch.org/ directly and verify HSTS with curl. Re-check after retiring or redirecting the duplicate web.app origin.

## Acceptance criteria

- [ ] curl shows Strict-Transport-Security with includeSubDomains on https://sotaresearch.org and https://www.sotaresearch.org.
- [ ] http://www.sotaresearch.org/ redirects directly to https://sotaresearch.org/ (one hop) with no plaintext content served.
- [ ] No live subdomain breaks under includeSubDomains; preload submission only if intended.
