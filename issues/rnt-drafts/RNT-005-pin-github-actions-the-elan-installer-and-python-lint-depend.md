---
id: RNT-005
title: "Pin GitHub Actions, the elan installer and Python lint dependencies in the RNT-LIGHT CI workflow"
severity: medium
priority: P2
category: security
labels: ["security", "ci", "supply-chain", "workflow"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:12,19,25,32,38-41,45", "requirements-lint.txt:1-5", "scripts/bootstrap_lint_tools.py:99-103"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-04"]
---

## Summary

The release gate executes mutable-tag actions (actions/checkout@v4, actions/setup-python@v5, actions/cache@v4), runs on the mutable ubuntu-latest image, downloads and runs elan-init.sh from a raw GitHub tag without a checksum, and installs Python lint dependencies from requirements-lint.txt without hashes/require-hashes - while bootstrap_lint_tools.py does verify its binary archives by SHA-256. A compromised or moved tag/package could run code in the release environment.

## Impact

The release gate is the trust boundary for all published claims; mutable actions, installer script and pip dependencies can change underneath it without repository review.

## Evidence

- `.github/workflows/lean.yml:19,25,45` — uses: actions/checkout@v4; uses: actions/setup-python@v5; uses: actions/cache@v4 (mutable tags, not commit SHAs).
- `.github/workflows/lean.yml:12` — runs-on: ubuntu-latest (mutable runner image).
- `.github/workflows/lean.yml:38-41` — curl --fail --silent --show-error --location https://raw.githubusercontent.com/leanprover/elan/v4.2.3/elan-init.sh --output "$RUNNER_TEMP/elan-init.sh"; sh "$RUNNER_TEMP/elan-init.sh" -y (no SHA-256 check).
- `.github/workflows/lean.yml:32` — .venv/bin/python -m pip install --disable-pip-version-check -r requirements-lint.txt.
- `requirements-lint.txt:1-5` — jsonschema==4.26.0, nodeenv==1.10.0, pyright==1.1.411, ruff==0.16.4, typing_extensions==4.16.0; no --hash entries and no transitive lock.
- `scripts/bootstrap_lint_tools.py:99-103` — SHA-256 digest comparison of downloaded actionlint/shellcheck archives before install, matching the intended verification pattern.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
nl -ba .github/workflows/lean.yml | sed -n '10,56p'
cat requirements-lint.txt
grep -n 'sha256\|hashlib' scripts/bootstrap_lint_tools.py

## Expected vs actual

| | |
|---|---|
| **Expected** | Every action is referenced by a full 40-character commit SHA, the runner image is pinned, the elan installer is fetched from an immutable commit or verified against a pinned SHA-256 before execution, and pip install uses --require-hashes with a lock covering transitive dependencies. |
| **Actual** | Mutable @v4/@v5 tags and ubuntu-latest, an unverified elan-init.sh downloaded from a tag, and pip requirements without hashes. |

## Proposed fix

Pin action refs to commit SHAs and runs-on to ubuntu-24.04 (as the sibling math-results workflow does), verify elan-init.sh against a recorded SHA-256 before running it, and add a hash-pinned requirements lock with `pip install --require-hashes`; keep bootstrap_lint_tools.py's digest pattern.

## Acceptance criteria

- [ ] Every `uses:` in .github/workflows/lean.yml references a 40-character commit SHA and runs-on is pinned.
- [ ] The elan installer download is checked against a recorded SHA-256 or immutable commit before `sh` runs.
- [ ] `pip install` uses --require-hashes with a lock covering transitive dependencies.
