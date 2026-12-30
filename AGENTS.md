# Agent guidance — audit-sota

Public repository for the CogSecSkills audit. Read `README.md`, `METHODOLOGY.md`, `ERRATA.md`, and `FINDINGS.md` before editing.

- Treat `ERRATA.md` as authoritative for corrected figures and superseded values.
- Keep evidence snapshots under `sources/` immutable; record new provenance in manifests.
- Preserve original reports, drafts and submission records. Use `python3 scripts/render_issue_pack.py --check-index` to check the issue tables without rewriting the pack.
- The manuscript metadata allows publication subject to third-party rights. Check [the publication guidance](docs/manuscript/README.md#publication) before reuse. Keep submission and distribution separate from validation.
- Do not commit credentials, private personal data, or unverified claims.
- Keep secrets out of tracked files. Never force-push, move tags, bypass
  failing gates, or hand-edit generated artifacts.
- Run the validation checks before committing:

```bash
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 -m pytest -q tests
```

Use pytest and PyYAML for the test suite. When rechecking citations, run
`python3 scripts/check_citations.py --offline` in a disposable copy with the
pinned source mounted. The resolver rewrites evidence files. Review any
changes separately before updating the retained records.
