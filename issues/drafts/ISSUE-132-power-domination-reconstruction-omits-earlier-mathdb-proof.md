---
id: ISSUE-132
title: "power-domination-reconstruction omits an earlier MathDB proof of the same TAR uniqueness theorem"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/power-domination-reconstruction/README.md:3,15-17"
  - "README.md:297-298"
  - "https://mathdb.com/abs/2611.00034"
  - "https://mathdb.com/pdf/2611.00034v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/power-domination-reconstruction/README.md:3` states that the TAR graph determines `K_{s,t}` exactly when `s != 2` and `t != 2`, and says “This settles the reconstruction conjecture of Bjorkman, Bozeman, Ferrero, Flagg, Grood, Hogben, Jacob and Reinhart.” The catalogue entry at `README.md:298` likewise says “settling Bjorkman and coauthors’ conjecture.” Neither entry mentions an earlier public MathDB draft containing the same theorem and the same labelled-rigidity proof strategy.

The MathDB record is Myeongjin Kang's “Power-domination TAR uniqueness for complete bipartite graphs: PD^TAR(K_{s,t}) is unique if and only if s ≠ 2 and t ≠ 2,” MathDB 353203, `mathdb:2611.00034v1`, submitted 4 November 2026 (PDF header dated 3 November 2026). It states the same iff result for all positive `s,t`; its abstract and Core Theorem give the same labelled rigidity statement for `s,t >= 3` outside `(3,3)`, and it combines that with the same published relabelling and small-case ingredients. The target record was first committed on 2 December 2026.

The MathDB item is an unrefereed, AI-assisted draft and explicitly disclaims human authorship, acceptance, credit, and priority adjudication. The issue is therefore not a claim that MathDB establishes worldwide priority or that its proof has been independently checked here. The defect is that the record presents the result as settling the conjecture without disclosing an earlier public proof of the same statement, and without qualifying its contribution as an independent proof and Lean formalization.

## Impact

Readers checking the record's novelty or priority would not learn that the same TAR-uniqueness theorem appeared in a public MathDB draft 28 days before the target record's first commit. The Lean formalization and the record's own proof remain valid; the missing disclosure affects attribution and the strength of “settles” wording in both the record README and the catalogue summary.

## Evidence

- `problems/power-domination-reconstruction/README.md:3` — “For positive integers $`s,t`$, the TAR graph determines $`K_{s,t}`$ among graphs without isolated vertices exactly when $`s\ne 2`$ and $`t\ne 2`$. This settles the reconstruction conjecture of Bjorkman, Bozeman, Ferrero, Flagg, Grood, Hogben, Jacob and Reinhart in *Power Domination Reconfiguration*.”
- `problems/power-domination-reconstruction/README.md:17` — the formal-scope paragraph cites the published relabelling theorem, the published star and size-two-part cases, and the journal/first-preprint numbering, but gives no prior proof or MathDB reference.
- `README.md:298` — “The power-domination TAR graph determines $`K_{s,t}`$ among graphs without isolated vertices exactly when neither part has size two, settling Bjorkman and coauthors’ conjecture.”
- MathDB record 353203, `mathdb:2611.00034v1`:
  - Abstract: “For all positive integers s and t, the power-domination token addition/removal graph of K_{s,t} determines its base graph among finite simple graphs without isolated vertices if and only if neither part has size two.”
  - Submitted by MJ Kang, Version 1, November 4, 2026 (PDF header: “DRAFT - MathDB 353203 - 3 November 2026”).
  - Core Theorem states the labelled `s,t >= 3`, `(s,t) != (3,3)` rigidity statement used to derive the full iff; its abstract also says the draft is AI-assisted and disclaims acceptance, credit, and priority.
- `git log --reverse --format='%h %ad %s' --date=iso -- problems/power-domination-reconstruction/README.md` in the target repository gives first commit `dc2042a` on `2026-12-02 14:01:36 -0800`, after the 4 November 2026 MathDB submission.
- The identifier `2611.00034` in `mathdb:2611.00034v1` is a MathDB internal identifier, not an arXiv identifier; arXiv `2611.00034` is an unrelated paper. Any citation must name MathDB and its URL.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/power-domination-reconstruction/README.md | sed -n '1,20p'
nl -ba README.md | sed -n '296,299p'
git log --reverse --format='%h %ad %s' --date=iso -- problems/power-domination-reconstruction/README.md | head -1

# Public primary record (MathDB; not arXiv):
# https://mathdb.com/abs/2611.00034
# https://mathdb.com/pdf/2611.00034v1
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record and catalogue summary disclose the earlier public MathDB draft of the same TAR-uniqueness theorem, qualify the record's contribution as an independent proof/Lean formalization where appropriate, and cite the MathDB URL explicitly. |
| **Actual** | The record says “This settles” Bjorkman et al. and cites only the published conjecture, first preprint, and relabelling theorem; the catalogue says “settling” Bjorkman and coauthors’ conjecture. Neither mentions the 4 November 2026 MathDB draft. |

## Proposed fix

1. Add a short literature note to `problems/power-domination-reconstruction/README.md` (opening paragraph or `## Formal scope and literature` at line 15) citing Myeongjin Kang's MathDB record 353203, `mathdb:2611.00034v1` (4 November 2026; URL `https://mathdb.com/abs/2611.00034`), stating that it is an earlier public AI-assisted, unrefereed draft containing the same TAR-uniqueness theorem and labelled core, and that its own text disclaims priority adjudication.
2. Replace or qualify “This settles” at line 3 so the record presents its own contribution as an independent proof and Lean formalization of the characterization (or states that it settles the problem independently of the earlier draft), rather than implying first resolution without disclosure.
3. Update the catalogue summary at `README.md:298` with the same qualification and MathDB reference, without changing the mathematical statement.
4. Do not cite `2611.00034` as an arXiv identifier and do not alter any Lean source, theorem statement, or proof.

## Acceptance criteria

- [ ] `problems/power-domination-reconstruction/README.md` cites MathDB 353203 / `mathdb:2611.00034v1` (4 November 2026) as an earlier public unrefereed AI-assisted draft and notes its disclaimer.
- [ ] The opening and `README.md:298` no longer present the result as first settlement without that disclosure; the recorded mathematical statement remains unchanged.
- [ ] The citation uses MathDB explicitly and does not mislabel the identifier as arXiv.
- [ ] No Lean file, theorem statement, proof, or mathematical claim is changed.

## Notes / uncertainty

The MathDB draft explicitly says “no acceptance, credit or priority is claimed” and is unrefereed; this issue does not assert that MathDB is authoritative or that its proof has been independently verified. It asks the record to disclose the earlier public statement and calibrate priority wording. The target's own proof and Lean formalization are unaffected. The MathDB site was verified through its public abstract and PDF on 2026-12-27; a direct `curl` of the HTML can return a Cloudflare challenge, while the PDF endpoint is public.

