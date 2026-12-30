# Changelog

All notable changes to `audit-sota` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Calendar Versioning](https://calver.org/) for new development.

## [Unreleased]

## [2026.12.30] (planned)

### Changed

- Align the development metadata and manuscript version. Preserve the
  December 26, 2026 release, owner approval for citation and the separate
  rights conditions for publication.
- Map the paths quoted in seven original drafts and one generated report to
  their [upstream context](docs/verification.md#quoted-links). Check those
  documents byte for byte without rewriting the audit record.

### Fixed

- Record public repository visibility and allow manuscript publication subject to third-party rights (#6).
- Protect existing issue packs from reconstruction and index every manifest draft.
- Keep the original branch-protection captures alongside parseable response bodies.
- Apply the guide census correction to both findings registers with reversible field edits.
- Distinguish the default dataset checks from the optional pinned-source checks.

## [1.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
