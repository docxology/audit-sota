---
id: ISSUE-028
title: "Six main `Statement` declarations omit explicit witnesses, uniqueness, or crossing-equality clauses stated in their README theorems"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "lean", "documentation"]
confidence: high
submit_ready: true
affected: ["kalman-discrete-period-three", "barycenter-support-three", "switched-observability-conjecture", "almost-periodic-cesaro", "zames-falb-two-frequencies", "subsampled-gaussian-privacy", "problems/kalman-discrete-period-three/README.md:15-21", "problems/kalman-discrete-period-three/lean/KalmanPeriodThree/Statement.lean:74-81", "problems/kalman-discrete-period-three/lean/KalmanPeriodThree/Main.lean:41-46", "problems/barycenter-support-three/README.md:11", "problems/barycenter-support-three/lean/BarycenterSupport/Statement.lean:44-48", "problems/switched-observability-conjecture/README.md:9-11", "problems/switched-observability-conjecture/lean/SwitchedObservability/Statement.lean:106-110", "problems/switched-observability-conjecture/lean/SwitchedObservability/Main.lean:437,449,594,600-604", "problems/almost-periodic-cesaro/README.md:13", "problems/almost-periodic-cesaro/lean/AlmostPeriodicCesaro/Statement.lean:67-74", "problems/almost-periodic-cesaro/lean/AlmostPeriodicCesaro/Sanity.lean:139-144", "problems/zames-falb-two-frequencies/README.md:15", "problems/zames-falb-two-frequencies/lean/ZamesFalbFrequencies/Statement.lean:59-61", "problems/zames-falb-two-frequencies/lean/ZamesFalbFrequencies/Main.lean:132,258-263", "problems/subsampled-gaussian-privacy/README.md:18", "problems/subsampled-gaussian-privacy/lean/SubsampledGaussian/Statement.lean:53-57", "problems/subsampled-gaussian-privacy/lean/SubsampledGaussian/Main.lean:13-28"]
source_finding_ids: ["SF-01"]
source_candidate_ids: ["FRESH-MATH-04"]
---

## Summary

In these six records the README Result theorem states specific constants/witnesses, distinctness, uniqueness, or equality at the crossing point, while the main `Statement` (the type of the linked `main`/`main_crossing` theorem) is only existential/inequality form. Stronger auxiliary declarations exist in each Lean project (some linked in footers, some only in source), so the main formal statements do not match the displayed theorem as written.

## Impact

Readers and verifiers who follow the main theorem link get a weaker formal claim than the README advertises; the stronger witnesses and clauses are scattered across auxiliary declarations. This is a repeated statement-packaging/fidelity defect across six records, not a claim that the omitted facts are unproved.

## Evidence

- `problems/kalman-discrete-period-three/README.md:15-21 vs lean/KalmanPeriodThree/Statement.lean:74-81 and Main.lean:41-46` — README gives explicit phi*(x)=(73/34)min(max(x-2166,0),3774), orbit x=(2166,-4383,5940), y=(0,0,8103), u1=(-2970,1674,0,...). Statement existentially quantifies phi, x, y, u1; main instantiates phiStar, orbitX, orbitY, inputStar from Orbit.lean, where explicit value lemmas live.
- `problems/barycenter-support-three/README.md:11 vs lean/BarycenterSupport/Statement.lean:44-48 and Lower.lean:113-115, Points.lean:117-130` — README says there are x,y,z in (R^18)^3, each with distinct points, with no 6-point barycenter. Statement has exists (d : Nat) (x y z : Fin 3 -> E d), ... with no d=18 and no injectivity condition; lower supplies d=18 and Points.lean proves the three injectivity lemmas separately.
- `problems/switched-observability-conjecture/README.md:9-11 vs lean/SwitchedObservability/Statement.lean:106-110 and Main.lean:437,449,594,600-604` — README states two systems with exactly l=2 and l=1 and specific dimensions. Statement says exists p q l t S S' and exists i < l / forall i <= l without requiring l=2 or l=1; main supplies witnesses with l=2 and l=1 and dimension facts.
- `problems/almost-periodic-cesaro/README.md:13 vs lean/AlmostPeriodicCesaro/Statement.lean:67-74 and Sanity.lean:139-144` — README Theorem 1 says 'there is a unique z in X' with Mz=z and x-z in closure ran(M-1). Statement states only exists z : X, ...; uniqueness is proved separately as fixed_unique in Sanity.lean:140-144, not in Statement.
- `problems/zames-falb-two-frequencies/README.md:15 vs lean/ZamesFalbFrequencies/Statement.lean:59-61 and Main.lean:132,258-263` — README Theorem 1 names the explicit plant G(z)=8+2z^-1+12z^-2+4z^-3+7z^-4+3z^-5, frequencies pi/3, 2pi/3, weights 1,1/3. Statement is only exists d a, not HasSuitable IsMultiplier ...; main instantiates plantA and explicit weighted/frequency facts in Main.lean.
- `problems/subsampled-gaussian-privacy/README.md:18 vs lean/SubsampledGaussian/Statement.lean:53-57 and Main.lean:13-28` — README states eps*>0, delta_D(eps*)=delta_P(eps*), strict inequalities on both sides, exactly one equality point on [0,infinity), and T=1 coincidence. StatementCrossing asserts only exists eps0 eps1, 0<=eps0 and 0<=eps1 and eps0=eps1 and Separates sigma T eps0 eps1; Separates has only strict inequalities, so equality at the crossing, positivity of eps*, uniqueness and T=1 are omitted. exists_crossing (Main.lean:21-23) and existsUnique_crossing (26-28) carry them separately.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
for r in kalman-discrete-period-three barycenter-support-three switched-observability-conjecture almost-periodic-cesaro zames-falb-two-frequencies subsampled-gaussian-privacy; do
  echo "=== $r"
  grep -n '^\*\*Theorem' problems/$r/README.md | head -3
done
sed -n '53,57p' problems/subsampled-gaussian-privacy/lean/SubsampledGaussian/Statement.lean
sed -n '74,81p' problems/kalman-discrete-period-three/lean/KalmanPeriodThree/Statement.lean
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The main theorem/Statement advertised for each record includes the explicit data, distinctness/uniqueness and equality clauses displayed in the README theorem (or the README identifies the main declaration as a weaker existential core and explicitly links the theorem that states the full displayed result). |
| **Actual** | The linked main declarations have weaker existential/inequality types; full claims are distributed across auxiliary declarations that are sometimes linked and sometimes not (e.g. AlmostPeriodicCesaro.fixed_unique is not named in the record README theorem; ZamesFalbFrequencies' explicit plant/frequency facts are separate from main's type). |

## Proposed fix

Add or rename a full-statement theorem for each record whose type includes the explicit witnesses, distinctness, uniqueness and crossing-equality clauses; make `main` match it or prominently link both the existential core and the strengthened witness theorem. At minimum, amend the README theorem tables to state that the linked `main` is existential and name the stronger declarations.

## Acceptance criteria

- [ ] Each record's advertised main theorem/Statement has a Lean type containing its displayed explicit witnesses/uniqueness/equality clauses, or the README explicitly labels the main type as weaker and links the stronger declaration.
- [ ] No record's formal-verification table maps a README theorem to a main declaration that omits a clause of that theorem without a nearby stronger link.
- [ ] All changed Lean declarations build under the pinned project toolchains.

## Notes / uncertainty

An earlier statement-fidelity review covered kalman, barycenter and switched-observability; almost-periodic-cesaro, zames-falb-two-frequencies and subsampled-gaussian-privacy are further instances analyzed here. No theorem-falsity claim: every omitted condition here is proved somewhere in the corresponding Lean project in the cases inspected. This is one repeated statement-packaging defect; each affected record is independently actionable, so maintainers may split the fix.
