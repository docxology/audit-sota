# Verification

Run the read-only checks from the repository root.

```bash
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 scripts/consolidate_findings.py --check
python3 scripts/render_issue_pack.py --check-index
```

`checks/validate_audit.py` checks the site snapshot hashes, recorded commit,
dataset and audit coverage, required reports, method coverage and issue pack.
`checks/validate_dataset.py` runs 45 checks on a complete tracked dataset.
The optional `--deep --source PATH` mode requires the target checkout pinned in
[the audit overview](../README.md). It adds nine checks of the files, hashes,
Lean inventory and declaration links. Read the verdict and exceptions for the
actual result. The default run does not re-hash the external PDFs.

## Derived reports

- `python3 scripts/consolidate_findings.py` rebuilds both registers from the
  reports and [reviewed guide corrections](../red-team/guide-register-edits.json).
  The corrections record the original commit, SHA-256 values and prior fields.
  The [canonical census](../red-team/live/guide_claims_canonical.json) and
  [errata](../ERRATA.md) govern the guide count. Other original findings may
  still need the errata. Use `--check` to compare both outputs without writing.
- `python3 scripts/render_issue_pack.py --index-only` refreshes the issue
  tables, counts and labels from [the manifest](../issues/issues.json). Each
  draft must have one matching entry. The wave notes are historical. Readiness
  and recorded URLs are separate fields and do not authorize submission. Use
  `--check-index` to check for drift. The no-argument command is only for a
  new pack with empty output paths. It refuses to overwrite existing work.
- The two `*.protection.json` files in
  [the captured responses](../red-team/live/all-repos/) contain only the
  response bodies. The adjacent `*.protection.raw` files retain each complete
  capture including the trailing diagnostic. A 404 records the response to that
  request and cannot establish current branch settings or access rights.

Run `python3 -m pytest -q tests` with pytest and PyYAML installed. The tests
include byte recovery checks for the original captures and findings register.

## Other regeneration steps

To rebuild the result and method summaries and then consolidate the findings, run
the following commands in a working copy and inspect the generated changes.

```sh
python3 scripts/consolidate_results.py
python3 scripts/build_method_matrix.py
python3 scripts/consolidate_findings.py
```

The separate citation run
(`python3 scripts/check_citations.py --offline`) requires both the configured
pinned source snapshot and the recorded cache. It writes the cache and citation
report even in offline mode. Review those changes separately. Hosted CI skips
that step when the source snapshot is absent.

## Quoted links

Seven issue drafts and one generated report quote Markdown from a different
repository. Opening the quoted links here resolves them beside the drafts,
where the target files do not exist. The table resolves them relative to the
cited README at revision `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
This later revision differs from the initial catalogue snapshot. The offline
checks verify the path mapping. They do not fetch the upstream files.

| Preserved record | Source document | Upstream links |
| --- | --- | --- |
| [ISSUE-079](../issues/drafts/ISSUE-079-align-the-formal-status-and-lean-link-of-the-explicit-rank-f.md) | `problems/matrix-moments-least-rank/README.md` | [`lean/CrossRank/Sanity.lean#L279`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/matrix-moments-least-rank/lean/CrossRank/Sanity.lean#L279) |
| [ISSUE-131](../issues/drafts/ISSUE-131-common-compact-support-headline-link-omits-every-measure-theorem.md) | `problems/common-compact-support/README.md` | [`GUIDE.pdf`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/common-compact-support/GUIDE.pdf), [`common-compact-support.pdf`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/common-compact-support/common-compact-support.pdf), [`lean/`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/tree/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/common-compact-support/lean), [`lean/CommonMomentSupport.lean#L278`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/common-compact-support/lean/CommonMomentSupport.lean#L278), [`lean/README.md`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/common-compact-support/lean/README.md) |
| [ISSUE-142](../issues/drafts/ISSUE-142-chebyshev-center-location-existence-prior-links-missing.md) | `problems/chebyshev-center-location/README.md` | [`lean/CenterLocation/Basic.lean#L282`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/chebyshev-center-location/lean/CenterLocation/Basic.lean#L282), [`lean/CenterLocation/Basic.lean#L293`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/chebyshev-center-location/lean/CenterLocation/Basic.lean#L293) |
| [ISSUE-144](../issues/drafts/ISSUE-144-copositive-hierarchy-theorem-1c-r-zero-missing-from-main.md) | `problems/copositive-hierarchy-strictness/README.md` | [`lean/CopositiveHierarchy/Main.lean#L21`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Main.lean#L21) |
| [ISSUE-145](../issues/drafts/ISSUE-145-chromatic-memory-positional-link-conditional-path.md) | `problems/chromatic-memory-borel-games/README.md` | [`lean/BorelVisibility.lean#L650`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/chromatic-memory-borel-games/lean/BorelVisibility.lean#L650), [`lean/BorelVisibility/Bitwise.lean#L873`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/chromatic-memory-borel-games/lean/BorelVisibility/Bitwise.lean#L873) |
| [ISSUE-150](../issues/drafts/ISSUE-150-positive-realization-order-omits-fathi-prior-paper.md) | `README.md` | [`problems/positive-realization-order/`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/tree/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/positive-realization-order) |
| [ISSUE-152](../issues/drafts/ISSUE-152-real-complex-output-feedback-summary-drops-existential.md) | `README.md` | [`problems/real-complex-output-feedback/`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/tree/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/real-complex-output-feedback) |
| [PDFREM-01](../red-team/candidates/new-audit-pdf-remaining.md) | `problems/matrix-moments-least-rank/README.md` | [`lean/CrossRank/Sanity.lean#L279`](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems/matrix-moments-least-rank/lean/CrossRank/Sanity.lean#L279) |

The unfiltered Template scan reports **14 missing local targets** in those
eight files. Five additional link examples appear in inline code. Keep these
records unchanged under the [preservation rules](../AGENTS.md). The link
profile names the eight exact files. The [repository tests](../tests/test_publication.py)
verify their hashes, revision, link destinations and the scope of that list.
A new local copy of a destination also requires review. All maintained guides
and the rest of the audit remain in the regular link check.
