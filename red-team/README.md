# Red-team re-verification of the audit-sota prior audit

**Baseline:** 2026-12-25 UTC · fresh read-only clone `/Volumes/GitVault/Local/tmp/sota-live` at pinned commit `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` · site/GitHub snapshots in `sources/` and `red-team/live/`.

This directory contains the adversarial re-derivation of the original `audit-sota` findings. The human-readable, authoritative corrections are in [`../ERRATA.md`](../ERRATA.md); the machine-readable mapping is [`CORRECTIONS.json`](CORRECTIONS.json). The original source reports (`audits/`, `method-reports/`, `FINDINGS.md`, `results/chunks/`, `data/`) were left as written and retain stale figures; read them through the errata.

## Method

Eight independent parts re-probed the prior claims against raw artifacts (clone git history, READMEs, PDFs, Lean files, GitHub job logs/API snapshots, live site headers/DNS/WHOIS/TLS, citation cache) rather than trusting prior prose. Every verdict cites an executed probe (`file:line`, SHA, command output, or live HTTP/API result). Each of the 250 top-level findings was assigned to a part; the numerics part also checked 40 cross-document numeric claims, and the per-result part grouped the 202-record layer into 20 checks covering all 202 records. Coverage and limitations are recorded per part.

## Verdict distribution

**310 grouped claims checked** · missing finding IDs: 0.

| verdict | count |
|---|---:|
| CONFIRMED | 221 |
| CORRECTED | 72 |
| REFUTED | 2 |
| PLAUSIBLE | 8 |
| UNVERIFIED | 0 |
| DUPLICATE | 7 |

**63 distinct errors** recorded across the parts.

| part | assigned findings/records | grouped claims checked | confirmed | corrected | refuted | plausible | duplicate | errors found |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `rt-catalogue-citations.json` | 38 | 38 | 31 | 5 | 0 | 2 | 0 | 7 |
| `rt-ci-lean.json` | 44 | 44 | 39 | 5 | 0 | 0 | 0 | 5 |
| `rt-cogsec.json` | 34 | 34 | 24 | 8 | 0 | 2 | 0 | 8 |
| `rt-critical-counter.json` | 33 | 33 | 21 | 11 | 0 | 0 | 1 | 9 |
| `rt-numerics.json` | 0 | 40 | 26 | 13 | 1 | 0 | 0 | 3 |
| `rt-per-result.json` | 202 | 20* | 10 | 9 | 1 | 0 | 0 | 12 |
| `rt-sat-info.json` | 63 | 63 | 45 | 14 | 0 | 4 | 0 | 12 |
| `rt-site-osint.json` | 38 | 38 | 25 | 7 | 0 | 0 | 6 | 7 |
| **total** | **250 findings (202 per-result records)** | **310** | **221** | **72** | **2** | **8** | **7** | **63** |

\*`rt-per-result.json` groups the 202 per-result records into 20 claim-level checks; its `coverage` block separately reports 202 record-level dispositions (58 confirmed / 144 corrected / 0 refuted / 0 plausible / 0 duplicate).

## Key corrections (see [`../ERRATA.md`](../ERRATA.md) for all 63 errors)

- **Lean CI at the pin is 13 selected / 12 built / 197 reused / 1 cancelled**, not “13 built”; `ExactGapFamilyTwo` never built. Latest overall success `e18ec6c` built zero; last substantive green was `e7d8a14` at 197 results. Badge live title: `Lean checked - failing`. (`RT-CRIT-01`, `RT-SATINFO-11`, `RT-SITE-OSINT-04`)
- **Guide audit claim is 195/45/150/7**, not 194/45/149/8: 195/202 GUIDE PDFs assert independent audit + complete proof checked by Lean; 45 carry the detailed SHA-256+axiom footnote; 150 generic-only; 7 absent. `lieb-thirring-sum-three` contains the phrase. (`RT-SATINFO-01`, `RT-NUMERICS-02`)
- **55 of 70 uncredited records cite arXiv**, not 49 (52 via URL + 3 text-only). (`RT-NUMERICS-01`)
- **Citations:** 120/202 one external scholarly link (not 122); 134/202 one unique arXiv base (not 149); 197 unique arXiv base IDs across 170 records; 4 Zenodo DOIs (6 mentions) unresolved HTTP 429; 13/13 Zenodo resolved and 187+11 split do not reproduce. Cited-not-read: 70 explicit records / 121 explicit statements (79/133 broader); 26/70 have a stated secondary indicator. (`RT-CAT-01/02/03/04`, `RT-NUMERICS-01`)
- **Declaration links / decide:** 1,270 link instances = 1,267 unique declarations (1,207 theorem + 1 lemma + 61 def + 1 abbrev); 6,354 code-stripped `decide` occurrences, of which 583 are explicitly `decide +kernel`. (`RT-NUMERICS-01`, `RT-COGSEC-02`)
- **Statement faithfulness:** SF-01 flags 7 records with weaker main/Statement proposition (3 weakened + 4 disclosed caveats); one theorem-table unproved `def Statement` row (`thrackle-pattern-laws-even-eight`), not two. (`RT-NUMERICS-03`)
- **Withdrawal arithmetic:** 13 withdrawn at `e18ec6c` returned as 9 entries (5 restorations + 7 absorbed into 3 consolidated studies + 1 restructured); 9 new + 9 re-releases = 18; distinct IDs ever published 210 (not 215); site-row erasure unverified. (`RT-COGSEC-01`, `RT-CRIT-02/03`)
- **Register has 16 sources**, not 15. **36 report artifacts** (5 collection-level + 2 cross-cutting + 9 method reports + 20 chunks), 37-agent process incl. orchestrator; cross-report restatements are not independent corroboration. (`RT-NUMERICS-01/03`, `RT-COGSEC-08`)
- **Per-result layer:** 114 of 117 record chunks carry stale “citation resolution not attempted” claims; 29 records’ CI “no evidence” claims map to successful ancestor builds; binary-rota and depolarizing have direct group-2 success at `00d8007` on identical inputs; medium-severity set corrected; consolidation material-issues filter fixed and regenerated. (`RT-PER-01`–`RT-PER-12`)
- **Other numeric fixes:** 184/202 note PDF timestamps = 139 (2025-11-24) + 45 (2026-11-26 16:00 PST) + 18 varied; domain/TLS ~31 h/~25 h old (not 2 days); PDF title differences 87/202 and 279/404 (not 79/127); 119 outside-Lean notes; 11 near-duplicate title pairs; 35 unique non-empty edge URLs; 25/210 manifests use tag alias `v4.33.1`; 317 files in `fa9259a`. (`RT-SATINFO-02`–`RT-SATINFO-12`, `RT-SITE-OSINT-01/03/07`)

## Files

- [`../ERRATA.md`](../ERRATA.md) — authoritative full errata: canonical facts, all 63 errors organized by impact, 16 numeric conflicts, dropped/duplicate/plausible/refuted claims, and complete non-CONFIRMED index.
- [`CORRECTIONS.json`](CORRECTIONS.json) — machine-readable mapping `finding_id → verdict / corrected_claim / severity / evidence / part` for all 89 non-CONFIRMED claims, plus `numeric_conflicts` (16) and `errors_found` (63).
- [`summary.json`](summary.json) / [`SUMMARY.md`](SUMMARY.md) — aggregated red-team results and error table.
- [`parts/`](parts/) — eight part JSON + Markdown reports (`rt-*.json`, `rt-*.md`) with every claim verdict, evidence, probe, limitations, and next checks.
- [`live/guide_claims_canonical.json`](live/guide_claims_canonical.json) — canonical 202-GUIDE census (195/45/150/7).
- [`candidates/`](candidates/) — fresh-audit candidate issues (separate issue-curation lane): v1 files, schema-v2 wave-2 candidates `rnt-light.json` (8) and `wave2-math-results.json` (8), and deep scientific-run files `deep-*.json` (20 candidates across 15 files covering all 202 math-results records, 202 summaries, 4,232 Lean trust surfaces, 43 note PDFs, 51 mathematical definitions, 30 priority claims, and RNT-LIGHT), with generated `.md` mirrors (`scripts/render_candidates_v2.py`), collected into `issues/candidates-wave2.json`, `issues/candidates-deep.json`, and `issues/candidates-all-v2.json` (108 total). See [`../audits/deep-scientific-audit.md`](../audits/deep-scientific-audit.md) for coverage, corrections, and residual gaps.

## Limitations

- Live GitHub API was rate-limited at baseline; open-state snapshots do not prove “ever/never” history. Site snapshots are 2026-12-25 UTC; live state can change.
- Some per-result values are grouped at the layer level (`PR-*`); the original 202 chunks are not rewritten, only flagged through the errata and `CORRECTIONS.json`.
- Analytic judgments (intent, probabilities, audience framing, novelty priority) remain `PLAUSIBLE`, not verified facts; no intent is inferred.
