# Methods and repository structure

The audit pipeline and retained scripts are tracked under `scripts/` and `checks/`, with datasets in `data/` and per-result audit chunks under `results/`. `checks/validate_audit.py` and `checks/validate_dataset.py` provide deterministic snapshot checks; citation checks are documented in `docs/verification.md`.

The `METHOD_MATRIX.md` file maps the 100 CogSecSkills methods across the seven method groups to the audit's evidence files.
