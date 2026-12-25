---
id: ISSUE-020
title: "Manual Mathlib cache download is an unverified binary trust boundary"
severity: medium
priority: P2
category: security
labels: ["security", "supply-chain", "lean", "ci"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:252-260,296-298", "problems/**/lean/lake-manifest.json", "Mathlib4@0df444a360eaa60ab8c11dca51a86af692955474 Cache/Requests.lean:445-463"]
source_finding_ids: ["LV-11", "GH-12", "LV-06"]
source_candidate_ids: ["FRESH-LEAN-CI-12"]
---

## Summary

Although lean-action is configured with use-mathlib-cache: false and use-github-cache: false, the build step manually runs `lake exe cache get` and downloads 8,690 precompiled Mathlib archives from https://lakecache.blob.core.windows.net/mathlib4-master. At pinned Mathlib 0df444a, Cache/Requests.lean downloadFile fetches by a 64-bit source-derived hash filename with curl and renames the .part file on HTTP success without a cryptographic content-hash check; Lean then imports the unpacked .olean files without an independent checker. `cache clean!` removes only the local .ltar cache, not unpacked oleans.

## Impact

The workflow trusts downloaded binary Mathlib artifacts at import time without a pinned digest check or independent kernel re-check, contradicting the disabled lean-action cache flags. A compromised cache origin, CDN or transfer path could inject unverified oleans into green builds.

## Evidence

- `.github/workflows/lean.yml:252-260,296-298` — lean-action use-mathlib-cache: false and use-github-cache: false; build step calls lake(first, 'exe', 'cache', 'get') then cache clean!.
- `sources/github/logs/run-51438228280.log:637-638` — Using cache from origin: (some leanprover-community/mathlib4); Attempting to download 8690 file(s) from leanprover-community/mathlib4 cache at https://lakecache.blob.core.windows.net/mathlib4-master.
- `https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Cache/Requests.lean#L445-L463` — downloadFile builds fileName := hash.asLTar (UInt64 source-derived hash), downloads with curl --fail --silent -o part file, and renames partPath to path on exitCode 0; no digest verification of downloaded bytes against a pinned manifest.
- `sources/github/logs/run-51438228280.log:459-462` — leanchecker: false; lean4checker: false; nanoda: false; no independent kernel re-check of imported oleans.

## Reproduction

curl -sS -L https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Cache/Requests.lean | sed -n '445,465p' && cd /Volumes/GitVault/Username/docxology/Private/audit-sota && grep -n 'Attempting to download 8690\|cache get\|use-mathlib-cache' sources/github/logs/run-51438228280.log /Volumes/GitVault/Local/tmp/sota-live/.github/workflows/lean.yml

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

Prior LV-11 notes Mathlib cache as a residual boundary; this issue records the concrete unverified download path and the contradiction between disabled lean-action cache flags and the manual cache get. Hardening issue, not an observed compromise. Overlaps ISSUE-008 (independent checker).
