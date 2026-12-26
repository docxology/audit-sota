---
id: RNT-007
title: "Tag the RNT-LIGHT release and add GitHub Releases and CITATION.cff for the versioned artifacts"
severity: medium
priority: P2
category: release-history
labels: ["release-history", "metadata", "citation"]
confidence: high
submit_ready: true
affected: ["README.md:1,221,341,486,509,536", "artifacts/release-stats-v1.json", "artifacts/star-response-benchmark-v1.json", "artifacts/provenance-manifest-v2.json", "CITATION.cff (absent)", "git tags and GitHub Releases (none)"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-06"]
---

## Summary

RNT-LIGHT describes itself as a release with versioned artifacts (release-stats-v1, star-response-benchmark-v1, provenance-manifest-v2) and asks readers to cite/check a Git commit, but the repository has no tags, no GitHub Releases, and no CITATION.cff.

## Impact

Readers and citers cannot point to an immutable tagged release or machine-readable citation; a moving main branch is the only reference for versioned artifacts.

## Evidence

- `GET /repos/continuable-intelligence/RNT-LIGHT/tags and /releases` — [] and [] (also git tag -l empty in clone).
- `README.md:221,341,486,509,536` — "The versioned artifact...", "This release implements...", "The release establishes...", "This release completes...", "versioned provenance artifacts."
- `artifacts/release-stats-v1.json` — schema rnt-light.release-stats.v1 with release_artifact_sha256 map for 36 files.
- `tree` — No CITATION.cff at repository root.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
git tag -l
gh api repos/continuable-intelligence/RNT-LIGHT/tags
gh api repos/continuable-intelligence/RNT-LIGHT/releases
test ! -f CITATION.cff && echo no-citation-cff
grep -n 'versioned\|This release\|The release' README.md | head

## Expected vs actual

| | |
|---|---|
| **Expected** | A release commit is tagged, a GitHub Release links versioned artifacts with their SHA-256 digests, and CITATION.cff records title, author, version, release date and repository URL. |
| **Actual** | No tags, no GitHub Releases, and no CITATION.cff. |

## Proposed fix

Create a signed annotated tag at the chosen release commit (db2a296 or successor), a GitHub Release linking the artifact digests, and a CITATION.cff aligned with README attribution; mention the tag in README.

## Acceptance criteria

- [ ] A tag exists at the release commit and a GitHub Release links the artifacts.
- [ ] CITATION.cff lists title, author, version, release date and repository URL.
- [ ] README cites the tagged release.
