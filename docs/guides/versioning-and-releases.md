# Versioning and releases

Use a calendar date in `YYYY.MM.DD` for development. The current planned
version is `2026.12.30`. Append `.1`, `.2` and so on for additional snapshots
on the same day. Keep `pyproject.toml`, `CITATION.cff`, `codemeta.json` and
the manuscript configuration in sync. Put the planned heading immediately
below `Unreleased` in the changelog. Leave release dates and DOIs off drafts.

The [1.0.0 notes](../releases/v1.0.0.md) and corresponding citation reference
preserve the December 26, 2026 repository standards release. Keep the source
snapshots and existing audit records intact. Version updates do not change
the approvals needed for [citation](../../CITATION.cff) or the
[publication conditions](../manuscript/README.md#publication).

Before a release, refresh derived documentation, run the
[verification checks](../verification.md) and add notes under `docs/releases/`.
Obtain maintainer authorization before tagging. Keep existing tags and DOIs
intact.
