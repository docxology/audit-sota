# Chunk 09 audit — harmonic intervals and harmonic valence (10 records)

Audit date: 2026-12-24 · Methods: all 7 core CogSecSkills methods · [Machine-readable JSON](chunk-09.json)

## Summary table

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| `harmonic-interval-comparable` | supported_with_caveats | low | medium | Lean-backed finiteness and localization theorems with honest scope; priority sources are unlinked and pinned-commit CI incomplete. |
| `harmonic-interval-connected` | supported_with_caveats | low | medium | Finite-tuples theorem and explicit bound backed by verified Lean declarations; earlier Gupta/Nayak priority claims rely on unlinked, partly unread sources. |
| `harmonic-interval-region` | supported_with_caveats | low | medium | Three-interval classification up to log b≤10^1000 backed by verified Lean proof and kernel certificates; external comparison sources lack identifiers. |
| `harmonic-interval-second-floor` | supported_with_caveats | low | medium | Convergent-condition and O(log log X) count backed by verified Lean declarations; constant is existential and external comparison lacks citation identifiers. |
| `harmonic-interval-unit-fraction` | supported_with_caveats | low | medium | Finiteness under gcd bound and counting estimate backed by verified Lean declarations; priority comparison with Lim–Steinerberger is unlinked and unverified. |
| `harmonic-interval-value-two` | supported_with_caveats | low | medium | Value-two finiteness under gcd bound backed by verified Lean declarations and explicit proof sketch; novelty relies on prose search and unlinked secondary sources. |
| `harmonic-interval-value-two-count` | supported_with_caveats | low | medium | Explicit effective count and convergent laws backed by verified Lean declarations; record was withdrawn/re-added and pinned CI lacked group 1 completion. |
| `harmonic-valence-column-two` | supported_with_caveats | low | medium | Explicit 3n-zero construction backed by verified Lean declarations; priority rests on unread secondary sources and an undocumented search date. |
| `harmonic-valence-quadratic-pencils` | minor_issues | medium | high | Sharp-family and 4n lower-bound results backed by 18 verified Lean declarations; attribution uses unresolved 'SOTA PROJECT' placeholder and outside-Lean boundary is under-disclosed. |
| `hyperplane-cells-circumradius` | supported_with_caveats | low | medium | Exact minimax error sqrt(1−1/n) and m<n case backed by verified Lean declarations; novelty search and secondary citations lack accessible documentation. |

Distribution: 9 `supported_with_caveats`, 1 `minor_issues`; severity 9 `low`, 1 `medium`; all records have ≥1 claim and ≥1 finding.

## Notable issues

- **`harmonic-interval-comparable`** — Scope is honest (does not decide Erdős Problem 288), and 4/4 Lean links resolve with a clean static scan. Priority/parallel work (Nayak, Canter, Gupta, 1337isnot1337 scale-separation note, Left to Solve, Lim–Steinerberger) is prose-only with no links or stable identifiers; Gupta and two theorem imports are cited, not read. Pinned CI run's group 1 was cancelled and no rebuild was run.
- **`harmonic-interval-connected`** — Explicit bound β(k) and finiteness theorem are backed by verified Lean declarations (4/4 links, clean scan). Priority credit to Gupta's sieve lemma, Nayak's intersecting-pair case and Tao's remarks is unlinked; Gupta is cited, not read. Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-interval-region`** — Exact classification up to log b ≤ 10^1000 is Lean-backed, with finite certificates checked via `decide +kernel` (not native_decide). The earlier same-author note and Canter repository comparison have no URL/version identifiers. Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-interval-second-floor`** — Convergent-condition theorem and O(log log X) count are Lean-backed (4/4 links, clean scan); explicit C is openly left as a further question. Lim–Steinerberger comparison is prose-only without arXiv/DOI/version. Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-interval-unit-fraction`** — Finiteness under gcd bound and counting estimate are Lean-backed (4/4 links, clean scan). The comparison to Lim–Steinerberger (including a first-version lower-bound claim and gcd-one reading) has no link/version and is marked not-assessable. Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-interval-value-two`** — Value-two finiteness under gcd bound is Lean-backed (4/4 links, clean scan). Novelty rests on a 10 Dec 2026 search whose record is not included; several secondary sources are unlinked and the formal-conjectures link is an unpinned repo root. Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-interval-value-two-count`** — Explicit effective bound and convergent laws are Lean-backed (7/7 links; null symbol metadata only from code-span labels). Two unrefereed external drafts (Codex/Davis, J. He) are cited as claims; cited-not-read items include c1-06, Lambert, Fatou. Publication history shows withdrawal and re-addition (first added 2026-12-21, last touched 2026-12-23). Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-valence-column-two`** — Explicit 3n-zero construction is Lean-backed (4/4 links, clean scan). Priority phrasing ('settle the case m=2') is bounded but relies on an undocumented 10 Dec 2026 search, Wilmshurst's unread paper and Figure 3 counts read from a picture. Pinned CI group 1 cancelled; no rebuild.
- **`harmonic-valence-quadratic-pencils`** — **Medium issue:** README:11 attributes the 3n and 3n+2 zero constructions to the literal placeholder 'SOTA PROJECT', leaving attribution unverifiable. No outside-Lean disclosure list is provided (outside_lean_notes empty), and the liminf step is said to follow in the paper. All 18 Lean links across two Lake projects resolve and static scan is clean; multi-root build not verified (pinned CI group 1 cancelled; record added at fa9259a).
- **`hyperplane-cells-circumradius`** — Exact minimax constants and attainability are Lean-backed (4/4 links, clean scan), with explicit outside-Lean disclosure for the circumradius interpretation. Novelty rests on an undocumented 24 Nov 2026 search and two cited works are unlinked; the arXiv:1404.6853 quote was not re-fetched. Pinned CI group 1 cancelled; no rebuild.

## Check notes

- Every cited Lean declaration link in the ten READMEs was resolved against the read-only source clone at `/Volumes/GitVault/Local/tmp/sota-source` (pinned `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`); all 57 checked links exist at the stated lines.
- Static scan of all ten projects reports no `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, `implemented_by` or `native_decide`; `harmonic-interval-region` uses kernel-checked `decide +kernel` certificates.
- No Lean kernel rebuild was performed in this audit. CI at pinned commit `fa9259a` (run 51438228280) completed with group 1 cancelled; per-record build coverage was not mapped.
- Citations were not web-resolved in this audit (`data/citation_verification.json` records 53 error / 3 not checked and 360 scholarly resolutions not attempted), so citation findings are based on presence, attribution and scope, not live link checks.
