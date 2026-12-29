# Verification

Run the read-only checks from the repository root.

```bash
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 scripts/consolidate_findings.py --check
python3 scripts/render_issue_pack.py --check-index
```

`checks/validate_audit.py` checks the site snapshot hashes, recorded commit,
dataset and audit coverage, required reports, method coverage and issue pack.
`checks/validate_dataset.py` runs 45 checks on a complete tracked dataset.
The optional `--deep --source PATH` mode requires the target checkout pinned in
[the audit overview](../README.md). It adds nine checks of the files, hashes,
Lean inventory and declaration links. Read the verdict and exceptions for the
actual result. The default run does not re-hash the external PDFs.

## Derived reports

- `python3 scripts/consolidate_findings.py` rebuilds both registers from the
  reports and [reviewed guide corrections](../red-team/guide-register-edits.json).
  The corrections record the original commit, SHA-256 values and prior fields.
  The [canonical census](../red-team/live/guide_claims_canonical.json) and
  [errata](../ERRATA.md) govern the guide count. Other original findings may
  still need the errata. Use `--check` to compare both outputs without writing.
- `python3 scripts/render_issue_pack.py --index-only` refreshes the issue
  tables, counts and labels from [the manifest](../issues/issues.json). Each
  draft must have one matching entry. The wave notes are historical. Readiness
  and recorded URLs are separate fields and do not authorize submission. Use
  `--check-index` to check for drift. The no-argument command is only for a
  new pack with empty output paths. It refuses to overwrite existing work.
- The two `*.protection.json` files in
  [the captured responses](../red-team/live/all-repos/) contain only the
  response bodies. The adjacent `*.protection.raw` files retain each complete
  capture including the trailing diagnostic. A 404 records the response to that
  request and cannot establish current branch settings or access rights.

Run `python3 -m pytest -q tests` with pytest and PyYAML installed. The tests
include byte recovery checks for the original captures and findings register.

## Other regeneration steps

To rebuild the result and method summaries and then consolidate the findings, run
the following commands in a working copy and inspect the generated changes.

```sh
python3 scripts/consolidate_results.py
python3 scripts/build_method_matrix.py
python3 scripts/consolidate_findings.py
```

The separate citation run
(`python3 scripts/check_citations.py --offline`) requires both the configured
pinned source snapshot and the recorded cache. It writes the cache and citation
report even in offline mode. Review those changes separately. Hosted CI skips
that step when the source snapshot is absent.
