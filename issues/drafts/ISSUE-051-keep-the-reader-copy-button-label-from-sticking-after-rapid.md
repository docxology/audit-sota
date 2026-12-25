---
id: ISSUE-051
title: "Keep the reader Copy button label from sticking after rapid clicks"
severity: minor
priority: P3
category: site
labels: ["bug", "site"]
confidence: high
submit_ready: true
affected: ["https://sotaresearch.org/catalogue.html (reader #share button)", "sources/site/assets/actions.js:16-24", "sources/site/assets/reader.js:99", "sources/site/catalogue.html:129 (button #share with span aria-live)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-SITE-FRONTEND-10"]
---

## Summary

PaperActions.copy captures `old = btn.textContent` on every call, and the reader passes the `#share` live-region span as btn. Unlike a button, the span is not disabled while 'Copied' is showing; a second click within 1.5s captures the literal 'Copied' and restores it when the timer fires, leaving the label stuck on 'Copied' until the next click.

## Impact

Rapid clicks on a paper's share icon leave the accessible live region reading 'Copied' indefinitely, so screen-reader and sighted users receive a stale confirmation and cannot tell whether a later copy succeeded.

## Evidence

- `sources/site/assets/actions.js:16-24 (live identical)` — copy(btn,text): `const old=btn.textContent; ... btn.textContent='Copied'; btn.disabled=true; setTimeout(()=>{btn.textContent=old;btn.disabled=false;},1500);`
- `sources/site/assets/reader.js:99 (live identical)` — `el('share').onclick=()=>PaperActions.copy(el('share').lastElementChild,location.href);` passes the span, not the button.
- `sources/site/catalogue.html:129` — `<button id="share" aria-label="Copy link to paper" ...><svg ...></svg><span aria-live="polite"></span></button>`; only the span is passed to copy().
- `live asset hashes` — actions.js live hash 00b4bb8b... and reader.js live hash 0b087ed7... equal snapshots.

## Reproduction

In a browser where navigator.clipboard.writeText resolves, open a result in the reader and click the share icon twice within 1.5 seconds; wait 2 seconds. The button's span remains 'Copied' instead of returning to its original empty text.

## Expected vs actual

| | |
|---|---|
| **Expected** | After the confirmation timeout, the share control returns to its previous accessible state regardless of how many times it was clicked. |
| **Actual** | Rapid repeated clicks set old to 'Copied', so the final timer restores 'Copied'. |

## Proposed fix

Do not capture the label per call; use one module-level timer per control, clear any pending timeout before scheduling a new one, and store the original label (or pass the actual button element from reader.js and handle the span separately).

## Acceptance criteria

- [ ] Rapid double-clicking share leaves the visible/aria label in the original state after 1.5s.
- [ ] Copy failures still fall back to prompt().
- [ ] Other copy controls (citation, build commands, fetch) retain their current behavior.

## Notes / uncertainty

Only the share span is affected because button callers are disabled during the 1.5s window; still reproducible with clipboard permissions. Candidate cited catalogue.html:130-131; actual markup is line 129. Live assets match snapshot.
