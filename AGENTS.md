# Agent guidance — audit-sota

Public repository for the CogSecSkills audit. Read `README.md`, `METHODOLOGY.md`, `ERRATA.md`, and `FINDINGS.md` before editing.

- Treat `ERRATA.md` as authoritative for corrected figures and superseded values.
- Keep evidence snapshots under `sources/` immutable; record new provenance in manifests.
- Preserve original reports, drafts and submission records. Use `python3 scripts/render_issue_pack.py --check-index` to check the issue tables without rewriting the pack.
- Repository visibility leaves the manuscript publication restriction and third-party rights unchanged.
- Do not commit credentials, private personal data, or unverified claims.
- Run the validation checks before committing:

```bash
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 scripts/check_citations.py
```
