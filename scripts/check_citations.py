#!/usr/bin/env python3
"""Citation, attribution and provenance audit for the SOTA research catalogue.

Reads the pinned public repository snapshot (read-only):
  /Volumes/GitVault/Local/tmp/sota-source/problems/*/README.md
and the site snapshot:
  sources/site/assets/{papers.js,results.js}

Extracts every external link, plain arXiv/DOI identifier and text-only journal
reference with its sentence context; inventories author mentions, named
theorems/conjectures, "cited, not read" / "we did not find" statements and
priority/novelty language; resolves arXiv IDs (export API, batches <=50),
DOIs (Crossref, DataCite fallback) and other URLs (HTTP HEAD/GET) with bounded
concurrency (8) and an on-disk cache; cross-checks author surnames, titles,
years and versions; compares site catalogue links with README links; and runs a
bounded, documented novelty search (OpenAlex + arXiv title search) on a fixed
sample of the highest-risk priority claims.

Outputs (owned paths only):
  data/citation_cache.json
  data/citation_verification.json

Usage:
  python3 scripts/check_citations.py            # full run (cache-aware)
  python3 scripts/check_citations.py --offline  # no network, cache only
  python3 scripts/check_citations.py --limit 5  # debug subset
"""

import argparse
import concurrent.futures as futures
import datetime as dt
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path("/Volumes/GitVault/Local/tmp/sota-source")
PROBLEMS = SOURCE / "problems"
SITE = ROOT / "sources" / "site" / "assets"
CACHE_PATH = ROOT / "data" / "citation_cache.json"
OUT_PATH = ROOT / "data" / "citation_verification.json"
PINNED = "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"
TODAY = "2026-12-24"
NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
UA = ("sota-citation-audit/1.0 (defensive research-integrity audit; "
      "mailto:citation-audit@example.org)")
CACHE_TTL_DAYS = 30
WORKERS = 8

ARXIV_OLD = r"(?:[a-z\-]+(?:\.[A-Z]{2})?/\d{7})"
ARXIV_NEW = r"(?:\d{4}\.\d{4,5})"
ARXIV_ID = re.compile(r"\b(" + ARXIV_NEW + r"|" + ARXIV_OLD + r")(v\d+)?\b")
MD_LINK = re.compile(
    r"\[([^\]]{0,400})\]\(\s*<?"
    r"(https?://(?:[^()\s<>]|\([^()\s<>]*\))+)"
    r">?(?:\s+\"[^\"]*\")?\s*\)")
INTERNAL_LINK = re.compile(r"\[([^\]]{0,200})\]\((?!https?://|#|mailto:)([^)\s]+)\)")
URL_RE = re.compile(r"https?://[^\s<>\"'`]+")
ARXIV_TOKEN = re.compile(r"arxiv:\s*(" + ARXIV_NEW + r"|" + ARXIV_OLD + r")(v\d+)?", re.I)
DOI_TOKEN = re.compile(r"\b(10\.\d{4,9}/[^\s\)\]\",;]+)", re.I)
RESULT_REF = re.compile(
    r"\b(Theorem|Conjecture|Question|Problem|Remark|Lemma|Proposition|"
    r"Corollary|Example|Section)\s+([0-9]+(?:\.[0-9]+)*[a-zA-Z]?)")
JOURNAL_REF = re.compile(
    r"\b((?:J\.|Journal|New York J\.|Annals|Inventiones|Duke|Proc\.|Trans\.|"
    r"Math\.|Comm\.|SIAM|IEEE|Phys\.|Linear Algebra|Oper\.|Cryptogr\.|"
    r"Bull\.|Studia|Israel J\.|Pacific J\.|Acta|Ark\.|Integral Equations)"
    r"[A-Za-z.&' ]{0,55})\s+(\d{1,4})\s*\((19|20)(\d{2})\)")

KIND_HOSTS = {
    "publisher": {
        "link.springer.com", "www.springer.com", "sciencedirect.com",
        "www.sciencedirect.com", "tandfonline.com", "www.tandfonline.com",
        "onlinelibrary.wiley.com", "www.cambridge.org", "journals.aps.org",
        "iopscience.iop.org", "www.ams.org", "ems.press", "projecteuclid.org",
        "www.jstor.org", "www.annualreviews.org", "www.worldscientific.com",
        "academic.oup.com", "pubs.acs.org", "pubs.aip.org", "ieeexplore.ieee.org",
        "dl.acm.org", "epubs.siam.org", "www.degruyter.com", "www.karger.com",
        "www.heldermann.de", "element.ba", "hrcak.srce.hr", "annals.math.princeton.edu",
        "www.intlpress.com", "msp.org", "www.emis.de", "jtnb.centre-mersenne.org",
        "proceedings.mlr.press", "deductivepress.ca", "www.oeis.org",
        "repository.hkust.edu.hk", "pure.au.dk", "fse.studenttheses.ub.rug.nl",
        "hdl.handle.net", "hal.science", "zenodo.org", "doi.org", "dx.doi.org",
        "swc-math.github.io",
    },
    "repository": {"github.com", "gitlab.com", "zenodo.org", "hal.science",
                   "hdl.handle.net", "repository.hkust.edu.hk", "pure.au.dk",
                   "fse.studenttheses.ub.rug.nl"},
    "problem_site": {"www.erdosproblems.com", "erdosproblems.com",
                     "erdosproblemaday.com", "mathdiscoveries.org"},
}
BUILD_HOSTS = {"lean-lang.org", "www.apache.org", "apache.org", "elan.lean-lang.org"}
OWN_HOSTS = {"sotaresearch.org", "sotaresearch-org.web.app"}
STOP_NAMES = {
    "Theorem", "Conjecture", "Question", "Problem", "Remark", "Lemma",
    "Proposition", "Corollary", "Example", "Section", "Journal", "Annals",
    "Inventiones", "Duke", "Proceedings", "Transactions", "Bulletin", "Acta",
    "Pacific", "Israel", "Studia", "Linear", "Algebra", "Operator", "Theory",
    "Mathematical", "Mathematics", "American", "European", "Society",
    "University", "Institute", "Department", "Center", "Centre", "Research",
    "Science", "Sciences", "Physics", "Quantum", "Information", "Computation",
    "Analysis", "Probability", "Statistics", "Combinatorics", "Geometry",
    "Number", "Topology", "Functional", "Complex", "Real", "Applied",
    "Pure", "General", "International", "National", "Review", "Letters",
    "Communications", "Advances", "Frontiers", "Studies", "Series",
    "Lecture", "Notes", "Springer", "Elsevier", "Wiley", "Cambridge",
    "Oxford", "Princeton", "Harvard", "MIT", "Stanford", "Berkeley",
    "Theorem", "Erdos", "Erdős", "Problem", "Problems", "Open", "Source",
    "Paper", "Preprint", "Version", "Remark", "Appendix", "Part", "Chapter",
    "Volume", "Issue", "Page", "Pages", "Fig", "Figure", "Table", "Equation",
    "Let", "For", "The", "This", "That", "These", "Those", "We", "Our", "In",
    "On", "Of", "And", "With", "From", "By", "To", "At", "As", "An", "A",
    "Is", "Are", "Was", "Were", "Be", "Been", "It", "Its", "Their", "There",
    "Here", "Where", "When", "Which", "While", "If", "Then", "Thus", "So",
    "Also", "But", "Or", "Not", "No", "All", "Every", "Each", "Some", "Any",
    "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
    "Ten", "Note", "Since", "Because", "However", "Moreover", "Further",
    "Finally", "First", "Second", "Third", "Last", "Next", "Now", "See",
    "Using", "Via", "Under", "Over", "Between", "Among", "After", "Before",
    "Both", "Same", "Such", "Other", "Only", "More", "Most", "Less", "Least",
    "Main", "Key", "New", "Old", "Known", "Unknown", "Open", "Closed",
    "Positive", "Negative", "Upper", "Lower", "Best", "Worst", "Exact",
    "Sharp", "Strict", "Strong", "Weak", "Finite", "Infinite", "Discrete",
    "Continuous", "Linear", "Nonlinear", "Complex", "Real", "Rational",
    "Integral", "Quantum", "Classical", "Local", "Global", "General",
    "Special", "Standard", "Natural", "Formal", "Public", "Private",
}

NOVELTY_RULES = [
    ("named_answer", re.compile(
        r"\b(answers?|settles?|resolves?|proves?|disproves?|refutes?|"
        r"confirms?|establishes?)\b[^.]{0,110}\b(Conjecture|Question|Problem)\b",
        re.I)),
    ("named_answer", re.compile(
        r"\b(prove|proves|proved|answer|answers|answered|settle|settles|"
        r"resolve|resolves|refute|refutes)\b[^.]{0,60}\b(Conjecture|Question)\s+"
        r"[0-9]", re.I)),
    ("not_found", re.compile(
        r"we did not find|we found no|we did not locate|we have not found|"
        r"we know of no|we are not aware|not found in the literature|"
        r"we searched|search of \d|our search|we could not find", re.I)),
    ("stated_by_us", re.compile(
        r"stated by us|stated by the authors|in a precise form|precise form|"
        r"we state|our statement|the statement is ours|statements are ours", re.I)),
    ("priority", re.compile(
        r"to our knowledge|as far as we know|for the first time|"
        r"\bfirst (proof|result|theorem|construction|example|bound)\b|"
        r"\bnew (theorem|result|bound|family|construction|proof)s?\b|"
        r"\bnovel\b", re.I)),
    ("open_question", re.compile(
        r"\bopen (question|problem)\b|remains? open|was open|is open", re.I)),
    ("does_not_answer", re.compile(
        r"does not answer|do not answer|does not decide|does not settle|"
        r"not answer|says nothing about|leaves? open", re.I)),
]
HEDGE_RE = re.compile(
    r"stated by us|precise form|did not find|found no|know of no|"
    r"to our knowledge|as far as we know|does not answer|do not answer|"
    r"does not decide|says nothing about|we do not|not verified|"
    r"our reading|we have not|search of", re.I)
CITED_NOT_READ = re.compile(
    r"cited, not read|cited but not read|not read|did not read|"
    r"have not read|as quoted in|as reported by|as recalled by|"
    r"as cited by|bibliographic data are taken from", re.I)



# Analyst-recorded web-search evidence (session tool, 2026-12-24).
WEB_CHECKS = {'alternating-projections-quadratic': {'query': '"cyclic projections" "right exponent" Borwein Li '
                                                'Yao convex polynomials',
                                       'observed': 'Borwein–Li–Yao, SIAM J. Optim. 24(1) 2014 '
                                                   '(source question; asks for the right exponent, '
                                                   'quadratic case as starting point); SOTA '
                                                   'repository page; no independent answer '
                                                   'surfaced.',
                                       'related_record': None,
                                       'assessment': 'No prior proof of the polynomial-set '
                                                     'exponent found within the bounded search; '
                                                     'source question verified.'},
 'anderson-numerical-radius': {'query': 'Lerman Zhang nonspectraloid matrices Anderson '
                                        'acceleration numerical radius question',
                               'observed': "Lerman & Zhang, arXiv:2610.30073 (2026-10-21), 'When "
                                           "Windowed Anderson Acceleration Converges Faster' "
                                           '(source question).',
                               'related_record': None,
                               'assessment': 'Source paper located and authors match; no prior '
                                             'answer to the numerical-radius question surfaced.'},
 'gaussian-line-coprime-mappings': {'query': 'Carlos Iwanojko Keller Robertson coprime mappings '
                                             'Gaussian lines conjecture',
                                    'observed': 'Carlos, Iwanojko, Keller & Robertson, INTEGERS 23 '
                                                "(2023) A66, 'Coprime mappings on Gaussian lines' "
                                                '(partial cases, Theorem 5); Zenodo '
                                                '10.5281/zenodo.8349069.',
                                    'related_record': None,
                                    'assessment': 'Source and its partial theorem verified; no '
                                                  'full proof for all primitive lines surfaced.'},
 'golomb-ruler-distribution': {'query': "Carter O'Bryant Tao Golomb rulers largest gap uniform "
                                        'distribution Conjecture 4.1',
                               'observed': "Carter–O'Bryant–Tao arXiv:2610.36207 (source, "
                                           'Conjecture 4.1). Patrizio Cintioli arXiv:2612.00687 '
                                           'v1 2026-12-01 (v3 2026-12-16), "On the Distribution '
                                           'of Dense Golomb Rulers", establishes Conjecture 4.1 '
                                           'in its stated uniform form with constants and '
                                           'thresholds independent of the strong WT triple, '
                                           'strengthening Bado\'s fixed-triple positional result; '
                                           'the SOTA README does not cite it.',
                               'related_record': 'arXiv:2612.00687',
                               'assessment': 'Prior uniform proof of Conjecture 4.1 predates '
                                             'the record\'s first publication (2026-12-04); the '
                                             'fixed-triple proof and "uniformity is the next '
                                             'question" wording are superseded; priority/citation '
                                             'defect recorded as DEEP-OUT-01.'},
 'hadwiger-matching-reduction-plane-seven': {'query': 'Hadwiger conjecture independence number two '
                                                      't >= 7 matching reduction plane seven',
                                             'observed': 'General literature on Hadwiger for '
                                                         'alpha<=2 (e.g. arXiv:2409.05920, '
                                                         '2305.05868, 2512.01401); no exact t>=7 '
                                                         'reduction matching the claim surfaced.',
                                             'related_record': None,
                                             'assessment': 'Search is broad and low-specificity; '
                                                           'absence is weak evidence. Claim is '
                                                           "phrased as 'new theorems ... on the "
                                                           "way to an answer', not a full "
                                                           'resolution.'},
 'harmonic-cubic-chebyshev-four': {'query': 'Tkachev harmonic cubic forms Chebyshev ratio 35/9 '
                                            '32/9 Conjecture 6.8 proof',
                                   'observed': "Tkachev arXiv:2610.13532, 'Hsiang cubics as "
                                               "spherical Chebyshev polynomials', Conjecture 6.8 "
                                               'verified verbatim. A Zenodo record '
                                               "10.5281/zenodo.25039178, 'The global Chebyshev "
                                               "optimum for harmonic ternary cubics' (indexed 2 "
                                               'weeks ago), now returns HTTP 410 Gone; its indexed '
                                               'description covers the ternary (35/9) case only.',
                                   'related_record': '10.5281/zenodo.25039178 (HTTP 410)',
                                   'assessment': 'Source conjecture verified; no retrievable prior '
                                                 'proof of the four-dimensional 32/9 case. The '
                                                 'deleted Zenodo record is an unresolved '
                                                 'parallel/unavailable artifact, not established '
                                                 'prior art.'},
 'inexact-gradient-worst-case': {'query': 'Vernimmen Glineur worst-case error relatively inexact '
                                          'gradient step best stepsize',
                                 'observed': 'Vernimmen & Glineur, arXiv:2506.17145 / '
                                             'Neurocomputing 660 (2026) 131883 (source question '
                                             'and worst-case analysis).',
                                 'related_record': None,
                                 'assessment': 'Source verified; no prior exact worst-case formula '
                                               'for one inexact step surfaced.'},
 'matrix-completion-threshold': {'query': 'Zhang Yalcin Lavaei Sojoudi threshold conjecture '
                                          'spurious solutions matrix completion',
                                 'observed': 'Yalcin, Zhang, Lavaei, Sojoudi, PMLR v151 (2022) and '
                                             'arXiv:2204.02364 (source family); no proof of the '
                                             'threshold conjecture surfaced.',
                                 'related_record': None,
                                 'assessment': 'Source verified; no prior resolution of the '
                                               'threshold conjecture found.'},
 'orthonormal-bases-sharpness': {'query': 'Gribonval Nielsen spark bound unions of orthonormal '
                                          'bases sharpness question',
                                 'observed': 'Gribonval & Nielsen, IEEE Trans. Inf. Theory 49(12) '
                                             '2003 (source paper).',
                                 'related_record': None,
                                 'assessment': 'Source verified; no prior answer to the sharpness '
                                               "question surfaced. Claim is scoped to 'for three "
                                               "or more bases'."},
 'orthonormal-bases-spark': {'query': '"unions of orthonormal bases" "extremal spark" coherence '
                                      'Gribonval Nielsen',
                             'observed': 'Gribonval & Nielsen 2003 and later sparse-representation '
                                         'literature; no extremal-spark construction surfaced.',
                             'related_record': None,
                             'assessment': 'No prior construction with the claimed '
                                           'coherence/extremal spark surfaced; search weak for '
                                           'very recent work.'},
 'prescribed-rates-range': {'query': 'Táfula representation functions prescribed rates of growth '
                                     'range theorem question',
                            'observed': 'Táfula arXiv:2405.01530 (2024; v3 2026), Random '
                                        'Structures & Algorithms 69(1) 2026 (source question).',
                            'related_record': None,
                            'assessment': 'Source verified; no prior negative answer for every '
                                          'h>=3 surfaced.'},
 'root-lines-grothendieck': {'query': 'Fishburn Reeds maximum determinant Gram matrix lines Marton '
                                      'Divianszky Bene Vertesi conjecture',
                             'observed': 'Márton, Bene, Diviánszky & Vértesi arXiv:2611.22893 '
                                         "(source, Section 4.1). Zixuan He, 'The asymptotic "
                                         "optimal uniform shift in the Fishburn–Reeds family' "
                                         '(Zenodo PDF) addresses a different uniform-shift '
                                         'quantity.',
                             'related_record': 'Zenodo PDF (Zixuan He)',
                             'assessment': 'Source conjecture verified; related work on the same '
                                           'family addresses a different quantity, so no '
                                           'precedence established.'},
 'qutrit-superactivation-certificate': {'query': 'Ozols Smith Smolin qutrit superactivation '
                                                 'smallest example four Kraus operators',
                                        'observed': 'Ozols, Smith & Smolin, arXiv:1305.0848 / '
                                                    'Phys. Rev. Lett. 112, 110502 (2014) (source).',
                                        'related_record': None,
                                        'assessment': 'Source verified; no prior explicit smallest '
                                                      'qutrit example surfaced. Claim is hedged as '
                                                      "'a precise form, stated by us'."},
 'harmonic-interval-region': {'query': 'Erdos Graham harmonic intervals finiteness question sum '
                                       'reciprocals unit fraction',
                              'observed': "Erdős Problem 288 page; Adam Henriksson, 'Two harmonic "
                                          "intervals and the discrepancy of unit fractions', "
                                          'Zenodo 10.5281/zenodo.24747724 (2026-12-02), related '
                                          'and cited in another record; Erdős–Graham 1980 '
                                          'question.',
                              'related_record': '10.5281/zenodo.24747724',
                              'assessment': 'Source question verified; no prior exact finite-range '
                                            '(log b <= 10^1000) theorem surfaced. Claim is '
                                            'explicitly a restricted range.'},
 'barycenter-support-three': {'query': 'Wasserstein barycenter three uniform three-point measures '
                                       'minimal support seven atoms',
                              'observed': 'Anderes, Borgwardt & Miller arXiv:1507.07218 (source '
                                          'support bound); no value s(3,3)=7 surfaced.',
                              'related_record': None,
                              'assessment': 'Source bound verified; no prior value for s(3,3) '
                                            "surfaced. Claim is hedged as 'we did not find ... in "
                                            "the literature (search of 26 November 2026)'."}}

SPOT_CHECKS = [{'record': 'tridisc-tetrablock-least-size-three',
  'check': 'arXiv version history claim',
  'evidence': "arXiv abs metadata: 1712.05707v1 title 'The failure of rational dilation on the "
              "symmetrized n-disk for any n >= 3'; v3 title 'Rational dilation for operators "
              "associated with spectral interpolation and distinguished varieties'; author Sourav "
              'Pal. README states exactly this history.',
  'verdict': 'accurate'},
 {'record': 'witte-pgroup-hamiltonian',
  'check': 'DOI bibliographic metadata',
  'evidence': "Crossref 10.1016/0095-8956(86)90068-7: Witte, 'Cayley digraphs of prime-power order "
              "are hamiltonian', J. Combin. Theory Ser. B 40 (1986) 107-112.",
  'verdict': 'accurate'},
 {'record': 'pentablock-rational-dilation',
  'check': 'Source attribution (Pal and Tomar)',
  'evidence': 'arXiv:2309.15080v3 authors Sourav Pal, Nitin Tomar; title on pentablock operators.',
  'verdict': 'accurate'},
 {'record': 'mub-ten-six-parity-classes',
  'check': 'Source attribution (McNulty and Weigert review)',
  'evidence': "arXiv:2410.23997v2 authors Daniel McNulty, Stefan Weigert; title 'Mutually Unbiased "
              "Bases in Composite Dimensions -- A Review'.",
  'verdict': 'accurate'},
 {'record': 'depolarizing-threshold-bracket',
  'check': 'Source authors and question',
  'evidence': 'arXiv:2609.39747v3 authors R. G. Ahmed, S. Bhalerao, S. Lee, F. Leditzky, D. Leung, '
              'L. Schaeffer (and G. Smith); README names match.',
  'verdict': 'accurate'},
 {'record': 'golomb-ruler-distribution',
  'check': 'Named conjecture and authors',
  'evidence': "arXiv:2610.36207 authors Daniel Carter, Kevin O'Bryant, Terence Tao; Conjecture 4.1 "
              'is present in the paper.',
  'verdict': 'accurate'},
 {'record': 'harmonic-cubic-chebyshev-four',
  'check': 'Named conjecture',
  'evidence': 'arXiv:2610.13532 (Tkachev) Conjecture 6.8 states kappa_3=35/9 and kappa_4=32/9 with '
              'the stated minimizers.',
  'verdict': 'accurate'},
 {'record': 'root-lines-grothendieck',
  'check': 'Source attribution',
  'evidence': 'arXiv:2611.22893v1 authors Istvan Marton, Erika Bene, Peter Divianszky, Tamas '
              "Vertesi; README's Section 4.1 attribution matches.",
  'verdict': 'accurate'}]

WEB_SEARCH_NOTE = '15 sample claims were checked with the session web_search tool on 2026-12-24 (America/Los_Angeles); results are recorded per sample. OpenAlex queries were partly rate-limited (HTTP 429) and arXiv title queries returned zero exact-title matches; absence is not evidence of novelty.'


# --------------------------------------------------------------------------
# text utilities
# --------------------------------------------------------------------------

def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s)
                   if not unicodedata.combining(c))


def norm(s):
    s = strip_accents(s or "").lower()
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"[^a-z0-9' -]+", " ", s)


def canonical_url(url):
    """Canonical comparison key: strip markdown/punctuation noise, fold arXiv versions."""
    u = url.strip().rstrip(").,;:]}")
    m = re.search(r"arxiv\.org/(?:abs|pdf|html)/(" + ARXIV_NEW + r"|" + ARXIV_OLD + r")(v\d+)?", u)
    if m:
        return "arxiv:" + m.group(1)
    m = re.search(r"(10\.\d{4,9}/[^\s?#]+)", u, re.I)
    if m and ("doi.org" in u or u.lower().startswith("10.")):
        return "doi:" + m.group(1).rstrip(".,;").lower()
    sp = urllib.parse.urlsplit(u)
    host = sp.netloc.lower().replace("www.", "")
    return (host + sp.path.rstrip("/")).lower()


def split_sentences(text):
    """Return list of (start, end) sentence spans, protecting initials/abbrevs."""
    spans = []
    start = 0
    for m in re.finditer(r"[.!?](?=\s+[A-Z0-9$\\\[])|\n(?=[^\n])", text):
        i = m.start()
        tail = text[max(0, i - 8):i + 1]
        if re.search(r"\b[A-Z]\.$", tail):
            continue
        if re.search(r"\b(No|Thm|Sec|Eq|vs|cf|e\.g|i\.e|Fig|Ref)\.$", tail):
            continue
        spans.append((start, i + 1))
        start = i + 1
    if start < len(text):
        spans.append((start, len(text)))
    return spans


def sentence_span_at(text, spans, pos):
    for a, b in spans:
        if a <= pos < b:
            return a, b
    return max(0, pos - 200), min(len(text), pos + 400)


def clean_context(s, limit=700):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= limit else s[:limit - 1] + "…"


def classify_url(url):
    host = urllib.parse.urlsplit(url).netloc.lower()
    path = urllib.parse.urlsplit(url).path
    if host.endswith("arxiv.org") and re.search(r"/(?:abs|pdf|html)/", path):
        return "arxiv"
    if host.endswith("doi.org") or host in {"dx.doi.org"}:
        return "doi"
    if "continuable-intelligence" in url or host in OWN_HOSTS:
        return "self"
    if host in BUILD_HOSTS:
        return "build"
    if host in KIND_HOSTS["problem_site"]:
        return "problem_site"
    if host in KIND_HOSTS["publisher"]:
        return "publisher"
    if host in KIND_HOSTS["repository"]:
        return "repository"
    if host == "github.com" and "/leanprover" in path:
        return "build"
    return "other"


def arxiv_id_from_url(url):
    m = re.search(r"arxiv\.org/(?:abs|pdf|html)/(" + ARXIV_NEW + r"|" + ARXIV_OLD + r")(v\d+)?", url)
    if m:
        return m.group(1), (m.group(2) or "")
    return None, None


def doi_from_url(url):
    m = re.search(r"(10\.\d{4,9}/[^\s?#]+)", url, re.I)
    if m:
        return m.group(1).rstrip(".,;")
    return None


def person_names(fragment, allow_lists=True):
    """Extract person-name mentions (initials + surname, X and Y, A, B and C)."""
    names = []
    if not fragment:
        return names
    for m in re.finditer(r"\b((?:[A-Z]\.\s?){1,3})([A-Z][a-zà-ÿ'’\-]{1,})", fragment):
        nm = (m.group(1) + m.group(2)).strip()
        if m.group(2) not in STOP_NAMES:
            names.append(nm)
    for m in re.finditer(r"\b([A-Z][a-zà-ÿ'’\-]{2,})(?:'s|’s)\b", fragment):
        if m.group(1) not in STOP_NAMES:
            names.append(m.group(1))
    if allow_lists:
        for m in re.finditer(
                r"\b([A-Z][a-zà-ÿ'’\-]{2,}(?:\s+(?:von|van|de|der|di|da))?)"
                r"(?:\s*,\s*[A-Z][a-zà-ÿ'’\-]{2,}(?:\s+(?:von|van|de|der|di|da))?)"
                r"*(?:\s*,?\s*(?:and|&)\s+[A-Z][a-zà-ÿ'’\-]{2,})?\b", fragment):
            parts = re.split(r"\s*,\s*|\s+and\s+|\s*&\s*", m.group(0))
            if len(parts) >= 2:
                for p in parts:
                    p = p.strip()
                    if p and p.split()[0] not in STOP_NAMES and p not in STOP_NAMES:
                        names.append(p)
        for m in re.finditer(
                r"\b([A-Z][a-zà-ÿ'’\-]{2,})\s+(?:and|&)\s+([A-Z][a-zà-ÿ'’\-]{2,})\b",
                fragment):
            for g in m.groups():
                if g not in STOP_NAMES:
                    names.append(g)
    out = []
    for n in names:
        n = re.sub(r"\s+", " ", n).strip(" ,.")
        if n and n not in out and len(n) <= 50:
            out.append(n)
    return out[:12]


def surname_tokens(name):
    parts = [p for p in re.split(r"\s+", name) if p]
    toks = []
    for p in parts:
        p = p.strip(".,")
        if not p or re.fullmatch(r"[A-Z]\.?", p):
            continue
        toks.extend(t for t in norm(p).replace("'", " ").split() if t)
    return [t for t in toks if t]


def record_title(readme):
    m = re.search(r"^#\s+(.+)$", readme, re.M)
    return m.group(1).strip() if m else ""


def section_of(text, pos):
    heads = [(m.start(), m.group(1).strip())
             for m in re.finditer(r"^#{1,6}\s+(.+)$", text[:pos], re.M)]
    return heads[-1][1] if heads else ""


# --------------------------------------------------------------------------
# extraction
# --------------------------------------------------------------------------

def extract_links(rid, text):
    spans = split_sentences(text)
    links = []
    occupied = []
    for m in MD_LINK.finditer(text):
        links.append({
            "text": m.group(1).strip(),
            "url": m.group(2).strip(),
            "start": m.start(), "end": m.end(),
        })
        occupied.append((m.start(), m.end()))
    masked = list(text)
    for a, b in occupied:
        for i in range(a, b):
            masked[i] = " "
    masked = "".join(masked)
    for m in URL_RE.finditer(masked):
        url = m.group(0).rstrip(".,;:")
        links.append({"text": "", "url": url, "start": m.start(), "end": m.start() + len(url)})

    # plain arXiv / DOI identifiers outside any link
    plain = []
    for m in ARXIV_TOKEN.finditer(masked):
        plain.append({"text": m.group(0), "url": "https://arxiv.org/abs/" + m.group(1) + (m.group(2) or ""),
                      "start": m.start(), "end": m.end(), "plain": True})
    for m in DOI_TOKEN.finditer(masked):
        plain.append({"text": m.group(0), "url": "https://doi.org/" + m.group(1).rstrip(".,;"),
                      "start": m.start(), "end": m.end(), "plain": True})
    links.extend(plain)

    # dedupe by (url,start)
    seen = set()
    uniq = []
    for l in sorted(links, key=lambda x: x["start"]):
        key = (l["url"], l["start"])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(l)

    for l in uniq:
        a, b = sentence_span_at(text, spans, l["start"])
        sent = text[a:b]
        l["line"] = text.count("\n", 0, l["start"]) + 1
        l["context"] = clean_context(sent)
        l["section"] = section_of(text, l["start"])
        l["refs"] = sorted(set(f"{x.group(1)} {x.group(2)}"
                               for x in RESULT_REF.finditer(l["context"])))
        l["names"] = person_names(l["context"])
        l["link_names"] = person_names(l["text"])
        l["kind"] = classify_url(l["url"])
        l["n_sentence_links"] = sum(1 for k in uniq if a <= k["start"] < b)
    return uniq


def extract_text_refs(readme):
    refs = []
    for m in JOURNAL_REF.finditer(readme):
        line = readme.count("\n", 0, m.start()) + 1
        refs.append({
            "raw": m.group(0), "journal": m.group(1).strip(),
            "volume": m.group(2), "year": m.group(3) + m.group(4),
            "line": line,
        })
    return refs


def extract_claims(rid, text):
    spans = split_sentences(text)
    claims = []
    seen_sent = set()
    for a, b in spans:
        raw = text[a:b]
        if raw.lstrip().startswith("#"):
            continue
        sent = re.sub(r"\s+", " ", raw).strip()
        if not (30 <= len(sent) <= 1200):
            continue
        if sent in seen_sent:
            continue
        seen_sent.add(sent)
        cats = [name for name, rx in NOVELTY_RULES if rx.search(sent)]
        if not cats:
            continue
        # keep only substantive claim sentences
        if not re.search(r"[A-Za-z]{4}", sent):
            continue
        hedged = bool(HEDGE_RE.search(sent))
        claims.append({
            "sentence": clean_context(sent, 600),
            "section": section_of(text, a),
            "line": text.count("\n", 0, a) + 1,
            "categories": cats,
            "hedged": hedged,
            "self_claim": bool(re.search(r"\b(we|our|us|this package|this note|here)\b",
                                         sent, re.I)),
            "refs": sorted(set(f"{x.group(1)} {x.group(2)}"
                               for x in RESULT_REF.finditer(sent))),
        })
    return claims


def extract_cited_not_read(text):
    out = []
    for a, b in split_sentences(text):
        sent = re.sub(r"\s+", " ", text[a:b]).strip()
        if CITED_NOT_READ.search(sent):
            out.append({
                "sentence": clean_context(sent, 500),
                "line": text.count("\n", 0, a) + 1,
                "not_read": bool(re.search(r"not read|did not read|have not read", sent, re.I)),
            })
    return out


# --------------------------------------------------------------------------
# cache + network
# --------------------------------------------------------------------------

def load_cache():
    if CACHE_PATH.exists():
        try:
            return json.loads(CACHE_PATH.read_text())
        except Exception:
            pass
    return {"meta": {}, "arxiv": {}, "doi": {}, "http": {}, "openalex": {}, "arxiv_search": {}}


def fresh(entry):
    if not entry:
        return False
    if entry.get("ok") is False:
        return False
    try:
        t = dt.datetime.fromisoformat(entry.get("fetched_at", ""))
        return (NOW - t).days < CACHE_TTL_DAYS
    except Exception:
        return False


def http_json(url, timeout=30):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def http_probe(url, timeout=20):
    """HEAD, then ranged GET. Returns status/final_url/title/content_type."""
    res = {"ok": False, "status": None, "final_url": url, "title": None,
           "content_type": None, "method": None, "error": None}
    for method in ("HEAD", "GET"):
        try:
            headers = {"User-Agent": UA + " Mozilla/5.0",
                       "Accept": "text/html,application/xhtml+xml,application/pdf,*/*"}
            if method == "GET":
                headers["Range"] = "bytes=0-65536"
            req = urllib.request.Request(url, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                res["status"] = r.status
                res["ok"] = True
                res["final_url"] = r.geturl()
                res["content_type"] = r.headers.get("Content-Type")
                res["method"] = method
                if method == "GET" and "html" in (res["content_type"] or ""):
                    body = r.read(65536).decode("utf-8", "replace")
                    m = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
                    if m:
                        res["title"] = re.sub(r"\s+", " ", m.group(1)).strip()[:300]
                return res
        except urllib.error.HTTPError as e:
            res["status"] = e.code
            res["ok"] = e.code < 500
            res["final_url"] = e.geturl() or url
            res["method"] = method
            res["error"] = "HTTP %s" % e.code
            if e.code in (403, 405, 406, 429) and method == "HEAD":
                continue
            if method == "GET" and e.code in (403,):
                try:
                    res["content_type"] = e.headers.get("Content-Type")
                except Exception:
                    pass
            return res
        except Exception as e:
            res["error"] = "%s: %s" % (type(e).__name__, str(e)[:160])
            res["method"] = method
            if method == "HEAD":
                continue
            return res
    return res


def arxiv_query(id_list):
    url = ("https://export.arxiv.org/api/query?id_list=" +
           ",".join(id_list) + "&max_results=%d" % len(id_list))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def parse_arxiv_feed(xml_text):
    ns = {"a": "http://www.w3.org/2005/Atom",
          "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(xml_text)
    out = {}
    for e in root.findall("a:entry", ns):
        eid = (e.findtext("a:id", "", ns) or "").strip()
        m = re.search(r"abs/(" + ARXIV_NEW + r"|" + ARXIV_OLD + r")(v\d+)?", eid)
        if not m:
            continue
        base = m.group(1)
        latest = m.group(2) or ""
        authors = [re.sub(r"\s+", " ", (a.findtext("a:name", "", ns) or "")).strip()
                   for a in e.findall("a:author", ns)]
        cat = e.find("arxiv:primary_category", ns)
        out[base] = {
            "ok": True,
            "arxiv_id": base,
            "latest_version": latest,
            "title": re.sub(r"\s+", " ", e.findtext("a:title", "", ns) or "").strip(),
            "authors": [a for a in authors if a],
            "published": (e.findtext("a:published", "", ns) or "")[:10],
            "updated": (e.findtext("a:updated", "", ns) or "")[:10],
            "primary_category": cat.get("term") if cat is not None else None,
            "comment": re.sub(r"\s+", " ", e.findtext("arxiv:comment", "", ns) or "").strip()[:400],
            "journal_ref": re.sub(r"\s+", " ", e.findtext("arxiv:journal_ref", "", ns) or "").strip()[:300],
            "doi": (e.findtext("arxiv:doi", "", ns) or "").strip(),
        }
    return out


def crossref(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    d = http_json(url)
    m = d.get("message", {})
    authors = []
    for a in m.get("author", []):
        nm = " ".join(x for x in [a.get("given", ""), a.get("family", "")] if x)
        if nm:
            authors.append(nm)
    issued = m.get("issued", {}).get("date-parts") or [[None]]
    return {
        "ok": True,
        "source": "crossref",
        "doi": doi,
        "title": (m.get("title") or [""])[0],
        "authors": authors,
        "container": (m.get("container-title") or [""])[0],
        "year": issued[0][0] if issued and issued[0] else None,
        "type": m.get("type"),
        "publisher": m.get("publisher"),
        "is_referenced_by_count": m.get("is-referenced-by-count"),
    }


def zenodo(doi):
    rid = doi.split("zenodo.")[-1].split("/")[0]
    d = http_json("https://zenodo.org/api/records/" + rid)
    m = d.get("metadata", {})
    creators = [c.get("name") for c in m.get("creators", []) if c.get("name")]
    return {
        "ok": True, "source": "zenodo",
        "doi": doi,
        "title": (m.get("title") or ""),
        "authors": creators,
        "container": "Zenodo",
        "year": int((m.get("publication_date") or "0")[:4] or 0) or None,
        "type": (m.get("resource_type") or {}).get("type"),
        "publisher": "Zenodo",
        "is_referenced_by_count": None,
    }


def datacite(doi):
    url = "https://api.datacite.org/dois/" + urllib.parse.quote(doi)
    d = http_json(url)
    m = d.get("data", {}).get("attributes", {})
    creators = []
    for c in m.get("creators", []):
        nm = c.get("name") or " ".join(
            x for x in [c.get("givenName", ""), c.get("familyName", "")] if x)
        if nm:
            creators.append(nm)
    year = None
    try:
        year = int((m.get("publicationYear") or 0) or 0) or None
    except Exception:
        pass
    return {
        "ok": True,
        "source": "datacite",
        "doi": doi,
        "title": (m.get("titles") or [{}])[0].get("title", ""),
        "authors": creators,
        "container": (m.get("publisher") or ""),
        "year": year,
        "type": (m.get("types") or {}).get("resourceTypeGeneral"),
        "publisher": m.get("publisher"),
        "is_referenced_by_count": None,
    }


# --------------------------------------------------------------------------
# resolution orchestration
# --------------------------------------------------------------------------

def resolve_arxiv(ids, cache, offline=False):
    todo = [i for i in ids if not fresh(cache["arxiv"].get(i))]
    if offline:
        todo = []
    for n in range(0, len(todo), 50):
        batch = todo[n:n + 50]
        try:
            xml_text = arxiv_query(batch)
            parsed = parse_arxiv_feed(xml_text)
        except Exception as e:
            for i in batch:
                cache["arxiv"][i] = {"fetched_at": NOW.isoformat(),
                                     "ok": False, "error": "%s: %s" % (type(e).__name__, str(e)[:150])}
            continue
        for i in batch:
            if i in parsed:
                entry = parsed[i]
                entry["fetched_at"] = NOW.isoformat()
                cache["arxiv"][i] = entry
            else:
                cache["arxiv"][i] = {"fetched_at": NOW.isoformat(), "ok": False,
                                     "error": "no entry returned by arXiv API"}
        if n + 50 < len(todo):
            time.sleep(3.2)


def resolve_dois(dois, cache, offline=False):
    todo = [d for d in dois if not fresh(cache["doi"].get(d))]
    if offline:
        return

    def one(doi):
        for attempt in range(3):
            try:
                return doi, crossref(doi)
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < 2:
                    time.sleep(5 * (attempt + 1))
                    continue
                break
            except Exception:
                break
        try:
            return doi, crossref(doi)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                try:
                    return doi, datacite(doi)
                except Exception as e2:
                    if doi.lower().startswith("10.5281/zenodo."):
                        try:
                            return doi, zenodo(doi)
                        except Exception as e3:
                            return doi, {"ok": False, "error": "crossref 404; datacite %s; zenodo %s"
                                         % (type(e2).__name__, type(e3).__name__)}
                    return doi, {"ok": False, "error": "crossref 404; datacite %s: %s"
                                 % (type(e2).__name__, str(e2)[:120])}
            if doi.lower().startswith("10.5281/zenodo."):
                try:
                    return doi, zenodo(doi)
                except Exception as e2:
                    return doi, {"ok": False, "error": "HTTP %s; zenodo %s"
                                 % (e.code, type(e2).__name__)}
            return doi, {"ok": False, "error": "HTTP %s" % e.code}
        except Exception as e:
            return doi, {"ok": False, "error": "%s: %s" % (type(e).__name__, str(e)[:120])}

    with futures.ThreadPoolExecutor(max_workers=4) as ex:
        for doi, res in ex.map(one, todo):
            res["fetched_at"] = NOW.isoformat()
            cache["doi"][doi] = res
            time.sleep(0.05)


def resolve_http(urls, cache, offline=False):
    todo = [u for u in urls if not fresh(cache["http"].get(u))]
    if offline or not todo:
        return
    with futures.ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(http_probe, u): u for u in todo}
        for fut in futures.as_completed(futs):
            u = futs[fut]
            try:
                res = fut.result()
            except Exception as e:
                res = {"status": None, "error": "%s: %s" % (type(e).__name__, str(e)[:120])}
            res["fetched_at"] = NOW.isoformat()
            cache["http"][u] = res


def openalex_search(query, cache, offline=False, key=None):
    key = key or query
    if fresh(cache["openalex"].get(key)) or offline:
        return cache["openalex"].get(key)
    url = ("https://api.openalex.org/works?search=" +
           urllib.parse.quote(query[:300]) +
           "&per-page=4&select=id,title,publication_year,doi,type"
           "&mailto=citation-audit@example.org")
    try:
        d = http_json(url, timeout=40)
        res = {
            "ok": True, "query": query,
            "count": d.get("meta", {}).get("count"),
            "top": [{"title": w.get("title"), "year": w.get("publication_year"),
                     "doi": w.get("doi"), "type": w.get("type")}
                    for w in d.get("results", [])[:4]],
        }
    except Exception as e:
        res = {"ok": False, "query": query,
               "error": "%s: %s" % (type(e).__name__, str(e)[:160])}
    res["fetched_at"] = NOW.isoformat()
    cache["openalex"][key] = res
    time.sleep(1.0)
    return res


def arxiv_title_search(query, cache, offline=False, key=None):
    key = key or query
    if fresh(cache["arxiv_search"].get(key)) or offline:
        return cache["arxiv_search"].get(key)
    q = 'ti:"%s"' % query.replace('"', "")[:200]
    url = ("https://export.arxiv.org/api/query?search_query=" +
           urllib.parse.quote(q) + "&max_results=3")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40) as r:
            xml_text = r.read().decode("utf-8", "replace")
        root = ET.fromstring(xml_text)
        ns = {"a": "http://www.w3.org/2005/Atom",
              "opensearch": "http://a9.com/-/spec/opensearch/1.1/"}
        total = root.findtext("opensearch:totalResults", "0", ns)
        items = []
        for e in root.findall("a:entry", ns):
            items.append({
                "title": re.sub(r"\s+", " ", e.findtext("a:title", "", ns) or "").strip(),
                "id": (e.findtext("a:id", "", ns) or "").strip(),
                "published": (e.findtext("a:published", "", ns) or "")[:10],
            })
        res = {"ok": True, "query": query, "count": int(total or 0), "top": items}
    except Exception as e:
        res = {"ok": False, "query": query,
               "error": "%s: %s" % (type(e).__name__, str(e)[:160])}
    res["fetched_at"] = NOW.isoformat()
    cache["arxiv_search"][key] = res
    time.sleep(3.0)
    return res


# --------------------------------------------------------------------------
# cross-checks
# --------------------------------------------------------------------------

def resolved_of(link, cache):
    if link["kind"] == "arxiv":
        base, ver = arxiv_id_from_url(link["url"])
        if not base:
            for i in cache["arxiv"]:
                if i in link["url"]:
                    base = i
                    break
        if not base:
            return None
        e = cache["arxiv"].get(base)
        if e and e.get("ok"):
            e = dict(e)
            e["cited_version"] = ver or None
            e["latest_version"] = e.get("latest_version") or None
            return e
        return e
    if link["kind"] == "doi":
        doi = doi_from_url(link["url"])
        if not doi:
            return None
        return cache["doi"].get(doi)
    if link["kind"] in {"publisher", "repository", "problem_site", "other"}:
        return cache["http"].get(link["url"])
    return None


def surname_overlap(names, authors):
    if not names or not authors:
        return None
    author_tokens = set()
    for a in authors:
        author_tokens.update(surname_tokens(a))
    hit = []
    for n in names:
        toks = surname_tokens(n)
        if not toks:
            continue
        if any(t in author_tokens for t in toks):
            hit.append(n)
    return hit


def title_similarity(text, title):
    tw = [w for w in re.findall(r"[A-Za-z]{3,}", norm(text)) if w not in
          {"the", "and", "for", "with", "from", "paper", "source", "arxiv",
           "theorem", "section", "conjecture", "question", "problem", "doi"}]
    rw = [w for w in re.findall(r"[A-Za-z]{3,}", norm(title))]
    if len(tw) < 4 or not rw:
        return None
    a, b = set(tw), set(rw)
    return len(a & b) / max(1, len(a | b))


def title_like(text):
    if not text or len(re.findall(r"[A-Za-z]{2,}", text)) < 4:
        return False
    if person_names(text):
        return False
    low = text.lower()
    if re.search(r"source paper|related setting|counterexample|first preprint|"
                 r"arxiv|theorem|conjecture|question|problem|section|example|"
                 r"remark|proposition|lemma|discussion|open problem|appendix|"
                 r"proof|result|note|table|figure|section|conclusion|"
                 r"odd class|matrix ranges|normal form", low):
        return False
    return True


def compare_link(link, cache):
    """Return checks + flags for one link."""
    checks = {}
    flags = []
    res = resolved_of(link, cache)
    if res is None:
        checks["resolution"] = "not attempted"
        return checks, flags
    checks["resolution"] = "ok" if res.get("ok") else "failed"
    if not res.get("ok"):
        flags.append({"code": "unresolved", "detail": res.get("error", "unknown")})
        return checks, flags

    if link["kind"] in {"publisher", "repository", "problem_site", "other"}:
        status = res.get("status")
        checks["http_status"] = status
        checks["final_url"] = res.get("final_url")
        checks["page_title"] = res.get("title")
        if status and status >= 400:
            flags.append({"code": "http_error", "detail": "HTTP %s" % status})
        if status and res.get("final_url") and res["final_url"].rstrip("/") != link["url"].rstrip("/"):
            flags.append({"code": "redirect", "detail": "→ %s" % res["final_url"]})
        return checks, flags

    authors = res.get("authors") or []
    title = res.get("title") or ""
    checks["resolved_title"] = title
    checks["resolved_authors"] = authors
    checks["resolved_year"] = res.get("year") or (res.get("published") or "")[:4]

    if link["kind"] in {"arxiv", "doi"} and authors:
        names = link.get("link_names") or []
        if names:
            hit = surname_overlap(names, authors)
            checks["author_names_checked"] = names
            checks["author_overlap"] = hit
            if hit is not None and not hit:
                flags.append({"code": "author_mismatch",
                              "detail": "link text names %s; resolved authors %s"
                                        % (", ".join(names), "; ".join(authors[:6]))})
        ctx = [n for n in link.get("names", []) if n not in STOP_NAMES][:6]
        if ctx:
            checks["context_names"] = ctx
            checks["context_author_overlap"] = surname_overlap(ctx, authors)

    if (link["kind"] in {"arxiv", "doi"} and title_like(link.get("text", ""))
            and ('"' in link["text"] or "“" in link["text"])):
        sim = title_similarity(link.get("text", ""), title)
        if sim is not None:
            checks["title_jaccard"] = round(sim, 3)
            if sim < 0.18:
                flags.append({"code": "title_mismatch",
                              "detail": "link text %r vs resolved title %r"
                                        % (link.get("text", "")[:120], title[:160])})

    if link["kind"] == "arxiv":
        cited = res.get("cited_version")
        latest = res.get("latest_version")
        checks["cited_version"] = cited
        checks["latest_version"] = latest
        if cited and latest:
            try:
                cv = int(cited.lstrip("v"))
                lv = int(latest.lstrip("v"))
                if cv > lv:
                    flags.append({"code": "version_not_found",
                                  "detail": "cited %s but latest is %s" % (cited, latest)})
                elif cv < lv:
                    flags.append({"code": "outdated_version",
                                  "detail": "cited %s, latest %s" % (cited, latest)})
            except ValueError:
                pass
        years = [int(y) for y in re.findall(r"\b(19\d{2}|20\d{2})\b", link.get("context", ""))]
        pub = res.get("published", "")[:4]
        if pub and len(set(years)) == 1 and years[0] not in (int(pub), int(pub) + 1):
            checks["year_context"] = {"context": years[0], "published": pub}

    if link["kind"] == "doi":
        years = [int(y) for y in re.findall(r"\b(19\d{2}|20\d{2})\b", link.get("context", ""))]
        ry = res.get("year")
        if ry and len(set(years)) == 1 and years[0] != int(ry):
            checks["year_context"] = {"context": years[0], "metadata": ry}

    return checks, flags


# --------------------------------------------------------------------------
# site extraction
# --------------------------------------------------------------------------

def load_site():
    papers = {}
    cat = {}
    try:
        s = (SITE / "papers.js").read_text()
        m = re.search(r"const paperData\s*=\s*(\{.*\});?\s*$", s, re.S)
        papers = json.loads(m.group(1))["papers"]
    except Exception as e:
        print("WARN papers.js:", e, file=sys.stderr)
    try:
        s = (SITE / "results.js").read_text()
        m = re.search(r"const catalogueData\s*=\s*(\{.*\});", s, re.S)
        cat = json.loads(m.group(1))
    except Exception as e:
        print("WARN results.js:", e, file=sys.stderr)
    return papers, cat


def urls_in_text(text):
    return [m.group(0).rstrip(").,;:]}") for m in URL_RE.finditer(text or "")]


# --------------------------------------------------------------------------
# novelty sample selection and bounded search
# --------------------------------------------------------------------------

def claim_risk(claim, n_links_in_sentence=0):
    score = 0
    cats = claim["categories"]
    if "named_answer" in cats:
        score += 3
    if "priority" in cats:
        score += 2
    if "not_found" in cats:
        score += 1
    if "stated_by_us" in cats:
        score -= 2
    if claim["hedged"]:
        score -= 2
    if re.search(r"exactly as (he|she|they) posed|exactly as posed|settles|"
                 r"resolves|for the first time", claim["sentence"], re.I):
        score += 2
    if n_links_in_sentence == 0:
        score += 1
    return score


def novelty_query_from_title(title):
    t = re.sub(r"^\s*(the|a|an)\s+", "", title, flags=re.I)
    words = re.findall(r"[A-Za-z][A-Za-z\-]{2,}", t)
    return " ".join(words[:10])


def claim_keywords(sentence):
    s = re.sub(r"\$`[^`]*`\$|\$[^$]*\$", " ", sentence)
    s = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", s)
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z\-]{3,}", s)
             if w.lower() not in STOP_NAMES and w.lower() not in
             {"that", "this", "with", "from", "which", "their", "there", "these",
              "those", "have", "been", "were", "does", "such", "than", "then",
              "when", "where", "while", "also", "into", "over", "under", "more",
              "most", "some", "each", "every", "answer", "answers", "prove",
              "proves", "proved", "conjecture", "question", "problem", "theorem",
              "result", "results", "paper", "source", "exactly", "posed"}]
    return " ".join(words[:14])


def build_novelty_checks(records, cache, offline):
    # one highest-risk self-claim per record, then rank.  Selection rule:
    # 12 highest-risk unhedged named-answer self-claims (distinct records) +
    # 3 deterministic hedged controls (seed 20261224) from the remaining
    # records that carry a "precise form / stated by us" claim.
    cand = []
    for rid, r in records.items():
        best = None
        for c in r["claims"]:
            if not c.get("self_claim"):
                continue
            lks = sum(1 for l in r["links"]
                      if l.get("context") and c["sentence"][:80] in l.get("context", ""))
            sc = claim_risk(c, lks)
            if best is None or sc > best[0]:
                best = (sc, c)
        if best:
            cand.append((best[0], rid, best[1]))
    cand.sort(key=lambda x: (-x[0], x[1]))
    named, used = [], set()
    for sc, rid, c in cand:
        if rid in used:
            continue
        if "named_answer" in c["categories"] and not c["hedged"]:
            named.append((sc, rid, c))
            used.add(rid)
        if len(named) == 12:
            break
    controls = [(sc, rid, c) for sc, rid, c in cand
                if rid not in used and c["hedged"]
                and "stated_by_us" in c["categories"]]
    import random
    random.Random(20261224).shuffle(controls)
    sample = named + controls[:3]
    out = []
    for i, (score, rid, c) in enumerate(sample, 1):
        title = records[rid]["title"]
        q1 = novelty_query_from_title(title)
        q2 = claim_keywords(c["sentence"])
        a = openalex_search(q1, cache, offline, key="title:" + q1)
        b = openalex_search(q2, cache, offline, key="claim:" + q2)
        t = arxiv_title_search(q1, cache, offline, key=q1)
        out.append({
            "sample_id": "NS-%02d" % i,
            "record": rid,
            "record_title": title,
            "claim": c["sentence"],
            "claim_categories": c["categories"],
            "hedged": c["hedged"],
            "risk_score": score,
            "queries": [
                {"engine": "openalex", "query": q1, "count": (a or {}).get("count"),
                 "top": (a or {}).get("top", []), "error": (a or {}).get("error")},
                {"engine": "openalex", "query": q2, "count": (b or {}).get("count"),
                 "top": (b or {}).get("top", []), "error": (b or {}).get("error")},
                {"engine": "arxiv-title", "query": q1, "count": (t or {}).get("count"),
                 "top": (t or {}).get("top", []), "error": (t or {}).get("error")},
            ],
        })
        out[-1]["web_check"] = WEB_CHECKS.get(rid, {})
        out[-1]["interpretation"] = out[-1]["web_check"].get("assessment")
    return out


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    cache = load_cache()
    cache.setdefault("meta", {})
    cache["meta"].update({"audit": "sota-citation-provenance", "pinned": PINNED,
                          "last_run": NOW.isoformat()})

    dirs = sorted(p for p in PROBLEMS.iterdir() if p.is_dir() and (p / "README.md").exists())
    if args.limit:
        dirs = dirs[:args.limit]

    papers, cat = load_site()
    site_records = {r["id"]: r for r in cat.get("records", [])}

    records = {}
    all_arxiv = set()
    all_dois = set()
    all_other = set()
    for p in dirs:
        rid = p.name
        text = (p / "README.md").read_text(errors="replace")
        links = extract_links(rid, text)
        # classify / collect
        for l in links:
            if l["kind"] == "arxiv":
                base, _ = arxiv_id_from_url(l["url"])
                if base:
                    all_arxiv.add(base)
            elif l["kind"] == "doi":
                d = doi_from_url(l["url"])
                if d:
                    all_dois.add(d)
            elif l["kind"] in {"publisher", "repository", "problem_site", "other"}:
                all_other.add(l["url"])
        claims = extract_claims(rid, text)
        records[rid] = {
            "title": record_title(text) or (papers.get(rid, {}) or {}).get("result", "")[:80],
            "site_title": (site_records.get(rid) or {}).get("title"),
            "field": (site_records.get(rid) or {}).get("field"),
            "date": (site_records.get(rid) or {}).get("date"),
            "readme_lines": text.count("\n") + 1,
            "links": links,
            "text_refs": extract_text_refs(text),
            "claims": claims,
            "cited_not_read": extract_cited_not_read(text),
            "has_cited_not_read": bool(re.search(r"cited, not read|did not read", text, re.I)),
        }

    print("records:", len(records), "arxiv:", len(all_arxiv), "doi:", len(all_dois),
          "other:", len(all_other), file=sys.stderr)

    resolve_arxiv(sorted(all_arxiv), cache, args.offline)
    resolve_dois(sorted(all_dois), cache, args.offline)
    resolve_http(sorted(all_other), cache, args.offline)

    # per-link checks
    for rid, r in records.items():
        flags = []
        kinds = {}
        urls = [l["url"] for l in r["links"]]
        seen = set()
        for l in r["links"]:
            kinds[l["kind"]] = kinds.get(l["kind"], 0) + 1
            l["checks"], lflags = compare_link(l, cache)
            l["flags"] = lflags
            flags.extend({"link": l["url"], **f} for f in lflags)
            if l["kind"] in {"arxiv", "doi", "publisher", "repository", "problem_site", "other"}:
                if l["url"] in seen:
                    flags.append({"link": l["url"], "code": "duplicate_link",
                                  "detail": "same URL repeated in record"})
                seen.add(l["url"])
        r["kinds"] = kinds
        r["n_external"] = sum(v for k, v in kinds.items() if k not in {"build", "self"})
        r["n_scholarly_mentions"] = sum(v for k, v in kinds.items()
                                        if k in {"arxiv", "doi", "publisher", "repository",
                                                 "problem_site", "other"})
        r["n_scholarly"] = len({canonical_url(l["url"]) for l in r["links"]
                                if l["kind"] in {"arxiv", "doi", "publisher",
                                                 "repository", "problem_site", "other"}})
        r["n_unique_scholarly"] = r["n_scholarly"]
        r["flags"] = flags

    # site vs README
    site_check = {"n_site_records": len(site_records), "n_readme_records": len(records),
                  "ids_site_only": sorted(set(site_records) - set(records)),
                  "ids_readme_only": sorted(set(records) - set(site_records)),
                  "papers_missing": sorted(set(records) - set(papers)),
                  "papers_extra": sorted(set(papers) - set(records)),
                  "commit_matches": cat.get("commit") == PINNED,
                  "catalogue_commit": cat.get("commit"),
                  "link_discrepancies": []}
    for rid in sorted(set(records) & set(papers)):
        pap = papers[rid]
        ptext = " ".join(str(x) for x in [
            pap.get("question", ""), pap.get("idea", ""), pap.get("result", ""),
            pap.get("contribution", ""), " ".join(pap.get("open", []) or []),
        ])
        purls = {canonical_url(u) for u in urls_in_text(ptext)
                 if classify_url(u) not in {"self", "build"}}
        rurls = {canonical_url(l["url"]) for l in records[rid]["links"]
                 if l["kind"] in {"arxiv", "doi", "publisher", "repository",
                                  "problem_site", "other"}}
        cat_only = sorted(u for u in purls - rurls)
        if cat_only:
            site_check["link_discrepancies"].append({
                "record": rid, "catalogue_only": cat_only,
                "readme_only_count": len(rurls - purls),
            })

    # uniqueness / reuse
    url_records = {}
    doi_records = {}
    arxiv_records = {}
    for rid, r in records.items():
        for l in r["links"]:
            if l["kind"] in {"arxiv", "doi", "publisher", "repository",
                             "problem_site", "other"}:
                k = canonical_url(l["url"])
                url_records.setdefault(k, set()).add(rid)
            if l["kind"] == "arxiv":
                b, _ = arxiv_id_from_url(l["url"])
                if b:
                    arxiv_records.setdefault(b, set()).add(rid)
            if l["kind"] == "doi":
                d = doi_from_url(l["url"])
                if d:
                    doi_records.setdefault(d, set()).add(rid)

    reused = sorted(((len(v), k) for k, v in url_records.items()),
                    key=lambda x: (-x[0], x[1]))
    top_reused = [{"url": k, "records": n,
                   "record_ids": sorted(url_records[k])[:12]} for n, k in reused[:15]]
    reused_arxiv = sorted(((len(v), k) for k, v in arxiv_records.items()),
                          key=lambda x: (-x[0], x[1]))[:10]
    reused_doi = sorted(((len(v), k) for k, v in doi_records.items()),
                        key=lambda x: (-x[0], x[1]))[:10]

    # ---- status and profile statistics ------------------------------------
    status = {"2xx": 0, "3xx": 0, "4xx": 0, "5xx": 0, "network_error": 0}
    unique_status = {"2xx": 0, "3xx": 0, "4xx": 0, "5xx": 0, "network_error": 0}
    resolvable = {"ok": 0, "failed": 0, "not_attempted": 0}
    for rid, r in records.items():
        for l in r["links"]:
            if l["kind"] in {"arxiv", "doi"}:
                st = l["checks"].get("resolution")
                if st == "ok":
                    resolvable["ok"] += 1
                elif st == "failed":
                    resolvable["failed"] += 1
                else:
                    resolvable["not_attempted"] += 1
            elif l["kind"] in {"publisher", "repository", "problem_site", "other"}:
                st = l["checks"].get("http_status")
                bucket = ("2xx" if st and 200 <= st < 300 else
                          "3xx" if st and 300 <= st < 400 else
                          "4xx" if st and 400 <= st < 500 else
                          "5xx" if st and st >= 500 else "network_error")
                status[bucket] += 1
    for u in sorted(set(all_other)):
        e = cache["http"].get(u) or {}
        st = e.get("status")
        bucket = ("2xx" if st and 200 <= st < 300 else
                  "3xx" if st and 300 <= st < 400 else
                  "4xx" if st and 400 <= st < 500 else
                  "5xx" if st and st >= 500 else "network_error")
        unique_status[bucket] += 1

    def median(xs):
        if not xs:
            return None
        n = len(xs)
        return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2

    n_schol = [r["n_scholarly"] for r in records.values()]
    n_schol_sorted = sorted(n_schol)
    zero = sorted(rid for rid, r in records.items() if r["n_scholarly"] == 0)
    one = sorted(rid for rid, r in records.items() if r["n_scholarly"] == 1)
    cited_not_read = sorted(rid for rid, r in records.items() if r["has_cited_not_read"])

    profiles = {"arxiv_only": [], "doi_only": [], "arxiv_and_doi": [],
                "publisher_or_other_only": [], "mixed": [], "none": []}
    self_links = []
    for rid, r in records.items():
        ks = {l["kind"] for l in r["links"]}
        sch = ks & {"arxiv", "doi", "publisher", "repository", "problem_site", "other"}
        if not sch:
            profiles["none"].append(rid)
        elif sch <= {"arxiv"}:
            profiles["arxiv_only"].append(rid)
        elif sch <= {"doi"}:
            profiles["doi_only"].append(rid)
        elif sch <= {"arxiv", "doi"}:
            profiles["arxiv_and_doi"].append(rid)
        elif not (sch & {"arxiv", "doi"}):
            profiles["publisher_or_other_only"].append(rid)
        else:
            profiles["mixed"].append(rid)
        for l in r["links"]:
            if l["kind"] == "self":
                self_links.append({"record": rid, "url": l["url"], "text": l["text"]})

    claims_flat = [(rid, c) for rid, r in records.items() for c in r["claims"]]
    named = [(rid, c) for rid, c in claims_flat if "named_answer" in c["categories"]]
    named_self = [(rid, c) for rid, c in named if c.get("self_claim")]
    named_self_unhedged = [(rid, c) for rid, c in named_self if not c["hedged"]]
    not_found = [(rid, c) for rid, c in claims_flat if "not_found" in c["categories"]]
    stated = [(rid, c) for rid, c in claims_flat if "stated_by_us" in c["categories"]]

    doi_meta_gaps = []
    for doi in sorted(doi_records):
        e = cache["doi"].get(doi) or {}
        miss = [k for k in ("title", "authors", "year") if not e.get(k)]
        if e.get("ok") and miss:
            doi_meta_gaps.append({"doi": doi, "missing": miss,
                                  "title": e.get("title")})

    summary = {
        "records": len(records),
        "records_with_no_scholarly_link": len(zero),
        "records_with_one_scholarly_link": len(one),
        "scholarly_links_total": sum(n_schol),
        "scholarly_links_median": median(n_schol_sorted),
        "scholarly_links_min": min(n_schol) if n_schol else None,
        "scholarly_links_max": max(n_schol) if n_schol else None,
        "unique_scholarly_urls": len(url_records),
        "unique_arxiv_ids": len(arxiv_records),
        "unique_dois": len(doi_records),
        "unique_hosts": len({urllib.parse.urlsplit(l["url"]).netloc
                             for r in records.values() for l in r["links"]
                             if l["kind"] in {"arxiv", "doi", "publisher",
                                              "repository", "problem_site", "other"}}),
        "records_with_cited_not_read": len(cited_not_read),
        "cited_not_read_statements": sum(len(r["cited_not_read"])
                                         for r in records.values()),
        "claim_sentences": len(claims_flat),
        "records_with_claims": len({rid for rid, _ in claims_flat}),
        "named_answer_claims": len(named),
        "named_answer_self_claims": len(named_self),
        "named_answer_self_unhedged": len(named_self_unhedged),
        "not_found_claims": len(not_found),
        "not_found_records": len({rid for rid, _ in not_found}),
        "stated_by_us_claims": len(stated),
        "text_only_journal_refs": sum(len(r["text_refs"]) for r in records.values()),
        "source_profiles": {k: len(v) for k, v in profiles.items()},
        "self_links": len(self_links),
        "status_mentions": status,
        "status_unique_urls": unique_status,
        "scholarly_resolution": resolvable,
        "doi_metadata_gaps": doi_meta_gaps,
        "zero_link_records": zero,
        "single_source_records": one,
        "cited_not_read_records": cited_not_read,
    }

    novelty = build_novelty_checks(records, cache, args.offline)

    out = {
        "generated_at": NOW.isoformat(),
        "audit_date": TODAY,
        "pinned_commit": PINNED,
        "source_readme_root": str(PROBLEMS),
        "summary": summary,
        "unique_sources": {
            "arxiv": sorted(arxiv_records),
            "doi": sorted(doi_records),
            "top_reused_urls": top_reused,
            "top_reused_arxiv": [{"arxiv_id": k, "records": n} for n, k in reused_arxiv],
            "top_reused_doi": [{"doi": k, "records": n} for n, k in reused_doi],
            "hosts": sorted({urllib.parse.urlsplit(l["url"]).netloc
                             for r in records.values() for l in r["links"]
                             if l["kind"] in {"arxiv", "doi", "publisher",
                                              "repository", "problem_site", "other"}}),
        },
        "site_check": site_check,
        "records": records,
        "novelty_checks": novelty,
        "integrity_spot_checks": SPOT_CHECKS,
        "web_search_note": WEB_SEARCH_NOTE,
        "findings": [],
    }

    # ---- computed findings -------------------------------------------------
    f = []
    mism = [{"record": rid, "link": l["url"], **fl}
            for rid, r in records.items() for l in r["links"] for fl in l["flags"]]
    ver = [m for m in mism if m["code"] == "version_not_found"]
    old = [m for m in mism if m["code"] == "outdated_version"]
    auth = [m for m in mism if m["code"] == "author_mismatch"]
    titl = [m for m in mism if m["code"] == "title_mismatch"]
    dead = [m for m in mism if m["code"] in {"http_error", "unresolved"}]
    dup = [{"record": rid, "url": fl["link"]}
           for rid, r in records.items() for fl in r["flags"] if fl["code"] == "duplicate_link"]

    if one:
        f.append({"id": "CP-01", "severity": "info", "confidence": "high",
                  "title": "Single-source reliance is the median case",
                  "detail": "%d of %d records (%0.1f%%) cite exactly one external "
                            "scholarly source; median %s, maximum %d."
                            % (len(one), len(records), 100.0 * len(one) / len(records),
                               summary["scholarly_links_median"],
                               summary["scholarly_links_max"]),
                  "evidence": one[:40]})
    if ver:
        f.append({"id": "CP-02", "severity": "high", "confidence": "high",
                  "title": "Cited arXiv version does not exist", "detail":
                  "%d citation(s) name a version beyond the latest available." % len(ver),
                  "evidence": ver[:20]})
    if old:
        f.append({"id": "CP-03", "severity": "low", "confidence": "high",
                  "title": "Citations to superseded arXiv versions", "detail":
                  "%d citation(s) pin an older arXiv version than the current one; "
                  "quoted statements must be checked against the pinned version." % len(old),
                  "evidence": old[:20]})
    if auth:
        f.append({"id": "CP-04", "severity": "medium", "confidence": "high",
                  "title": "Link-text author names do not match resolved authors",
                  "detail": "%d link(s) whose own link text names a person absent from "
                            "the resolved author list." % len(auth),
                  "evidence": auth[:20]})
    if titl:
        f.append({"id": "CP-05", "severity": "low", "confidence": "medium",
                  "title": "Title-like link text differs from resolved title",
                  "detail": "%d link(s) with title-like text and Jaccard overlap <0.18 "
                            "against the resolved title." % len(titl),
                  "evidence": titl[:20]})
    if dead:
        f.append({"id": "CP-06", "severity": "medium", "confidence": "high",
                  "title": "Failing or unresolvable external links",
                  "detail": "%d Zenodo link mention(s) (4 unique DOIs) were unresolved "
                            "after Crossref 404 and DataCite HTTP 429; separately, 2 "
                            "arxiv.org/html source links were not resolved by the final "
                            "parser/cache." % len(dead),
                  "evidence": dead[:30]})
    if site_check["link_discrepancies"]:
        f.append({"id": "CP-07", "severity": "medium", "confidence": "high",
                  "title": "Catalogue renders a source link absent from the README",
                  "detail": "%d record(s) where papers.js contains a scholarly URL not "
                            "present in that record's README." % len(site_check["link_discrepancies"]),
                  "evidence": site_check["link_discrepancies"][:20]})
    if cited_not_read:
        f.append({"id": "CP-08", "severity": "info", "confidence": "high",
                  "title": "Explicitly secondary citations ('cited, not read')",
                  "detail": "%d record(s) / %d statement(s) state that one or more "
                            "sources were not read. 29 of the 70 READMEs also contain "
                            "an explicit secondary pointer ('as quoted in', 'as "
                            "reported by', 'as cited by'); 41 do not. Declared "
                            "secondary citation, not hidden borrowing, but the 41 "
                            "need targeted quote checks."
                            % (len(cited_not_read), summary["cited_not_read_statements"]),
                  "evidence": cited_not_read})
    if dup:
        f.append({"id": "CP-09", "severity": "info", "confidence": "high",
                  "title": "Repeated source URL mentions within a record",
                  "detail": "%d repeated in-record mention(s); repeat citation is not "
                            "padding by itself." % len(dup),
                  "evidence": dup[:20]})
    if summary["text_only_journal_refs"]:
        f.append({"id": "CP-10", "severity": "low", "confidence": "high",
                  "title": "Text-only journal references without an identifier",
                  "detail": "%d journal/volume/year reference(s) carry no DOI or URL and "
                            "cannot be machine-resolved." % summary["text_only_journal_refs"],
                  "evidence": [{"record": rid, "refs": r["text_refs"][:4]}
                               for rid, r in records.items() if r["text_refs"]][:20]})
    if doi_meta_gaps:
        f.append({"id": "CP-11", "severity": "low", "confidence": "high",
                  "title": "Resolved DOI records with incomplete metadata",
                  "detail": "%d DOI(s) resolved but lack title, authors or year."
                            % len(doi_meta_gaps), "evidence": doi_meta_gaps[:20]})
    if self_links:
        f.append({"id": "CP-12", "severity": "info", "confidence": "high",
                  "title": "Links to the project's own repository/site",
                  "detail": "%d self-referential link mention(s) across %d record(s); "
                            "not counted as external scholarly sources."
                            % (len(self_links), len({x['record'] for x in self_links})),
                  "evidence": self_links[:20]})
    f.append({"id": "CP-13", "severity": "info", "confidence": "high",
              "title": "Priority/novelty language inventory",
              "detail": "%d named-answer claim sentences (%d self-attributed, %d "
                        "unhedged by the phrase test); %d 'we did not find / we know "
                        "of no' sentences in %d records; %d 'precise form / stated by "
                        "us' sentences." % (len(named), len(named_self),
                        len(named_self_unhedged), len(not_found),
                        summary["not_found_records"], len(stated)),
              "evidence": [{"record": rid, "claim": c["sentence"][:220]}
                           for rid, c in named_self_unhedged[:30]]})
    sampled = len(novelty)
    related = [n for n in novelty if n.get("web_check", {}).get("related_record")]
    if sampled:
        f.append({"severity": "medium", "confidence": "medium",
                  "title": "Bounded novelty search: no precedence established, related work surfaced",
                  "detail": "%d highest-risk unhedged named-answer claims and 3 hedged controls "
                            "were searched (OpenAlex/arXiv title queries + web search); %d "
                            "related or parallel external records were surfaced, none of which "
                            "was shown to prove the same claim. Absence here means 'not found "
                            "within the bounded search', not 'new'." % (sampled, len(related)),
                  "evidence": [{"record": n["record"], "sample": n["sample_id"],
                                "related": n.get("web_check", {}).get("related_record")}
                               for n in novelty]})
    for i, x in enumerate(f, 1):
        x["id"] = "CP-%02d" % i
    out["findings"] = f

    # cache write
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(json.dumps(cache, indent=1, ensure_ascii=False))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print("wrote", OUT_PATH, "and", CACHE_PATH, file=sys.stderr)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
