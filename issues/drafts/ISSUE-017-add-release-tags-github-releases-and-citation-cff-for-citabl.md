---
id: ISSUE-017
title: "Add release tags, GitHub Releases and CITATION.cff for citable catalogue snapshots"
severity: medium
priority: P2
category: release-history
labels: ["release-history", "metadata", "citations"]
confidence: high
submit_ready: true
affected: ["README.md:7-14,473-475", "sources/github/tags.json", "sources/github/releases.json", "repository git tags (none)", "GitHub Releases (none)", "CITATION.cff (absent)"]
source_finding_ids: ["MS-CS2-07", "IE-PAR-02", "SE-10", "LV-12"]
source_candidate_ids: ["FRESH-OPS-GOV-09", "FRESH-LEAN-CI-16"]
---

## Summary

The repository has no git tags and no GitHub Releases (the GitHub tags and releases APIs return empty lists) and the root tree has no CITATION.cff. The publication log's four rows are plain text and the citation guidance only says to include 'the Git commit you checked', so readers must discover the commit for each publication wave manually.

## Impact

Catalogue snapshots cannot be cited or checked by immutable release identity; GitHub's citation feature has no metadata, and publication dates cannot be resolved without history inspection.

## Evidence

- `git tag -l and git ls-remote --tags origin` — Empty output; no local or remote tags.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/tags and .../releases` — Both return empty lists.
- `README.md:7-14` — Four-row publication log with no links to tags/releases.
- `README.md:473-475` — 'Cite the research note by SOTA PROJECT under its title and include the Git commit you checked.'
- `root tree` — No CITATION.cff.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git tag -l; git ls-remote --tags origin; test -f CITATION.cff || echo 'CITATION.cff absent'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/tags --jq length
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/releases --jq length
sed -n '7,14p;473,475p' README.md
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each publication-log row maps to an immutable tag or GitHub Release (with commit SHA and result list), and a valid CITATION.cff describes the preferred citation. |
| **Actual** | No tags, releases or CITATION.cff exist; publication dates cannot be resolved to immutable identifiers without inspecting history. |

## Proposed fix

Create annotated tags and/or GitHub Releases at the publication commits (including the withdrawn 21 December release and the current 23 December snapshot), link them from the README publication log, and add CITATION.cff with the preferred citation/author information. Use the tags in citation instructions.

## Acceptance criteria

- [ ] At least one annotated tag and GitHub Release exists for the current catalogue snapshot, with linked commit SHA and release notes.
- [ ] Each public publication row maps to a tag or release, or the README explains why none is used.
- [ ] CITATION.cff is present and valid and matches the defined author identity.
- [ ] README citation instructions reference the tag/release or commit mapping.

## Notes / uncertainty

Combines related release-metadata findings. Tag naming is a maintainer decision. Related to first-date provenance and the withdrawn 21 December release history.
