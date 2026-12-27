---
id: ISSUE-175
title: "harmonic-interval-comparable's Lean project includes a namespace-renamed copy of harmonic-interval-connected Theorem 1 without a companion disclosure"
severity: minor
priority: P3
category: duplication
labels: ["documentation", "provenance", "duplication", "lean"]
confidence: high
submit_ready: true
affected:
  - "problems/harmonic-interval-comparable/lean/HarmonicComparable/Connected.lean:1-13,19-30,69-95"
  - "problems/harmonic-interval-comparable/lean/HarmonicComparable/Bound.lean:1-144"
  - "problems/harmonic-interval-comparable/lean/HarmonicComparable/Valuation.lean:1-155"
  - "problems/harmonic-interval-comparable/lean/HarmonicComparable/Transfer.lean:1-27"
  - "problems/harmonic-interval-comparable/lean/HarmonicComparable/Main.lean:3,21,123"
  - "problems/harmonic-interval-comparable/lean/README.md:31,45"
  - "problems/harmonic-interval-comparable/README.md:43"
  - "problems/harmonic-interval-connected/README.md:22"
  - "problems/harmonic-interval-connected/lean/README.md"
  - "problems/harmonic-interval-connected/lean/HarmonicConnected/Statement.lean:33-45"
  - "problems/harmonic-interval-connected/lean/HarmonicConnected/Main.lean:84"
  - "README.md:395-396,407-408"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/harmonic-interval-comparable/lean/HarmonicComparable/Connected.lean` contains a namespace-renamed copy of harmonic-interval-connected's Theorem 1: it defines `StatementTwo` and `StatementConnected` and proves `connected_finite` and `two_finite`. Its `Bound.lean` (144 lines), `Valuation.lean` (155 lines), and `Transfer.lean` (27 lines) match the HarmonicConnected modules after namespace replacement and the docstring relabeling “Lemma 3 of the note” / “Lemma 3”. The comparable project imports `HarmonicComparable.Connected` in `Main.lean:3` and uses `two_finite` in its main theorem at `Main.lean:123`; the default target `HarmonicComparable` builds the copy.

`Connected.lean:9-13` and `problems/harmonic-interval-comparable/lean/README.md:45` do expose the copied declarations at the Lean-file level, so the proof is not completely hidden. The defect is the missing companion/copy disclosure in `problems/harmonic-interval-comparable/README.md:43`, the root/site catalogue entries (`README.md:395-396,407-408`), and the summary/proof prose, plus the lack of a reciprocal link in harmonic-interval-connected. The comparable root README mentions only “the finiteness of intersecting pairs,” and the catalogue entries do not mention the copy or companion relation. There are zero byte-identical `.lean` hashes between the two projects because the copy is namespace-renamed.

## Impact

Readers of the catalogue and record summaries may count the connected Theorem 1 declarations as independent proofs or miss that harmonic-interval-comparable's Lake project depends on a copied version of harmonic-interval-connected's theorem. This affects provenance and reuse accounting, not mathematical correctness: both projects prove the same connected/intersecting finiteness theorem.

## Evidence

- `problems/harmonic-interval-comparable/lean/HarmonicComparable/Connected.lean:9-13` — “Copied from the Lean project of the note on tuples of harmonic intervals whose union is an interval (namespace renamed): `StatementTwo` is the set of pairs of `erdos_288` whose intervals intersect, `StatementConnected` the set of `k`-tuples whose union is an interval. `connected_finite` bounds every end of such a tuple by `bound k`; `two_finite` reduces intersecting pairs to the case `k = 2`.”
- `problems/harmonic-interval-comparable/lean/HarmonicComparable/Connected.lean:26,69,87` — `def StatementConnected : Prop :=`; `theorem connected_finite : StatementConnected := by`; `theorem two_finite : StatementTwo := by`.
- `problems/harmonic-interval-comparable/lean/HarmonicComparable/Main.lean:3,21,123` — `import HarmonicComparable.Connected`; main splits into intersecting pairs (`two_finite`); `refine (two_finite.union hbox).subset ?_`.
- `problems/harmonic-interval-comparable/lean/HarmonicComparable/Bound.lean`, `Valuation.lean`, `Transfer.lean` — 144, 155, and 27 lines, matching `problems/harmonic-interval-connected/lean/HarmonicConnected/{Bound,Valuation,Transfer}.lean` line counts; after replacing `HarmonicConnected` with `HarmonicComparable` and the `Lemma 3 of the note`/`Lemma 3` docstring phrase, the files are identical.
- `problems/harmonic-interval-comparable/lean/lakefile.toml` and `HarmonicComparable.lean` — `defaultTargets = ["HarmonicComparable"]`; the root module imports `HarmonicComparable.Connected`, so the default build includes the copied theorem.
- `problems/harmonic-interval-comparable/lean/README.md:31,45` — proof summary: “intersecting pairs (`two_finite`)”; declaration table row `lem:intersect`: `HarmonicComparable.two_finite`, `HarmonicComparable.StatementTwo`, `HarmonicComparable.connected_finite`, `HarmonicComparable.StatementConnected`, `HarmonicComparable.connected_bound`, `HarmonicComparable.ends_lt_bound`, `HarmonicComparable.bound` (no companion/source link).
- `problems/harmonic-interval-comparable/README.md:43` — “It also proves every lemma: the sieve, the Bertrand prime, the finiteness of intersecting pairs, the prime-supply inequalities, …” — no mention of connected tuples or the copy.
- `README.md:396,408` — catalogue entries for harmonic-interval-comparable and harmonic-interval-connected; neither mentions the copy, companion relation, or shared theorem.
- `problems/harmonic-interval-connected/README.md:22` — “Part (b) follows from part (a) with $`k=2`$, since two intersecting intervals have an interval as their union.” The connected README and Lean README do not mention harmonic-interval-comparable; `Statement.lean:33-45` and `Main.lean:84` contain the same `StatementTwo`/`StatementConnected`/`main` declarations.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/harmonic-interval-comparable/lean/HarmonicComparable/Connected.lean | sed -n '9,13p;26p;69p;87p'
nl -ba problems/harmonic-interval-comparable/lean/HarmonicComparable/Main.lean | sed -n '3p;21p;123p'
nl -ba problems/harmonic-interval-comparable/README.md | sed -n '43p'
nl -ba problems/harmonic-interval-comparable/lean/README.md | sed -n '31p;45p'
nl -ba problems/harmonic-interval-connected/README.md | sed -n '22p'

for f in Bound Valuation Transfer; do
  echo "--- $f"
  sed -e 's/HarmonicConnected/HarmonicComparable/g' \
      -e 's/Lemma S/Lemma 3/g' \
      -e 's/Lemma 3 of the note/Lemma 3/g' \
      "problems/harmonic-interval-connected/lean/HarmonicConnected/$f.lean" |
    diff -u - "problems/harmonic-interval-comparable/lean/HarmonicComparable/$f.lean" || true
done

comm -12 \
  <(find problems/harmonic-interval-connected/lean -name '*.lean' -exec sha256sum {} + | awk '{print $1}' | sort) \
  <(find problems/harmonic-interval-comparable/lean -name '*.lean' -exec sha256sum {} + | awk '{print $1}' | sort) | wc -l
```

## Expected vs actual

| | |
|---|---|
| **Expected** | harmonic-interval-comparable's README, Lean README, and root/site catalogue disclose that its Lake project contains a namespace-renamed copy of harmonic-interval-connected Theorem 1 (`StatementTwo`, `StatementConnected`, `connected_finite`, `two_finite`, plus copied `Bound`/`Valuation`/`Transfer` modules) and that those declarations prove the same theorem as the connected record; harmonic-interval-connected links back; the repo reuse check detects namespace-renamed copies in addition to byte-identical files. |
| **Actual** | The copy exists and is built by the default target. `Connected.lean:9-13` and `lean/README.md:45` expose the declarations at the Lean-file level, but `harmonic-interval-comparable/README.md:43` mentions only “the finiteness of intersecting pairs,” root catalogue lines `396` and `408` are silent, there is no reciprocal link in harmonic-interval-connected, and a byte-identical hash scan finds 0 shared hashes. |

## Proposed fix

Add a visible companion/copy note to `problems/harmonic-interval-comparable/README.md`, `problems/harmonic-interval-comparable/lean/README.md`, and the root/site catalogue summary (`README.md:395-396`), stating that its Lake project contains a namespace-renamed copy of harmonic-interval-connected Theorem 1 (`StatementTwo`, `StatementConnected`, `connected_finite`, `two_finite`, plus copied `Bound`/`Valuation`/`Transfer` modules) and that those declarations prove the same theorem as the connected record. Mention `connected_finite`/`StatementConnected` explicitly in `lean/README.md:45` or the proof summary. Add a reciprocal link in harmonic-interval-connected's README and Lean README and update the root catalogue entry (`README.md:407-408`). Extend the repository's reuse check or maintainer inventory to detect namespace-renamed copies in addition to byte-identical files. Do not change theorem statements, proofs, or Lean declarations.

## Acceptance criteria

- [ ] The comparable README, Lean README, and root/site catalogue explicitly disclose the namespace-renamed copy of harmonic-interval-connected Theorem 1, naming `StatementTwo`, `StatementConnected`, `connected_finite`, `two_finite`, and the copied `Bound`/`Valuation`/`Transfer` modules.
- [ ] harmonic-interval-connected's README and Lean README link back to the comparable companion and its use of the copied declarations.
- [ ] Any repo reuse check or maintainer inventory detects namespace-renamed copies in addition to byte-identical files (or the limitation is documented).
- [ ] No theorem statement, proof, or Lean source is changed.

## Notes / uncertainty

Checked at commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`. `Connected.lean:9-13` already says “Copied from the Lean project of the note on tuples of harmonic intervals whose union is an interval (namespace renamed),” and `lean/README.md:45` lists the copied declaration names, so “silent” would overstate the defect; the missing part is the companion/copy disclosure in the record and catalogue summaries and the reciprocal link. The copied files are not byte-identical because the namespace was renamed (0 shared sha256 hashes among the two Lean projects), so a byte-identical hash scan does not surface this pair. Both note PDFs were checked and do not cross-mention each other.
