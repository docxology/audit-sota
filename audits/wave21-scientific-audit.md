# Wave-21 new-commit audit (2026-12-27/28)

Target: `continuable-intelligence/continuable-intelligence-mathematical-results` at
`b812c16d68f9b6c5d3fe2bb81fe4b2dcaa0fe3a6` (`Correct statement summaries,
publication records and reproduction instructions (#259)`), compared with
`38b971e11fa04f4d496cd4f1a75a38e418550178`.

## Method

- Enumerated the complete `b812c16` diff and isolated the 12 substantive
  README changes from 108 modified READMEs (the other edits are
  `lake exe cache get` instructions or boilerplate).
- Compared PDF text in both revisions for all 404 changed PDFs; five PDFs
  changed text (two research notes and three guides), while the remaining
  changed PDFs retained the same text.
- Audited `README.md`, `CORRECTIONS.md`, `PUBLICATION_HISTORY.md`,
  `CITATION.cff`, `SECURITY.md`, `CONTRIBUTING.md`, `.github/CODEOWNERS`,
  `scripts/check_pdf_metadata.py`, and workflow-related statements against
  the live repository, releases, ruleset, commit history and primary sources.
- Audited the binary-rota and MUB revisions against their notes, Lean
  declarations and cited primary sources; checked the other ten semantic
  README changes against Lean and prior issue acceptance criteria.
- Ran the new metadata checker on all 202 research notes and 202 guides;
  it passed.

## Verdict

- No new critical or major scientific defect was found.
- No new false theorem, vacuous Lean statement, proof-trust defect, or
  cross-record contradiction was confirmed.
- All 12 semantic README edits were verified as corrections of existing
  confirmed issues or accurate clarifications. The new research-paper edits
  were consistent with their notes/Lean; no mathematical error was confirmed.
- One minor/P3 documentation/provenance issue was confirmed and submitted
  live: **ISSUE-199 / #261** — `CORRECTIONS.md:29` says the 27 December
  update left research papers unchanged, while the same update changed the
  explanatory text in two research-note PDFs (`binary-rota-basis-ranks-four-five.pdf`
  and `mub-ten-six-parity-classes.pdf`) and the commit/release explicitly
  describe corrections in two papers and three guides.

## Key evidence

- `CORRECTIONS.md:29`: "This update changes the guides and documentation
  only. The research papers, Lean statements and proof sources are unchanged."
- Commit `b812c16` message: "Correct the explanatory text in two papers and
  three guides."
- `git diff 38b971e..b812c16 -- problems/.../binary-rota-basis-ranks-four-five.pdf
  problems/.../mub-ten-six-parity-classes.pdf` shows changed research-note
  PDFs; text comparison confirms substantive prose changes, not metadata.
- The commit contains no `.lean` changes; the Lean statements/proofs claim
  itself is accurate. The issue is the overbroad research-paper claim.

## Other checks

- `CORRECTIONS.md` line 25's guide-verification claim, PDF metadata, removal
  of build timestamps, and the `check_pdf_metadata.py` pass were verified.
- `PUBLICATION_HISTORY.md` dates, counts, commit links, first-release facts
  and the 13-withdrawn-to-9-destination map were verified against git/GitHub
  metadata.
- The workflow trigger wording in `README.md:480` matches `on.push.branches:
  [main]`, `pull_request`, and `workflow_dispatch`.
- Prior issue #256 remains open: `b812c16` adds `.github/CODEOWNERS`, but live
  ruleset `30655988` still has `require_code_owner_review: false` and
  `required_approving_review_count: 0`; this is not re-filed as a duplicate.
- Prior issue #257's README wording is fixed in target; the live tracker remains
  open.

## Resolution

- Fix PR **#262** (`fix/wave21-corrections-paper-scope`) rewrites the line-29
  sentence to state accurately that explanatory text changed in two research
  papers and three guides while Lean statements, proofs and proof sources remain
  unchanged.
- Audit manifest and submission records updated; the issue pack now includes
  215 issues and 211 submitted live.
