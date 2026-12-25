# Chunk 02 audit — 11 records

Data: [chunk-02.json](./chunk-02.json). Audited 2026-12-24. All seven core CogSecSkills methods applied per record.

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| balanced-nyman-positive-gain | supported_with_caveats | low | medium | Summary matches README Result; Lean links and citations resolve statically; priority hedged; build not independently verified. |
| barrier-degree-margin | supported_with_caveats | low | medium | Summary matches README; Lean links and related-work citation resolve; named prior works lack links; build unverified. |
| barycenter-support-three | supported_with_caveats | low | medium | Summary matches README; Lean links and prior arXiv resolve; cited-not-read and build verification gaps remain. |
| bcmp-k1-h1 | supported_with_caveats | low | medium | Summary matches README; H1 memory bounds resolve to Lean links and source paper; build unverified. |
| bcmp-k10-reset-uniformisation | supported_with_caveats | low | medium | Summary matches README; reset theorem links and cited sources resolve; build not independently checked. |
| bcmp-k11-landing-ambiguity | supported_with_caveats | low | medium | Summary matches README; landing-bound Lean links and source references resolve; build not independently verified. |
| bcmp-k12-segment-coherence | supported_with_caveats | low | medium | Summary matches README; exact-memory Lean links and URLs resolve; outside-Lean boundary implicit; build unverified. |
| bcmp-k14-public-bound | supported_with_caveats | low | medium | Summary matches README; two-memory Lean links and source section resolve; outside-Lean boundary implicit; build unverified. |
| bcmp-k2-gs-memory | supported_with_caveats | low | medium | Summary matches README; exact G_s memory Lean links and source paper resolve; build unverified. |
| bcmp-k3-theorem-r | supported_with_caveats | low | medium | Summary matches README; phantom-drift Lean links and sources resolve; novelty hedged; build unverified. |
| bcmp-k4-compressed-gs | supported_with_caveats | low | medium | Summary matches README; compressed-game Lean links and source paper resolve; priority hedged; build unverified. |

## Notable issues

- **Static-only Lean verification at pinned HEAD.** All 44 declaration links resolve to existing Lean lines with matching declaration names, statement files are present, and the forbidden-token scan shows no `sorry`/`admit`/`axiom`/`native_decide`. However, the CI run for pinned commit `fa9259a` was cancelled. Each record belongs to a descendant successful run (`497661` for 2026-12-04 records, `488773` for 2026-12-11 records), so `ci_note` is `ancestor-reused`; no local build or `#print axioms` check was run.
- **Mathematical proof validity not adjudicated.** Main theorem claims are marked `not-assessable`; the records provide proof sketches and formal declaration links, but specialist proof review is outside this pass.
- **Implicit outside-Lean boundaries.** `bcmp-k12-segment-coherence` and `bcmp-k14-public-bound` credit prior source material but do not explicitly label what lies outside the Lean proof.
- **Attribution gaps.** `barrier-degree-margin` names Ahmadi–Parrilo, Kong et al. and Coman–Poletsky in the formal-verification discussion without direct links; `barycenter-support-three` names Emami–Pass and Agueh–Carlier without links. All are low severity.
- **Cited-not-read transparency.** `balanced-nyman-positive-gain` and `barycenter-support-three` explicitly mark secondary sources as cited-not-read, which limits independent verification of those attributions but does not obscure the limitation.
- **Citation resolution.** External primary sources used by these records were fetched and exist: arXiv 2611.10136v1 (Bojańczyk–Casares–Manthe–Parys), 1308.6833v1 (Ahmadi–Parrilo), 1507.07218 (Anderes–Borgwardt–Miller), math/0103058 (Burnol), 1211.5191 (Bettin–Conrey–Farmer), and the Bonn handle for Manthe's 2026 dissertation. Internal theorem/lemma locators were not checked.
