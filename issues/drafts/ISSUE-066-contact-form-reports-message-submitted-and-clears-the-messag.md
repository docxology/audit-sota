---
id: ISSUE-066
title: "Contact form reports 'Message submitted' and clears the message on opaque HTTP errors"
severity: medium
priority: P2
category: site
labels: ["bug", "site", "contact", "privacy"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/contact.html", "https://sotaresearch.org/assets/contact.js:33-43", "https://docs.google.com/forms/d/e/1FAIpQLSeqZ7y20N4ciXonP4_Jd_Gxbahe4kY_T1Jj84h7N8My6YxCIg/formResponse"]
source_finding_ids: []
source_candidate_ids: ["SCISEC-02"]
---

## Summary

contact.js submits the name/email/message form to Google Forms using fetch(..., {mode:'no-cors'}). Browsers return an opaque response for that request: response.type is 'opaque', response.status is 0, and response.ok is false. Line 39 only throws when response.type !== 'opaque' && !response.ok, so every opaque response—including HTTP 4xx/5xx, a changed form endpoint, or a Google rejection/redirect—passes, lines 40-41 reset the form, and the UI displays 'Message submitted'. A failed submission is reported as success and the typed message is cleared.

## Impact

Users see 'Message submitted' and lose their typed message when Google rejects the form or an HTTP/network error returns an opaque response.

## Evidence

- `https://sotaresearch.org/assets/contact.js:33-41` — Comment: 'Google Forms returns an opaque cross-origin response. This status describes browser submission only, never storage or email delivery.' Code: fetch(form.action,{method:'POST',mode:'no-cors',credentials:'omit',referrerPolicy:'no-referrer',body,signal}); `if (response.type !== 'opaque' && !response.ok) throw Error('Submission failed'); form.reset(); report('submitted','Message submitted');`.
- `https://sotaresearch.org/contact.html:36,47-51` — Form action is the Google Forms formResponse endpoint; submit button starts disabled and is enabled by contact.js; noscript says 'Enable JavaScript to send a message.'
- `https://sotaresearch.org/assets/contact.js:50-51` — Only delayed/missing script is handled; no cross-origin status channel is available in no-cors mode.

## Reproduction

curl -sS https://sotaresearch.org/assets/contact.js | nl -ba | sed -n '32,43p'
In a browser at https://sotaresearch.org/contact.html, intercept the form fetch and resolve it with a standard opaque Response-like result ({type:'opaque', ok:false, status:0}) or point the form action at a URL returning HTTP 500, then submit: line 39 does not throw, form.reset() runs, and status shows 'Message submitted'.

## Expected vs actual

| | |
|---|---|
| **Expected** | Success is shown only after a verifiable response, or the UI explicitly says delivery could not be confirmed and preserves the user's message; a rejected POST must not be reported as sent. |
| **Actual** | Any opaque response is treated as success; form fields are reset and 'Message submitted' is displayed even if Google rejected the POST. |

## Proposed fix

Preferred: post to a same-origin endpoint (e.g., Cloud Function/Worker) that validates and forwards to Google Forms and returns a measurable 2xx/4xx status; show success only on 2xx. If keeping the no-cors Google Forms POST, do not clear the fields and replace the success message with accurate wording such as 'Submission sent; delivery could not be confirmed' for opaque responses, and keep the existing error path for network/abort failures. Add a test mocking opaque/400/500/network cases.

## Acceptance criteria

- [ ] A mocked Google rejection or HTTP 500 does not display 'Message submitted' and does not clear the message.
- [ ] A verified successful submission shows success only after a readable 2xx response (or accurately qualifies opaque delivery).
- [ ] Network failure/timeout still preserves the message and shows the existing error state.
- [ ] No regression in required name/email/message validation.
