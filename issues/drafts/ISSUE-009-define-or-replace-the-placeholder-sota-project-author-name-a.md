---
id: ISSUE-009
title: "Define or replace the placeholder 'SOTA PROJECT' author name across citations, PDFs and metadata"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "metadata", "documentation"]
confidence: high
submit_ready: true
affected: ["README.md:5,475", "sources/site/about.html:69", "sources/site/assets/publication.js:77-79", "problems/<id>/<id>.pdf (202 research notes: Author=SOTA PROJECT and page-1 byline)", "problems/*/GUIDE.pdf (18 with Author=SOTA PROJECT; 184 missing Author)", "problems/*/lean/README.md (128 files mentioning SOTA PROJECT)", "all 202 citation.bib outputs", "/research/<id>/ citation_author and JSON-LD author (SOTA PROJECT)"]
source_finding_ids: ["SE-04", "SE-09", "SE-11", "CT-07"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-05", "FRESH-CITATIONS-08", "FRESH-SITE-FRONTEND-09"]
---

## Summary

Public-facing authorship uses the undefined placeholder 'SOTA PROJECT': the README byline and citation instructions, About page citation guidance, generated text/BibTeX citations, all 202 research-note PDFs (Author metadata and page-1 byline), 18 guide PDFs, 128 Lean READMEs and live site citation_author/JSON-LD metadata. The project uses three names in public materials (Continuable Intelligence in the repository/README title, SOTA RESEARCH on the site, SOTA PROJECT as author), with no statement defining their relationship or an accountable person/entity.

## Impact

Readers are instructed to cite an undefined placeholder; exported BibTeX and page bylines cannot be attributed to a named person or registered organization; 184 guide PDFs lack author metadata entirely. This complicates citation, attribution and correspondence.

## Evidence

- `README.md:5,475` — Line 5 is the byline `**SOTA PROJECT**`; line 475 says: 'Cite the research note by SOTA PROJECT under its title and include the Git commit you checked.'
- `https://sotaresearch.org/about.html` — Line 69 says 'Cite the paper by SOTA PROJECT under its title...' while the page title and navigation use SOTA RESEARCH.
- `https://sotaresearch.org/assets/publication.js` — Line 77 generates `SOTA PROJECT. ${r.title}...`; line 79 generates BibTeX `author = {{SOTA PROJECT}}`.
- `pdfinfo` over `problems/*/*.pdf` at commit d4a06d4 — 202/202 research notes have `Author: SOTA PROJECT`; page 1 of all 202 notes shows the SOTA PROJECT byline (`pdftotext -f 1 -l 1`).
- `pdfinfo` over `problems/*/GUIDE.pdf` at commit d4a06d4 — 184/202 guide PDFs have no Author metadata; 18/202 have `Author: SOTA PROJECT`.
- `grep -rl 'SOTA PROJECT' problems/*/lean/README.md | wc -l` — 128 Lean READMEs mention SOTA PROJECT.
- `https://sotaresearch.org/research/token-sliding-distances/` — `citation_author`, JSON-LD `author` and the page byline say SOTA PROJECT while the page title ends `· SOTA RESEARCH` and the repository title at `README.md:1` is 'Continuable Intelligence: Mathematical Results'.
- Live site wordmark on https://sotaresearch.org/about.html is SOTA RESEARCH.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results && git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '1p;5p;475p' README.md
for f in problems/*/*.pdf; do a=$(pdfinfo "$f" 2>/dev/null | awk -F': *' '/^Author:/{print $2}'); if [ "${f##*/}" = "GUIDE.pdf" ]; then echo "guide ${a:-none}"; else echo "note ${a:-none}"; fi; done | sort | uniq -c
pdftotext -f 1 -l 1 problems/token-sliding-distances/token-sliding-distances.pdf - | sed -n '1,4p'
grep -rl 'SOTA PROJECT' problems/*/lean/README.md | wc -l
curl -sS https://sotaresearch.org/about.html | grep -n 'SOTA PROJECT\|SOTA RESEARCH' | head
curl -sS https://sotaresearch.org/assets/publication.js | grep -n 'SOTA PROJECT'
curl -sS https://sotaresearch.org/research/token-sliding-distances/ | grep -n 'citation_author\|ld+json' | head

## Expected vs actual

| | |
|---|---|
| **Expected** | One defined, citable author/entity is used consistently across repository name, site branding, README citation instructions, PDF metadata/page bylines and formalization notes; if SOTA PROJECT is an intentional collective byline, its relationship to SOTA RESEARCH/Continuable Intelligence is explicitly defined, and guide PDFs have consistent Author metadata or a documented omission. |
| **Actual** | SOTA PROJECT is used as an unexplained placeholder across citation output, PDF metadata and bylines, while the site and repository use different names; 184 guide PDFs omit Author. |

## Proposed fix

Decide the author-of-record name (for example 'SOTA RESEARCH' or 'Continuable Intelligence') and add one defining sentence in README/About; replace placeholder strings in README, about.html, publication.js, PDF Author metadata and Lean READMEs, or explicitly define 'SOTA PROJECT' as the collective author imprint. Populate Author metadata on all 202 guide PDFs or consistently omit it with an explanation; regenerate citation.bib and citation_author/JSON-LD metadata.

## Acceptance criteria

- [ ] README and About page define the author/entity used for citations and explain any relationship between SOTA PROJECT, SOTA RESEARCH and Continuable Intelligence.
- [ ] All 202 research-note PDFs and all guide PDFs have consistent Author metadata and page bylines, or a documented omission.
- [ ] Generated text/BibTeX citations and site citation_author/JSON-LD use the defined identity; no unexplained placeholder remains in public attribution text.

## Notes / uncertainty

'SOTA PROJECT' may be an intentional collective author; the defect is that it is undefined and inconsistent across the repository, PDFs and live site metadata. Choosing the author-of-record convention is a maintainer decision; the issue asks for one defining public statement or consistent replacement.
