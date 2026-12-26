# Agent guidance — audit-sota

Private CogSecSkills audit repository. Read `README.md`, `METHODOLOGY.md`, `ERRATA.md`, and `FINDINGS.md` before editing.

- Treat `ERRATA.md` as authoritative for corrected figures and superseded values.
- Keep evidence snapshots under `sources/` immutable; record new provenance in manifests.
- Do not commit credentials, private personal data, or unverified claims.
- Run the validation checks before committing:

```bash
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 scripts/check_citations.py
```
