---
id: ISSUE-002
title: "Disclose the method, model, and human-oversight boundary behind the autonomy claim"
severity: major
priority: P1
category: docs
labels: ["documentation", "transparency", "governance"]
confidence: high
submit_ready: true
affected: ["README.md:16", "sources/site/about.html:35-36", "sources/site/index.html:13", "README.md history dc2042a -> 99d5fe0 (initial 'assembled and reviewed' wording replaced)", "all site pages (sitemap: 5 static pages + 202 research pages; no methodology page)"]
source_finding_ids: ["SE-03", "MS-CS2-08", "RM-09", "SAT1-03"]
source_candidate_ids: ["FRESH-OPS-GOV-07"]
---

## Summary

The README states that 'Continuable Intelligence autonomously produces mathematical proofs' and the site headlines 'Autonomous mathematical research' and 'Our goal is fully autonomous mathematical research', but no public artifact describes the system/model, human-review stage, autonomy boundary, failure modes, or evaluation. The first README said results were 'assembled and reviewed' in a 24-hour session; that sentence was replaced on 4 December without a replacement methodology disclosure.

## Impact

The headline autonomy claim is the project's main trust proposition for readers, citers and reporters. Without a method or oversight disclosure, readers cannot tell what was automated versus human-reviewed, what failure rate to expect, or how corrections are handled; the missing methodology makes the claim unverifiable from public artifacts.

## Evidence

- `README.md:16 (fa9259a)` — Exact sentence: 'Continuable Intelligence autonomously produces mathematical proofs.'
- `sources/site/about.html:35-36` — 'Our goal is fully autonomous mathematical research.' and 'We are building Continuable Intelligence to pose its own questions, formulate conjectures and pursue new lines of inquiry...'
- `sources/site/index.html:13` — og:title content is 'Autonomous mathematical research'.
- `git show dc2042a:README.md; git diff dc2042a 99d5fe0 -- README.md` — dc2042a: 'We assembled and reviewed 45 mathematical results in a single 24-hour research session with Continuable Intelligence...'; 99d5fe0 (2026-12-04) replaces that paragraph with the publication log and 'Every result in this collection was obtained autonomously by Continuable Intelligence...'.
- `git ls-tree at fa9259a and sources/site/sitemap.xml` — Outside problems/ only README.md, .gitignore, .github/workflows/lean.yml; sitemap has 5 static pages + 202 research pages; no methodology/model/oversight/failure/evaluation page.

## Reproduction

Read README.md:16 and https://sotaresearch.org/about.html lines 35-36; run `git diff dc2042a 99d5fe0 -- README.md` in a clone; search the repository and all sitemap pages for method/model/oversight/limitations/evaluation text.

## Expected vs actual

| | |
|---|---|
| **Expected** | A concise public methodology statement identifies the system/model and version where appropriate, human roles and review stage, what 'autonomous' means in practice, known failure modes, and correction policy; README and About use consistent qualified claims. |
| **Actual** | Unqualified autonomy/autonomous-proof claims with no method or oversight disclosure; initial 'assembled and reviewed' wording is neither restored nor explained. |

## Proposed fix

Publish a Methodology/About section or linked page covering the pipeline, models/tools, human review and validation steps (including the initial review stage), the autonomy boundary, failure rate/limitations, and correction process. Align README.md:16, about.html:35-36 and index metadata with it, and either restore the initial 'reviewed' statement or explain the change and current review process.

## Acceptance criteria

- [ ] A public methodology page or section identifies the system/model, human oversight, and the autonomy boundary.
- [ ] README and About use consistent, qualified wording.
- [ ] The initial 'assembled and reviewed' statement is restored or its removal and current equivalent are explained.

## Notes / uncertainty

Repo+site issue. Framed strictly as a missing-disclosure/transparency defect, not an intent claim or assertion about the internal pipeline. Candidate listed medium; red-team SE-03/OS-18 canonical severity is high because autonomy is the project's headline trust claim, so rated major here. Duplicate OS-18. Broader identity/governance findings MS-CS2-08/RM-09/SAT1-03 also touch this disclosure gap.
