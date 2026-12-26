# Wave-6 scientific audit (2026-12-26)

**Targets:** `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; `continuable-intelligence/RNT-LIGHT` at
`db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
**Mode:** Seven read-only scout tasks: three priority/literature evidence-researcher slices
covering the 12 newest math records, three statement-fidelity scout slices on the same 12 records,
and one RNT-LIGHT net-new scientific/verification scout. Edit-only PR workers. No local Lean kernel
rebuild was run.

## Verdict

**4 net-new validated math issues** (1 medium, 3 minor) were public-sanitized, preflighted, and
created live as #129–#132. No new RNT-LIGHT issue was filed. No false or vacuous Lean theorem and no
critical finding was established. The RNT-LIGHT scientific/verification scout found no net-new
defect; the four math findings are priority/literature-status issues tied to recent or newly
identified sources for the named records.

## New issues table

| Issue | Live | Severity | Record | Validated finding / source |
|---|---|---|---|---|
| ISSUE-099 | #129 | minor | `tridisc` | Priority/literature evidence from Pal–Tomar, arXiv:2612.40098v1 (24 Dec 2026). |
| ISSUE-100 | #130 | medium | `harmonic-interval-value-two-count` | Priority/literature evidence from Gao–Yuan, `AOZHIER/erdos-288-log-bounds`: v0.2 (19 Dec), v0.3 (22 Dec), v0.3.1 (23 Dec 04:39Z), and v0.4/v0.5 (25 Dec). |
| ISSUE-101 | #131 | minor | `harmonic-valence-quadratic-pencils` | Priority/literature evidence from Lundberg–Rosen–Zhang, arXiv:2611.13278v1 (9 Nov 2026). |
| ISSUE-102 | #132 | minor | `borcea-one-variance-degree-four` | Priority/literature evidence from Zhang, Hexagon `hexagon:2612.04066v1` (18 Dec 2026). |

No new RNT-LIGHT issues were validated or filed.

## Rejected/deferred

- **`Casas-Alvero` "further question" wording (line 9).** Not filed. Line 9 already credits the
  stronger Cuixjnoob/AI4Maths manuscript; the wording is ambiguous rather than a definite
  attribution error.
- **PPT-squared unrestricted framing (line 59).** Not filed. Line 59 is scoped to `M4`;
  high-dimensional counterexamples do not contradict the dimension-four theorem, leaving the
  complaint ambiguous.
- **RNT-LIGHT net-new scientific/verification scout.** No candidate survived validation; nothing
  was submitted.

## PRs

**New docs/CI PRs**

- **#126** — link integrity workflow (ISSUE-055/#81).
- **#127** — `SHARED_LEAN.md` reuse map (ISSUE-071/#19).
- **#128** — `hamiltonian-cayley` arXiv links (partial ISSUE-034/#62).

**New issue-fix PRs**

- **#133** — `tridisc` (ISSUE-099/#129).
- **#134** — harmonic value-two count (ISSUE-100/#130).
- **#135** — borcea Zhang (ISSUE-102/#132).

**Updated PRs and open PR status**

- **PR #112** updated to include ISSUE-101/#131.
- Open PRs: **38** in `continuable-intelligence-mathematical-results` (all `MERGEABLE`) and **1**
  in RNT-LIGHT (**#15**).

## Verification

- `check_links` internal scan: **418** README files, **2904** links, **2339** relative links
  checked, **0** broken, **308** citation occurrences, **0** malformed.
- `SHARED_LEAN` map counts: **177** groups, **428** files, **43** records, **88** pairs.
- All edited Markdown relative links resolve.
- New issues passed preflight and were created as **#129–#132**.
- All open PRs were confirmed mergeable.
- No local Lean rebuild was run.

## Residual gaps

- No local Lean 4.33.1 kernel rebuild was performed; Lean verification remains limited to static
  checks and CI evidence.
- The RNT-LIGHT scout found no net-new issue, so wave 6 adds no RNT-LIGHT fix beyond existing open
  PR #15.
- The Casas-Alvero and PPT-squared ambiguities remain unfiled and therefore unaddressed by record
  edits in this wave.
- PR #128 converts all four bare arXiv identifiers in hamiltonian-cayley-p-times-two/README.md; the remaining zero-link/bare-citation records in ISSUE-034/#62 stay open.
- Scout coverage was bounded to the 12 newest math records and one RNT-LIGHT sweep; older math
  records and deeper RNT review were not re-audited here.
- Several cited priority sources are recent preprints or versioned repository artifacts
  (arXiv/Hexagon and `AOZHIER/erdos-288-log-bounds`); their status and version evidence are
  time-sensitive.
