---
id: ISSUE-009
title: "Define or replace the placeholder 'SOTA PROJECT' author name across citations, PDFs and metadata"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "metadata", "documentation"]
confidence: high
submit_ready: false
affected: ["README.md:5,475", "sources/site/about.html:69", "sources/site/assets/publication.js:77-79", "problems/<id>/<id>.pdf (202 research notes: Author=SOTA PROJECT and page-1 byline)", "problems/*/GUIDE.pdf (18 with Author=SOTA PROJECT; 184 missing Author)", "problems/*/lean/README.md (128 files mentioning SOTA PROJECT)", "all 202 citation.bib outputs", "/research/<id>/ citation_author and JSON-LD author (SOTA PROJECT)"]
source_finding_ids: ["SE-04", "SE-09", "SE-11", "CT-07"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-05", "FRESH-CITATIONS-08", "FRESH-SITE-FRONTEND-09"]
---

## Summary

Public-facing authorship uses the undefined placeholder 'SOTA PROJECT': the README byline and citation instructions, About page citation guidance, generated text/BibTeX citations, all 202 note PDFs (Author metadata and page-1 byline), 18 guide PDFs, 128 lean READMEs and site citation_author/JSON-LD metadata. The project uses three names in public materials (Continuable Intelligence in the repository/README title, SOTA RESEARCH on the site, SOTA PROJECT as author), with no statement defining their relationship or an accountable person/entity.

## Impact

Readers are instructed to cite an undefined placeholder; exported BibTeX and page bylines cannot be attributed to a named person or registered organization; 184 guide PDFs lack author metadata entirely. This complicates citation, attribution and correspondence.

## Evidence

- `README.md:5,475` — Line 5: '**SOTA PROJECT**' byline; line 475: 'Cite the research note by SOTA PROJECT under its title and include the Git commit you checked.'
- `sources/site/about.html:69` — 'Cite the paper by <strong>SOTA PROJECT</strong> under its title...' while the page title/nav use SOTA RESEARCH.
- `sources/site/assets/publication.js:77-79` — Text citation: `SOTA PROJECT. ${r.title}...`; BibTeX: `author = {{SOTA PROJECT}}`.
- `pdfinfo problems/*/<id>.pdf` — 202/202 research notes have Author='SOTA PROJECT'; page 1 byline shows SOTA PROJECT in 202/202.
- `pdfinfo problems/*/GUIDE.pdf` — 184/202 guide PDFs have no Author metadata; 18/202 have Author='SOTA PROJECT'.
- `grep -rl 'SOTA PROJECT' problems/*/lean/README.md | wc -l` — 128 lean READMEs mention SOTA PROJECT.
- `https://sotaresearch.org/research/token-sliding-distances/` — Citation meta, citation_author, JSON-LD author and byline say SOTA PROJECT while page title ends '· SOTA RESEARCH'.
- `README.md:1 and sources/site/about.html` — README title 'Continuable Intelligence: Mathematical Results'; site wordmark 'SOTA RESEARCH'.

## Reproduction

pdfinfo problems/*/*.pdf | rg 'Author|Title'; pdftotext -f 1 -l 1 problems/<id>/<id>.pdf - | head; grep -rn 'SOTA PROJECT' README.md sources/site/about.html sources/site/assets/publication.js problems/*/lean/README.md | head; open a result's Cite dialog and inspect the citation/BibTeX.

## Expected vs actual

| | |
|---|---|
| **Expected** | One defined, citable author/entity is used consistently across repository name, site branding, README citation instructions, PDF metadata/page bylines and formalization notes; if SOTA PROJECT is an intentional collective byline, its relationship to SOTA RESEARCH/Continuable Intelligence is explicitly defined, and guide PDFs have consistent Author metadata or a documented omission. |
| **Actual** | SOTA PROJECT is used as an unexplained placeholder across citation output, PDF metadata and bylines, while the site and repository use different names; 184 guide PDFs omit Author. |

## Proposed fix

Decide the author-of-record name (for example 'SOTA RESEARCH' or 'Continuable Intelligence') and add one defining sentence in README/About; replace placeholder strings in README, about.html, publication.js, PDF Author metadata and lean READMEs, or explicitly define 'SOTA PROJECT' as the collective author imprint. Populate Author metadata on all 202 guide PDFs or consistently omit it with an explanation; regenerate citation.bib and citation_author/JSON-LD metadata.

## Acceptance criteria

- [ ] README and About page define the author/entity used for citations and explain any relationship between SOTA PROJECT, SOTA RESEARCH and Continuable Intelligence.
- [ ] All 202 note PDFs and all guide PDFs have consistent Author metadata and page bylines, or a documented omission.
- [ ] Generated text/BibTeX citations and site citation_author/JSON-LD use the defined identity; no unexplained placeholder remains in public attribution text.

## Notes / uncertainty

Combines related audit findings. 'SOTA PROJECT' may be an intentional collective author; the defect is that it is undefined and inconsistent. submit_ready=false because choosing the author-of-record convention is a maintainer decision.
