---
id: ISSUE-020
title: "Manual Mathlib cache download is an unverified binary trust boundary"
severity: medium
priority: P2
category: security
labels: ["security", "supply-chain", "lean", "ci"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:270-278,315-317", "problems/**/lean/lake-manifest.json (all 210 pin mathlib 0df444a360eaa60ab8c11dca51a86af692955474)", "Mathlib4@0df444a360eaa60ab8c11dca51a86af692955474 Cache/Requests.lean:445-464"]
source_finding_ids: ["LV-11", "GH-12", "LV-06"]
source_candidate_ids: ["FRESH-LEAN-CI-12"]
---

## Summary

Although lean-action is configured with `use-mathlib-cache: "false"` and `use-github-cache: "false"`, the build step manually runs `lake exe cache get` and downloads 8,690 precompiled Mathlib archives from `https://lakecache.blob.core.windows.net/mathlib4-master`. At pinned Mathlib 0df444a, `Cache/Requests.lean` `downloadFile` fetches by a 64-bit hash filename with curl and renames the `.part` file on HTTP success without a cryptographic content-hash check; Lean then imports the unpacked `.olean` files without an independent checker. `cache clean!` removes the local `.ltar` cache files, not the unpacked oleans.

## Impact

The workflow trusts downloaded binary Mathlib artifacts at import time without a pinned digest check or independent kernel re-check, contradicting the disabled lean-action cache flags. A compromised cache origin, CDN or transfer path could inject unverified oleans into green builds.

## Evidence

- `.github/workflows/lean.yml:270-278,315-317` at d4a06d4 — lean-action sets `use-mathlib-cache: "false"` and `use-github-cache: "false"`; the build step calls `lake(first, "exe", "cache", "get")` and then `lake(first, "exe", "cache", "clean!")`.
- `gh run view 51859224068 --repo continuable-intelligence/continuable-intelligence-mathematical-results --log` (main at d4a06d4) — "Using cache from origin: (some leanprover-community/mathlib4)" and "Attempting to download 8690 file(s) from leanprover-community/mathlib4 cache at https://lakecache.blob.core.windows.net/mathlib4-master".
- Same run log — `leanchecker: false`, `lean4checker: false`, `nanoda: false`; no independent kernel re-check of imported oleans.
- `https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Cache/Requests.lean#L445-L464` — `downloadFile` builds `fileName := hash.asLTar` (a UInt64 hash), downloads with `curl --fail --silent --write-out ... -o partPath`, and renames `partPath` to `path` on exit code 0; no digest verification of downloaded bytes against a pinned manifest.
- All 210 `problems/**/lean/lake-manifest.json` files at d4a06d4 pin Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`.
- Mathlib `Cache/Main.lean:25-26,282-284` and `Cache/README.md:37-38,300-302` — `clean!` deletes the local `.ltar` cache; unpacked `.olean` files live under `.lake/build/lib/lean/` and are not removed.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '270,278p;315,317p' .github/workflows/lean.yml
gh run view 51859224068 --repo continuable-intelligence/continuable-intelligence-mathematical-results --log | grep -E 'Attempting to download|leanchecker|lean4checker|nanoda'
curl -sS https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Cache/Requests.lean | sed -n '445,464p'
find problems -name lake-manifest.json -exec jq -r '.packages[] | select(.name=="mathlib") | .rev' {} + | sort | uniq -c
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Downloaded cache artifacts are verified against a pinned cryptographic hash manifest before unpacking, or an independent checker re-checks imported declarations; the cache and toolchain trust boundary is documented. |
| **Actual** | Manual cache download reintroduces the cache the lean-action flags claim to disable; downloaded binaries are trusted at import time without a pinned digest check, and no independent checker runs. |

## Proposed fix

Verify cache artifacts against a repository-pinned hash manifest before unpacking (or build Mathlib from source for high-assurance jobs); run lean4checker/nanoda on imported declarations; remove the misleading disabled-cache framing or document the manual cache trust boundary explicitly.

## Acceptance criteria

- [ ] Cache downloads fail closed on a tampered or mismatched hash.
- [ ] CI logs the pinned cache hash/commit and verifier provenance.
- [ ] The workflow documentation states the cache and toolchain trust assumptions.

## Notes / uncertainty

Verified at d4a06d4 on 2026-12-26. This issue records the concrete unverified download path and the contradiction between disabled lean-action cache flags and the manual `cache get`. Hardening issue, not an observed compromise. Related to the separate independent-checker issue.
