# Per-result audit schema (202 catalogue records)

Each chunk agent writes `results/chunks/chunk-NN.json` and `results/chunks/chunk-NN.md`.
JSON shape:

```json
{
  "chunk": "chunk-01",
  "audited_at": "2026-12-24",
  "methods_applied": [
    "critical_review.claim_evidence_audit",
    "critical_review.citation_integrity_review",
    "critical_review.reproducibility_assessment",
    "critical_review.logical_coherence_review",
    "osint_integrity.claim_provenance_verification",
    "research_methods.evidence_grading",
    "research_methods.analytic_confidence_assessment"
  ],
  "records": [
    {
      "id": "record-id",
      "title": "...",
      "field": "...",
      "date": "YYYY-MM-DD",
      "audit_verdict": "supported | supported_with_caveats | minor_issues | material_issues | unverifiable",
      "severity": "info | low | medium | high | critical",
      "confidence": "high | medium | low",
      "one_line": "<= 30 words summary of the audit judgment",
      "summary_accuracy": {
        "verdict": "match | partial | mismatch | unverifiable",
        "notes": "compare catalogue summary, README Result, and site paper text"
      },
      "claims": [
        {
          "claim": "specific substantive claim (short quote/paraphrase)",
          "evidence_offered": "what the record offers (Lean link, cited theorem, proof sketch, PDF, none)",
          "evidence_type": "lean | citation | proof-sketch | pdf | inference | none",
          "verdict": "well-supported | hedged-adequately | overclaim | underclaim | unsupported | not-assessable",
          "severity": "info | low | medium | high",
          "note": "why; bind to file:line where possible"
        }
      ],
      "lean": {
        "declaration_links": 0,
        "links_checked": 0,
        "broken_links": [],
        "statement_file": true,
        "outside_lean_disclosed": true,
        "static_flags": [],
        "notes": "link targets, namespace/symbol mismatches, axiom/sorry/native_decide flags, CI caveat"
      },
      "citations": {
        "count_external": 0,
        "kinds": ["arxiv", "doi", "url", "book", "none"],
        "not_read_mentions": 0,
        "attribution_flags": [],
        "notes": "named sources, cited-not-read, unresolved links if known"
      },
      "reproducibility": {
        "readme": true,
        "research_pdf": true,
        "guide_pdf": true,
        "lean_dir": true,
        "lake_roots": 1,
        "toolchain": "leanprover/lean4:v4.33.1",
        "ci_note": "direct verified at fa9259a / ancestor-reused / no success evidence / not inspected",
        "notes": "build instructions present; what is outside Lean"
      },
      "priority_claims": {
        "present": false,
        "quotes": [],
        "assessment": "hedged | overclaim | unverified | well-supported | none",
        "notes": "novelty/open-question/priority language and whether source is named"
      },
      "findings": [
        {
          "finding": "concise specific finding",
          "severity": "info | low | medium | high | critical",
          "confidence": "high | medium | low",
          "evidence_ref": "path:line or URL",
          "method_ids": ["critical_review.claim_evidence_audit"]
        }
      ],
      "strengths": [],
      "gaps": [],
      "next_check": "single most discriminating next check"
    }
  ]
}
```

Rules:
- Cover every record in the assigned chunk, exactly once, preserving id/title.
- At least 1 claim per record and at least 1 finding per record; per-record verdict must be justified.
- Distinguish observations from inferences; do not assert mathematical falsehood without checking; use `not-assessable` for claims needing specialist proof verification beyond static evidence.
- `severity` is the highest material issue in the record (info if none).
- Apply the 7 core CogSecSkills methods above to every record; name them in `methods_applied` and finding `method_ids`.
- Markdown chunk file: summary table (id | verdict | severity | confidence | one-line) plus notable issues, with format links to JSON.
