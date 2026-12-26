---
id: ISSUE-022
title: "Add a non-endorsement and correction/removal notice to the 169-name author index"
severity: minor
priority: P3
category: site
labels: ["site", "attribution", "privacy"]
confidence: high
submit_ready: true
affected: ["sources/site/invitation.html:35-49", "README.md:477-481", "https://sotaresearch.org/invitation.html"]
source_finding_ids: ["SE-09"]
source_candidate_ids: ["FRESH-OPS-GOV-11"]
---

## Summary

The site and README list 169 mathematicians whose questions inspired the collection and invite them to correspond, but there is no statement that the listing implies no endorsement or collaboration, and no specific removal/opt-out mechanism beyond the general contact and GitHub links. The invitation page has only an ambiguity note ('Names follow the printed credits. The same initials and surname may refer to different people.').

## Impact

Listing names derived from cited papers could be misread as endorsement or involvement. A named mathematician who wants a correction or removal has no specific stated path. The names are public scholarly authors; this is a framing and removal-process issue.

## Evidence

- `https://sotaresearch.org/invitation.html` — 'To the mathematicians whose questions inspired this collection' / 'If you recognize a question from your work...' / 'Index of names 169'; only caveat 'Names follow the printed credits. The same initials and surname may refer to different people.'
- `grep for non-endorsement/removal/consent on https://sotaresearch.org/invitation.html and https://sotaresearch.org/about.html` — No matches.
- `README.md:479-481` — Names paragraph says 'These results answer or advance questions posed in the work of the mathematicians listed below' and 'Open an issue in this repository to reach us' but has no endorsement disclaimer.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
curl -sSL https://sotaresearch.org/invitation.html | grep -oiE 'non.?endorsement|endorse|remov|opt.?out|consent|correction|Names follow[^<]*'
sed -n '477,481p' README.md
```

## Expected vs actual

| | |
|---|---|
| **Expected** | A clear statement that listing names from cited literature does not imply endorsement or involvement, a statement of how names are derived, and a specific correction/removal request path. |
| **Actual** | Only the initials/surname ambiguity note is present; no non-endorsement or removal notice. |

## Proposed fix

Add a short notice near the index and README author list: names are taken from published citations, imply no endorsement or collaboration, and can be corrected or removed via the contact form or an issue. Specify the removal process explicitly.

## Acceptance criteria

- [ ] A non-endorsement notice appears on the invitation page and README.
- [ ] A correction/removal request path is specified.
- [ ] The source of the names (paper credits) is stated.

## Notes / uncertainty

The invitation page already disclaims identity resolution but not endorsement, so the non-endorsement gap remains. Names are public scholarly authors; no private data is involved.
