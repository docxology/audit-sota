---
id: ISSUE-023
title: "Publish a standalone privacy policy and terms page with controller, retention, and contact details"
severity: medium
priority: P2
category: site
labels: ["site", "legal", "privacy"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/assets/visits.js:92-115 (only privacy notice is a JS-injected modal)", "https://sotaresearch.org/contact.html:36-45 (Google Forms POST of name/email/message)", "DNS for sotaresearch.org: MX empty; TXT only hosting-site=sotaresearch-org", "https://sotaresearch.org/privacy, /privacy.html, /terms, /terms.html (all 404)", "all five static site pages (no privacy/terms footer link)"]
source_finding_ids: ["SE-05", "SE-06", "IE-PAR-05"]
source_candidate_ids: ["FRESH-OPS-GOV-12"]
---

## Summary

Privacy disclosures exist only inside a JavaScript "Privacy & cookies" modal; there is no standalone `/privacy` or `/terms` page and no footer link. The modal states 30-day hosting-log retention and Google Forms handling, but does not identify a data controller/legal entity, jurisdiction/legal basis, or contact-submission retention; contact depends on a Google Form while the domain has no MX records.

## Impact

Readers submitting name, email and message through the Google Form, and anyone subject to EU/UK-style transparency expectations, cannot find a stable policy, controller identity, retention period or deletion/rights process. The missing terms page also leaves reuse and service terms unstated on the site.

## Evidence

- `curl -sI https://sotaresearch.org/privacy`, `/privacy.html`, `/terms`, `/terms.html` — all return HTTP 404.
- `https://sotaresearch.org/assets/visits.js:86,92-115` — Injects a "Privacy & cookies" button and dialog; discloses hosting-log fields/30-day retention, optional GA4, and Google Forms contact handling, but names no controller/legal entity, legal basis/jurisdiction, or contact-submission retention; the panel is not linked from static HTML.
- `https://sotaresearch.org/contact.html:36-45` — Form posts name, email and required message (max 6000) to `https://docs.google.com/forms/d/e/1FAIpQLSeqZ7y20N4ciXonP4_Jd_Gxbahe4kY_T1Jj84h7N8My6YxCIg/formResponse`.
- `dig +short MX sotaresearch.org` — empty; `dig +short TXT sotaresearch.org` — only `"hosting-site=sotaresearch-org"`; no email channel.
- `curl -sS https://sotaresearch.org/{index,about,catalogue,invitation,contact}.html | grep -inE 'privacy|terms|license'` — no matches; footers contain only wordmark/back/catalogue controls.

## Reproduction

```sh
for p in /privacy /privacy.html /terms /terms.html; do
  printf '%s ' "$p"; curl -sI "https://sotaresearch.org$p" | head -1
done
curl -sS https://sotaresearch.org/assets/visits.js | sed -n '86p;92,115p'
curl -sS https://sotaresearch.org/contact.html | sed -n '36,45p'
dig +short MX sotaresearch.org
dig +short TXT sotaresearch.org
for p in index about catalogue invitation contact; do
  echo "== $p"; curl -sS "https://sotaresearch.org/$p.html" | grep -inE 'privacy|terms|license'
done
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Stable `/privacy` and `/terms` URLs linked from every page footer, naming the data controller/operator, contact channel, retention periods (including contact submissions), legal basis/jurisdiction and third-party processors (Google Forms, GA4, Firebase); note if no email/MX exists. |
| **Actual** | Only an in-page modal; no controller, no contact-submission retention, no terms page, no footer link and no MX-based email contact. |

## Proposed fix

Create standalone `/privacy.html` and `/terms.html`, link them in every footer and from the modal, identify the operator/controller (which may be a pseudonymous project or individual), state contact-submission retention/deletion, legal basis/jurisdiction and rights process, disclose Google Forms/Firebase/GA4 processing, and add a monitored mailbox/MX or explicitly state that the form is the sole channel. Keep reuse/licensing terms consistent with the repository's LICENSE and reuse-terms work.

## Acceptance criteria

- [ ] Privacy and terms pages are reachable from every static page footer and from the privacy modal.
- [ ] Controller identity, contact mechanism, and contact-form retention/deletion are stated.
- [ ] The privacy page matches actual analytics/contact behavior and lists third-party processors.

## Notes / uncertainty

Site issue. Verified live on 2026-12-26: `/privacy`, `/privacy.html`, `/terms` and `/terms.html` return 404; the privacy modal matches the described text; MX is empty and TXT contains only `hosting-site=sotaresearch-org`. Controller identity may be pseudonymous; a named responsible party/process is still needed for compliance-grade transparency. Consent engineering (opt-in, GPC/DNT, no ads) is strong, but legal transparency remains incomplete; EU/UK framing should remain conditional.
