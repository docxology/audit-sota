# Verification

Run the read-only audit validators from the repository root:

```bash
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 scripts/check_citations.py
```

`checks/validate_audit.py` verifies snapshot hash integrity, pinned commit parity, dataset/chunk/result-audit coverage, required reports, 100/100 method coverage, findings register consistency, and absence of stale guide-count figures. `checks/validate_dataset.py` validates the normalized dataset and cross-file consistency; pass `--deep` only when the pinned source clone is available. `scripts/check_citations.py` validates citation references against the pinned source snapshot; it requires the local snapshot at `/Volumes/GitVault/Local/tmp/sota-source` (or `--offline` against the recorded cache) and is skipped in hosted CI when that snapshot is not mounted.
