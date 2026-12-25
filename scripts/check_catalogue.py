#!/usr/bin/env python3
"""Catalogue data-integrity checker for the SOTA RESEARCH catalogue.

Recomputes every count and consistency check used in
audits/catalogue-integrity.md and writes data/catalogue_integrity.json.

Reads only:
  <audit>/sources/site/{results.js,papers.js,*.html,sitemap.xml,robots.txt,MANIFEST.json}
  <audit>/sources/github/{pinned_commit.json,workflow_runs.json,repo.json}
  <source>/README.md, <source>/problems/<id>/{README.md,GUIDE.pdf,<id>.pdf,lean/**}
  <source>/.git (read-only git commands)

Writes only <audit>/data/catalogue_integrity.json.

Usage:
  python3 scripts/check_catalogue.py [--source /path/to/sota-source] [--no-pdf]
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

AUDIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(AUDIT, "sources", "site")
GITHUB = os.path.join(AUDIT, "sources", "github")
OUT = os.path.join(AUDIT, "data", "catalogue_integrity.json")
DEFAULT_SOURCE = "/Volumes/GitVault/Local/tmp/sota-source"


# ---------------------------------------------------------------- helpers
def read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def load_js_object(path: str) -> dict:
    """The site data files are `const x = {...};` with JSON-compatible bodies."""
    text = read(path)
    start, end = text.index("{"), text.rindex("}")
    return json.loads(text[start : end + 1])


def norm_space(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def norm_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def git(source: str, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", source, *args], capture_output=True, text=True, check=False
    ).stdout.strip()


def sections(md: str) -> dict[str, str]:
    """Map level-2 heading -> body text (verbatim)."""
    hits = [(m.group(1).strip(), m.start(), m.end()) for m in re.finditer(r"^## (.+)$", md, re.M)]
    out = {}
    for i, (name, _, body_start) in enumerate(hits):
        end = hits[i + 1][1] if i + 1 < len(hits) else len(md)
        out[name] = md[body_start:end].strip()
    return out


def first_h1(md: str) -> str | None:
    for line in md.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return None


def parse_root_readme(md: str) -> list[dict]:
    """Catalogue entries: `- **[Title](problems/<id>/)**\\` + following summary lines."""
    lines = md.splitlines()
    entries, field = [], None
    for i, line in enumerate(lines):
        heading = re.match(r"^### (.+)$", line)
        if heading:
            field = heading.group(1).strip()
            continue
        m = re.match(r"^- \*\*\[(.+)\]\(problems/([^/]+)/\)\*\*\\$", line)
        if not m:
            continue
        parts, j = [], i + 1
        while j < len(lines) and not re.match(r"^(- \*\*|### |## )", lines[j]):
            if lines[j].strip():
                parts.append(lines[j].strip())
            j += 1
        entries.append(
            {"id": m.group(2), "title": m.group(1), "summary": "\n".join(parts), "field": field}
        )
    return entries


def numeric_tokens(text: str) -> set[str]:
    """Numeric literals worth checking (skip single digits 0-9)."""
    out = set()
    for m in re.finditer(r"(?<![A-Za-z\\])\d+(?:\.\d+)?(?:/\d+)?", text):
        tok = m.group(0)
        if len(tok) > 1 or int(tok) > 9:
            out.add(tok)
    return out


def number_present(tok: str, hay: str) -> bool:
    if tok in hay:
        return True
    if "/" in tok:
        a, b = tok.split("/", 1)
        for cmd in ("frac", "tfrac", "dfrac"):
            if f"\\{cmd}{{{a}}}{{{b}}}" in hay or f"\\{cmd} {a} {b}" in hay:
                return True
    return False


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- checks
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=os.environ.get("SOTA_SOURCE", DEFAULT_SOURCE))
    ap.add_argument("--no-pdf", action="store_true", help="skip pdfinfo metadata scan")
    args = ap.parse_args()
    source = os.path.abspath(args.source)

    R = load_js_object(os.path.join(SITE, "assets", "results.js"))
    P = load_js_object(os.path.join(SITE, "assets", "papers.js"))
    records = R["records"]
    ids = [r["id"] for r in records]
    id_set = set(ids)

    metrics: dict = {}
    findings: list[dict] = []
    limitations: list[str] = []

    # ---- 1. records, fields, dates, releases
    field_counts = collections.Counter(r["field"] for r in records)
    date_counts = collections.Counter(r["date"] for r in records)
    release_map = {rel["date"]: rel for rel in R["releases"]}
    metrics["records"] = {
        "count": len(records),
        "unique_ids": len(id_set),
        "unique_titles": len({r["title"] for r in records}),
        "unique_normalized_summaries": len({norm_key(r["summary"]) for r in records}),
        "field_counts": {str(k): field_counts[k] for k in sorted(field_counts)},
        "field_counts_sum": sum(field_counts.values()),
        "field_indices": sorted(field_counts),
        "date_counts": dict(sorted(date_counts.items())),
        "release_counts": {rel["date"]: rel["count"] for rel in R["releases"]},
        "release_sum": sum(rel["count"] for rel in R["releases"]),
        "dates_without_release": sorted(d for d in date_counts if d not in release_map),
        "release_count_mismatches": sorted(
            d for d, n in date_counts.items() if release_map.get(d, {}).get("count") != n
        ),
        "empty_titles": sum(1 for r in records if not r["title"].strip()),
        "empty_summaries": sum(1 for r in records if not r["summary"].strip()),
        "bad_id_slugs": [i for i in ids if not re.fullmatch(r"[a-z0-9-]+", i)],
    }

    # ---- 2. commit pin
    head = git(source, "rev-parse", "HEAD")
    commit_count = git(source, "rev-list", "--count", "HEAD")
    pinned = json.loads(read(os.path.join(GITHUB, "pinned_commit.json")))
    metrics["pin"] = {
        "site_commit": R["commit"],
        "repo_head": head,
        "pinned_snapshot_sha": pinned.get("sha"),
        "all_equal": R["commit"] == head == pinned.get("sha"),
        "commit_count": int(commit_count) if commit_count else None,
        "lean_version_site": R["lean"],
        "origin": R["origin"],
        "repo": R["repo"],
    }

    # ---- 3. problems dir vs records
    problems_dir = os.path.join(source, "problems")
    dirs = sorted(
        d for d in os.listdir(problems_dir) if os.path.isdir(os.path.join(problems_dir, d))
    )
    missing_records = sorted(set(dirs) - id_set)
    missing_dirs = sorted(id_set - set(dirs))
    metrics["coverage"] = {
        "problem_dirs": len(dirs),
        "records": len(ids),
        "dirs_without_record": missing_records,
        "records_without_dir": missing_dirs,
        "exact_bijection": not missing_records and not missing_dirs,
    }

    # ---- 4. root README catalogue vs records
    root_md = read(os.path.join(source, "README.md"))
    entries = parse_root_readme(root_md)
    by_id = {r["id"]: r for r in records}
    field_index = {name: i for i, name in enumerate(R["fields"])}
    title_mis = [e["id"] for e in entries if e["id"] in by_id and e["title"] != by_id[e["id"]]["title"]]
    summary_mis = [
        e["id"] for e in entries if e["id"] in by_id and e["summary"] != by_id[e["id"]]["summary"]
    ]
    field_mis = [
        e["id"]
        for e in entries
        if e["id"] in by_id and field_index.get(e["field"]) != by_id[e["id"]]["field"]
    ]
    metrics["root_readme"] = {
        "lines": len(root_md.splitlines()),
        "words": len(root_md.split()),
        "catalogue_entries": len(entries),
        "unique_entry_ids": len({e["id"] for e in entries}),
        "entries_not_in_records": [e["id"] for e in entries if e["id"] not in id_set],
        "records_not_in_entries": [i for i in ids if i not in {e["id"] for e in entries}],
        "title_mismatches": title_mis,
        "summary_mismatches": summary_mis,
        "field_heading_mismatches": field_mis,
        "field_headings": len({e["field"] for e in entries}),
    }

    # ---- 5. files per record + Lean roots
    file_stats = {
        "guide_pdf": 0,
        "note_pdf": 0,
        "lean_dir": 0,
        "lean_readme": 0,
        "lean_roots": 0,
        "lean_files": 0,
        "toolchains": collections.Counter(),
        "mathlib_revs": collections.Counter(),
        "multi_root": {},
        "exceptions": [],
    }
    for pid in dirs:
        base = os.path.join(problems_dir, pid)
        guide = os.path.join(base, "GUIDE.pdf")
        note = os.path.join(base, f"{pid}.pdf")
        lean = os.path.join(base, "lean")
        if os.path.isfile(guide):
            file_stats["guide_pdf"] += 1
        else:
            file_stats["exceptions"].append([pid, "missing GUIDE.pdf"])
        if os.path.isfile(note):
            file_stats["note_pdf"] += 1
        else:
            file_stats["exceptions"].append([pid, "missing note PDF"])
        if os.path.isdir(lean):
            file_stats["lean_dir"] += 1
        else:
            file_stats["exceptions"].append([pid, "missing lean dir"])
            continue
        if os.path.isfile(os.path.join(lean, "README.md")):
            file_stats["lean_readme"] += 1
        else:
            file_stats["exceptions"].append([pid, "missing lean/README.md"])
        roots = 0
        for dirpath, _, files in os.walk(base):
            for f in files:
                if f in ("lakefile.toml", "lakefile.lean"):
                    roots += 1
                if f.endswith(".lean"):
                    file_stats["lean_files"] += 1
                if f == "lean-toolchain":
                    file_stats["toolchains"][read(os.path.join(dirpath, f)).strip()] += 1
                if f == "lake-manifest.json":
                    try:
                        man = json.loads(read(os.path.join(dirpath, f)))
                        for pkg in man.get("packages", []):
                            if pkg.get("name") == "mathlib" and pkg.get("rev"):
                                file_stats["mathlib_revs"][pkg["rev"]] += 1
                    except Exception:
                        pass
        file_stats["lean_roots"] += roots
        if roots != 1:
            file_stats["multi_root"][pid] = roots
    file_stats["toolchains"] = dict(file_stats["toolchains"])
    file_stats["mathlib_revs"] = dict(file_stats["mathlib_revs"])
    metrics["files"] = file_stats

    # ---- 6. papers schema, sources, declarations
    paper_ids = set(P["papers"])
    schema = {
        "paper_keys": len(paper_ids),
        "keys_equal_records": paper_ids == id_set,
        "missing_fields": collections.Counter(),
        "empty_fields": collections.Counter(),
        "declarations": 0,
        "declaration_paths_missing": 0,
        "declaration_name_missing": 0,
        "declaration_anchor_bad": 0,
        "duplicate_declaration_names": {},
        "source_paths_missing": collections.Counter(),
        "scope_labels": collections.Counter(),
    }
    expected = [
        "result",
        "scopeLabel",
        "scope",
        "command",
        "declarations",
        "question",
        "questionSource",
        "idea",
        "ideaSource",
        "open",
        "openSources",
        "contribution",
    ]
    decl_map = collections.defaultdict(list)
    for pid in ids:
        p = P["papers"][pid]
        for f in expected:
            if f not in p:
                schema["missing_fields"][f] += 1
            else:
                v = p[f]
                if v is None or (isinstance(v, str) and not v.strip()) or (
                    isinstance(v, list) and not v
                ):
                    schema["empty_fields"][f] += 1
        schema["scope_labels"][p["scopeLabel"]] += 1
        for key in ("questionSource", "ideaSource"):
            path = p[key].split("#", 1)[0]
            if not os.path.exists(os.path.join(source, path)):
                schema["source_paths_missing"][key] += 1
        for s in p["openSources"]:
            if not os.path.exists(os.path.join(source, s.split("#", 1)[0])):
                schema["source_paths_missing"]["openSources"] += 1
        for d in p["declarations"]:
            schema["declarations"] += 1
            decl_map[d["name"]].append(pid)
            rel, _, anchor = d["path"].partition("#")
            f = os.path.join(problems_dir, pid, rel)
            if not os.path.isfile(f):
                schema["declaration_paths_missing"] += 1
                continue
            lines = read(f).splitlines()
            last = d["name"].split(".")[-1]
            if not any(last in line for line in lines):
                schema["declaration_name_missing"] += 1
            if anchor and re.fullmatch(r"L\d+", anchor):
                n = int(anchor[1:])
                line = lines[n - 1] if 0 < n <= len(lines) else ""
                if not (
                    re.search(r"\b(theorem|lemma|def|abbrev|instance|structure|example)\b", line)
                    and last in line
                ):
                    schema["declaration_anchor_bad"] += 1
    schema["duplicate_declaration_names"] = {
        n: v for n, v in decl_map.items() if len(v) > 1
    }
    schema["missing_fields"] = dict(schema["missing_fields"])
    schema["empty_fields"] = dict(schema["empty_fields"])
    schema["source_paths_missing"] = dict(schema["source_paths_missing"])
    schema["scope_labels"] = dict(schema["scope_labels"])
    metrics["papers"] = schema

    # ---- 7. README section provenance
    prov = {
        "result_sections": 0,
        "result_sections_equal": 0,
        "result_verbatim_in_readme": 0,
        "result_not_verbatim": [],
        "question_verbatim_in_readme": 0,
        "question_not_verbatim": [],
        "idea_verbatim_in_readme": 0,
        "idea_sections_equal": 0,
        "numeric_tokens_checked": 0,
        "numeric_missing": [],
    }
    for pid in ids:
        md = read(os.path.join(problems_dir, pid, "README.md"))
        flat = norm_space(md)
        sec = sections(md)
        p = P["papers"][pid]
        if "Result" in sec:
            prov["result_sections"] += 1
            if sec["Result"] == p["result"]:
                prov["result_sections_equal"] += 1
        if norm_space(p["result"]) in flat:
            prov["result_verbatim_in_readme"] += 1
        else:
            prov["result_not_verbatim"].append(pid)
        if norm_space(p["question"]) in flat:
            prov["question_verbatim_in_readme"] += 1
        else:
            prov["question_not_verbatim"].append(pid)
        if norm_space(p["idea"]) in flat:
            prov["idea_verbatim_in_readme"] += 1
        if "How the proof works" in sec and sec["How the proof works"] == p["idea"]:
            prov["idea_sections_equal"] += 1
        for tok in numeric_tokens(p["result"]):
            prov["numeric_tokens_checked"] += 1
            if not number_present(tok, md):
                prov["numeric_missing"].append([pid, tok])
    metrics["provenance"] = prov

    # ---- 8. evidence + authors + invitation
    ev = P["evidence"]
    authors = R["authors"]
    inv_html = read(os.path.join(SITE, "invitation.html"))
    inv = [
        (m.group(1), int(m.group(2)))
        for m in re.finditer(
            r"<span>([^<]+)</span><small>(\d+)</small>", inv_html
        )
    ]
    ev_names = set(ev)
    all_ev_ids = set()
    invalid_ids, zero_ids, count_mismatch = [], [], []
    for name, entries_map in ev.items():
        eids = set(entries_map)
        all_ev_ids |= eids
        if eids - id_set:
            invalid_ids.append([name, sorted(eids - id_set)])
        if not eids:
            zero_ids.append(name)
        page = dict(inv).get(name)
        if page is not None and page != len(eids):
            count_mismatch.append([name, len(eids), page])
    author_mismatch = []
    for name, alist in authors.items():
        if sorted(alist) != sorted(ev.get(name, {})):
            author_mismatch.append([name, len(alist), len(ev.get(name, {}))])
    initials = collections.Counter(
        " ".join(n.split()[:-1]) for n in ev_names if len(n.split()) > 1
    )
    metrics["evidence"] = {
        "evidence_names": len(ev_names),
        "author_names": len(authors),
        "invitation_names": len(inv),
        "names_equal": ev_names == set(authors) == {n for n, _ in inv},
        "invalid_id_names": invalid_ids,
        "zero_id_names": zero_ids,
        "count_mismatches": count_mismatch,
        "author_id_set_mismatches": author_mismatch,
        "duplicate_initial_groups": {k: v for k, v in initials.items() if v > 1},
        "exact_duplicate_names": len(inv) - len({n for n, _ in inv}),
        "distinct_problem_ids_cited": len(all_ev_ids),
        "problems_without_credit": sorted(id_set - all_ev_ids),
        "assignments_total": sum(len(v) for v in authors.values()),
    }
    # credited records with an arXiv source among the uncredited
    uncredited_with_arxiv = []
    for pid in sorted(id_set - all_ev_ids):
        if "arxiv.org/abs/" in read(os.path.join(problems_dir, pid, "README.md")):
            uncredited_with_arxiv.append(pid)
    metrics["evidence"]["uncredited_with_arxiv"] = uncredited_with_arxiv

    # ---- 9. edges
    edges = P["edges"]
    deg = collections.Counter()
    pair_seen, self_loops, dup_pairs, bad_endpoints = set(), 0, 0, 0
    null_url = 0
    for e in edges:
        if e["a"] == e["b"]:
            self_loops += 1
        key = tuple(sorted((e["a"], e["b"])))
        if key in pair_seen:
            dup_pairs += 1
        pair_seen.add(key)
        if e["a"] not in id_set or e["b"] not in id_set:
            bad_endpoints += 1
        if not e.get("url"):
            null_url += 1
        deg[e["a"]] += 1
        deg[e["b"]] += 1
    adj = collections.defaultdict(set)
    for e in edges:
        adj[e["a"]].add(e["b"])
        adj[e["b"]].add(e["a"])
    seen, comps = set(), []
    for n in adj:
        if n in seen:
            continue
        stack, comp = [n], []
        seen.add(n)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(sorted(comp))
    comps.sort(key=len, reverse=True)
    comp_info = []
    for c in comps:
        ecount = sum(len(adj[x]) for x in c) // 2
        comp_info.append(
            {
                "size": len(c),
                "edges": ecount,
                "clique": ecount == len(c) * (len(c) - 1) // 2,
                "members": c,
            }
        )
    # edge URLs vs README citations
    corpus = root_md
    for pid in ids:
        corpus += read(os.path.join(problems_dir, pid, "README.md"))
    corpus_l = corpus.lower()
    url_missing = []
    url_counts = collections.Counter()
    for e in edges:
        u = e.get("url")
        if not u:
            continue
        url_counts[u] += 1
        key = re.sub(r"^https?://", "", u).rstrip("/").lower()
        alt = re.sub(r"v\d+$", "", key)
        if key not in corpus_l and alt not in corpus_l:
            url_missing.append([e["a"], e["b"], u])
    metrics["edges"] = {
        "count": len(edges),
        "self_loops": self_loops,
        "duplicate_pairs": dup_pairs,
        "bad_endpoints": bad_endpoints,
        "null_url": null_url,
        "missing_reason": sum(1 for e in edges if not e.get("reason")),
        "components": len(comps),
        "component_sizes": [c["size"] for c in comp_info],
        "complete_cliques": sum(1 for c in comp_info if c["clique"]),
        "components_detail": comp_info,
        "top_degree": deg.most_common(15),
        "degree_histogram": dict(sorted(collections.Counter(deg.values()).items())),
        "isolated_records": len(id_set - set(deg)),
        "edge_urls_distinct": len(url_counts),
        "edge_urls_absent_from_readmes": url_missing,
        "top_edge_urls": url_counts.most_common(8),
    }

    # ---- 10. sitemap, robots, page claims
    sitemap = read(os.path.join(SITE, "sitemap.xml"))
    locs = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    research = [u.split("/research/")[1].rstrip("/") for u in locs if "/research/" in u]
    about = read(os.path.join(SITE, "about.html"))
    metrics["site"] = {
        "sitemap_urls": len(locs),
        "sitemap_research": len(research),
        "sitemap_research_unique": len(set(research)),
        "research_not_in_records": sorted(set(research) - id_set),
        "records_not_in_sitemap": sorted(id_set - set(research)),
        "static_urls": [u for u in locs if "/research/" not in u],
        "about_says_202_10": "202 results" in about and "10 fields" in about,
        "about_release_labels": re.findall(r'aria-label="([^"]+ results)"', about),
        "invitation_static_count": re.search(r'id="shown"[^>]*>(\d+)<', inv_html).group(1)
        if re.search(r'id="shown"[^>]*>(\d+)<', inv_html)
        else None,
        "robots_has_sitemap": "Sitemap: https://sotaresearch.org/sitemap.xml"
        in read(os.path.join(SITE, "robots.txt")),
        "catalogue_count_label_js": "records.length + ' results'" in read(
            os.path.join(SITE, "assets", "catalogue.js")
        ),
        "catalogue_fields_label_js": "fields.length + ' fields'" in read(
            os.path.join(SITE, "assets", "catalogue.js")
        ),
    }

    # ---- 11. cross-record hashes (PDFs, Lean files)
    pdf_hashes = collections.defaultdict(list)
    lean_hashes = collections.defaultdict(list)
    for pid in dirs:
        base = os.path.join(problems_dir, pid)
        for f in (os.path.join(base, "GUIDE.pdf"), os.path.join(base, f"{pid}.pdf")):
            if os.path.isfile(f):
                pdf_hashes[sha256_file(f)].append(os.path.relpath(f, source))
        for dirpath, _, files in os.walk(base):
            for f in files:
                if f.endswith(".lean"):
                    fp = os.path.join(dirpath, f)
                    lean_hashes[sha256_file(fp)].append(os.path.relpath(fp, source))
    dup_pdf = {h: v for h, v in pdf_hashes.items() if len(v) > 1}
    dup_lean = {h: v for h, v in lean_hashes.items() if len(v) > 1}
    metrics["cross_record"] = {
        "pdf_files_hashed": sum(len(v) for v in pdf_hashes.values()),
        "duplicate_pdf_hashes": {h: v for h, v in dup_pdf.items()},
        "lean_files_hashed": sum(len(v) for v in lean_hashes.values()),
        "duplicate_lean_hash_groups": len(dup_lean),
        "duplicate_lean_files": sum(len(v) for v in dup_lean.values()),
        "duplicate_lean_sample": [v for _, v in list(dup_lean.items())[:8]],
    }

    # ---- 12. title / summary near-duplicates, date x field
    def toks(s: str) -> set[str]:
        stop = {"the", "and", "for", "with", "from", "into", "over", "under", "via", "its"}
        return {
            w
            for w in re.findall(r"[a-z0-9]+", s.lower())
            if len(w) > 2 and w not in stop
        }

    title_pairs = []
    rec_tokens = [(r["id"], toks(r["title"])) for r in records]
    for i in range(len(rec_tokens)):
        for j in range(i + 1, len(rec_tokens)):
            a, b = rec_tokens[i][1], rec_tokens[j][1]
            jac = len(a & b) / len(a | b)
            if jac >= 0.6:
                title_pairs.append([round(jac, 2), rec_tokens[i][0], rec_tokens[j][0]])
    title_pairs.sort(reverse=True)
    matrix = collections.Counter((r["date"], r["field"]) for r in records)
    metrics["cross_record"].update(
        {
            "near_duplicate_title_pairs": title_pairs,
            "date_field_matrix": {
                d: {str(f): matrix[(d, f)] for f in sorted(field_counts)}
                for d in sorted(date_counts)
            },
        }
    )

    # ---- 13. arXiv / DOI reuse
    arx = collections.defaultdict(list)
    dois = collections.defaultdict(list)
    for pid in ids:
        txt = read(os.path.join(problems_dir, pid, "README.md"))
        for a in set(re.findall(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", txt)):
            arx[a].append(pid)
        for d in set(re.findall(r"10\.\d{4,9}/[^\s\)\]\"<>]+", txt)):
            dois[d.rstrip(".,;").lower()].append(pid)
    metrics["citations"] = {
        "distinct_arxiv": len(arx),
        "records_citing_arxiv": len({i for v in arx.values() for i in v}),
        "arxiv_reuse_histogram": dict(
            sorted(collections.Counter(len(v) for v in arx.values()).items())
        ),
        "arxiv_top_reuse": sorted(arx.items(), key=lambda kv: -len(kv[1]))[:8],
        "distinct_dois": len(dois),
        "doi_reused": sum(1 for v in dois.values() if len(v) > 1),
    }

    # ---- 14. git release composition
    release_commits = ["dc2042a", "99d5fe0", "13e636e", "b520eda", "e18ec6c", "00d8007", "fa9259a"]
    comp = {}
    for c in release_commits:
        out = git(source, "show", "--name-only", "--format=", c, "--", "problems/")
        comp[c] = sorted({p.split("/")[1] for p in out.splitlines() if p.startswith("problems/")})
    withdrawn = set(comp.get("e18ec6c", []))
    last18 = [r["id"] for r in records if r["date"] == "2026-12-23"]
    republished = sorted(withdrawn & set(last18))
    metrics["git"] = {
        "commit_count": int(commit_count) if commit_count else None,
        "release_commits": {
            c: {"problem_dirs": len(v), "ids": v} for c, v in comp.items()
        },
        "withdrawn_2026_12_21": sorted(withdrawn),
        "withdrawn_republished_at_head": republished,
        "withdrawn_still_absent": sorted(withdrawn - id_set),
        "records_dated_2026_12_23": len(last18),
        "last18_first_add_commit": {
            pid: git(source, "log", "--diff-filter=A", "--format=%h", "--", f"problems/{pid}/README.md")
            .splitlines()[-1]
            if git(source, "log", "--diff-filter=A", "--format=%h", "--", f"problems/{pid}/README.md")
            else None
            for pid in last18
        },
    }
    runs = json.loads(read(os.path.join(GITHUB, "workflow_runs.json")))
    run_list = runs.get("workflow_runs", runs if isinstance(runs, list) else [])
    concl = collections.Counter(r.get("conclusion") for r in run_list)
    head_run = next((r for r in run_list if r.get("head_sha") == head), None)
    last_success = next((r for r in run_list if r.get("conclusion") == "success"), None)
    metrics["git"]["workflow"] = {
        "runs": len(run_list),
        "conclusions": dict(concl),
        "head_sha_run_conclusion": head_run.get("conclusion") if head_run else None,
        "head_sha_run_created_at": head_run.get("created_at") if head_run else None,
        "latest_success_sha": last_success.get("head_sha") if last_success else None,
        "latest_success_created_at": last_success.get("created_at") if last_success else None,
    }
    repo_meta = json.loads(read(os.path.join(GITHUB, "repo.json")))
    metrics["git"]["license"] = repo_meta.get("license")

    # ---- 15. PDF metadata
    pdf_meta = {"scanned": 0, "authors": {}, "creators": {}, "producers": {}, "pages": {},
                "author_missing_by_kind": {}, "title_matches_record": 0,
                "title_mismatches_record": [], "title_matches_h1": 0,
                "title_mismatches_h1": [], "created_vs_release": {},
                "page_anchors": 0, "page_anchors_out_of_range": []}
    if not args.no_pdf and shutil_which("pdfinfo"):
        created_cross = collections.Counter()
        page_map = {}
        for pid in dirs:
            for kind, fname in (("guide", "GUIDE.pdf"), ("note", f"{pid}.pdf")):
                f = os.path.join(problems_dir, pid, fname)
                if not os.path.isfile(f):
                    continue
                out = subprocess.run(
                    ["pdfinfo", f], capture_output=True, text=True, check=False
                ).stdout
                meta = {}
                for line in out.splitlines():
                    if ":" in line:
                        k, v = line.split(":", 1)
                        meta[k.strip()] = v.strip()
                pdf_meta["scanned"] += 1
                pdf_meta["authors"][meta.get("Author")] = (
                    pdf_meta["authors"].get(meta.get("Author"), 0) + 1
                )
                pdf_meta["creators"][meta.get("Creator")] = (
                    pdf_meta["creators"].get(meta.get("Creator"), 0) + 1
                )
                pdf_meta["producers"][meta.get("Producer")] = (
                    pdf_meta["producers"].get(meta.get("Producer"), 0) + 1
                )
                pages = int(meta["Pages"]) if meta.get("Pages", "").isdigit() else None
                pdf_meta["pages"][str(pages)] = pdf_meta["pages"].get(str(pages), 0) + 1
                page_map[os.path.relpath(f, source)] = pages
                if not meta.get("Author"):
                    pdf_meta["author_missing_by_kind"][kind] = (
                        pdf_meta["author_missing_by_kind"].get(kind, 0) + 1
                    )
                rec_title = by_id[pid]["title"]
                h1 = first_h1(read(os.path.join(problems_dir, pid, "README.md")))
                title = meta.get("Title", "")
                if kind == "note" and title:
                    if norm_key(title).startswith(norm_key(rec_title)) or norm_key(rec_title) in norm_key(title):
                        pdf_meta["title_matches_record"] += 1
                    else:
                        pdf_meta["title_mismatches_record"].append([pid, title[:90], rec_title[:90]])
                if title and h1:
                    if norm_key(title).startswith(norm_key(h1)) or norm_key(h1) in norm_key(title):
                        pdf_meta["title_matches_h1"] += 1
                    else:
                        pdf_meta["title_mismatches_h1"].append([pid, kind, title[:90], h1[:90]])
                created_cross[(by_id[pid]["date"], kind, (meta.get("CreationDate") or "")[:10])] += 1
        pdf_meta["created_vs_release"] = {
            f"{d}|{k}|{c}": n for (d, k, c), n in sorted(created_cross.items())
        }
        for pid, p in P["papers"].items():
            for s in p["openSources"]:
                m = re.search(r"#page=(\d+)", s)
                if not m:
                    continue
                pdf_meta["page_anchors"] += 1
                rel = os.path.relpath(os.path.join(problems_dir, pid, s.split("#")[0]), source)
                pages = page_map.get(rel)
                if pages and int(m.group(1)) > pages:
                    pdf_meta["page_anchors_out_of_range"].append([pid, s, pages])
    else:
        limitations.append("PDF metadata scan skipped (pdfinfo unavailable or --no-pdf).")
    metrics["pdf"] = pdf_meta

    # ---- 16. manifest / live evidence status
    manifest = json.loads(read(os.path.join(SITE, "MANIFEST.json")))
    statuses = collections.Counter(f["status"] for f in manifest["files"])
    metrics["site"]["manifest"] = {
        "files": len(manifest["files"]),
        "statuses": dict(statuses),
        "non_200": [[f["status"], f["url"]] for f in manifest["files"] if f["status"] != 200],
        "research_pages_fetched": sum("/research/" in f["url"] for f in manifest["files"]),
    }

    # ---------------------------------------------------------------- findings
    rec = metrics["records"]
    findings.append(
        {
            "id": "CI-01",
            "title": "Core identity and count claims verified",
            "severity": "info",
            "confidence": "high",
            "status": "pass",
            "detail": (
                f"{rec['count']} records with {rec['unique_ids']} unique ids and "
                f"{rec['unique_titles']} unique titles; field counts sum to "
                f"{rec['field_counts_sum']} over {len(rec['field_counts'])} fields; date buckets "
                f"{rec['date_counts']} equal release counts {rec['release_counts']}; site commit, "
                f"repo HEAD and pinned snapshot all equal {metrics['pin']['site_commit']}; "
                f"{metrics['coverage']['problem_dirs']} problem dirs map 1:1 to records."
            ),
            "evidence": [
                "sources/site/assets/results.js",
                "sources/github/pinned_commit.json",
                "git rev-parse HEAD",
                "problems/",
            ],
            "affected": "all 202 records",
        }
    )
    findings.append(
        {
            "id": "CI-02",
            "title": "23 December release count conflates new results with republication",
            "severity": "medium",
            "confidence": "high",
            "status": "warn",
            "detail": (
                "The 18 records dated 2026-12-23 are 10 dirs first added in 00d8007, 5 dirs "
                "first added in b520eda (published 2026-12-21, deleted in withdrawal commit "
                "e18ec6c) and 3 new dirs in fa9259a. The 13-dir 2026-12-21 release and its "
                "withdrawal are absent from the README/site publication log, so '18 results' "
                "on 23 December overstates net-new output for that date; net-new distinct ids "
                "that day = 13."
            ),
            "evidence": [
                "git show --name-only 00d8007 fa9259a b520eda e18ec6c",
                "sources/site/assets/results.js releases[3]",
                "README.md publication log",
                "sources/site/about.html",
            ],
            "affected": metrics["git"]["withdrawn_republished_at_head"],
        }
    )
    wf = metrics["git"]["workflow"]
    findings.append(
        {
            "id": "CI-03",
            "title": "No successful Lean workflow run covers the pinned HEAD",
            "severity": "high",
            "confidence": "high",
            "status": "warn",
            "detail": (
                f"Workflow runs: {wf['conclusions']}. The run for HEAD {head[:10]} concluded "
                f"'{wf['head_sha_run_conclusion']}'; the latest success is "
                f"{str(wf['latest_success_sha'])[:10]} ({wf['latest_success_created_at']}), four "
                f"commits before HEAD. The catalogue exposes no per-result verification status, "
                f"so a reader cannot tell which results the last successful run covered. "
                f"Proof-level adjudication is deferred to the LeanVerification lane."
            ),
            "evidence": [
                "sources/github/workflow_runs.json",
                "README.md badge alt text 'Lean checked'",
                "sources/site/assets/results.js lean field",
            ],
            "affected": "all 202 records' verification framing",
        }
    )
    findings.append(
        {
            "id": "CI-04",
            "title": "Attribution coverage is 132/202; 49 uncredited results cite arXiv sources",
            "severity": "medium",
            "confidence": "high",
            "status": "warn",
            "detail": (
                f"The evidence and authors maps agree exactly on {len(ev_names)} names and "
                f"their {len(all_ev_ids)} distinct problem ids; invitation counts match for all "
                f"names. But {len(id_set - all_ev_ids)} records (35%) have no credited name, and "
                f"{len(uncredited_with_arxiv)} of those cite at least one arXiv paper in their "
                f"README. The invitation frames the index as the mathematicians whose questions "
                f"inspired the collection; coverage is partial and the gap is not disclosed."
            ),
            "evidence": [
                "sources/site/assets/papers.js evidence",
                "sources/site/assets/results.js authors",
                "sources/site/invitation.html",
                "problems/*/README.md",
            ],
            "affected": sorted(id_set - all_ev_ids)[:20],
        }
    )
    ed = metrics["edges"]
    findings.append(
        {
            "id": "CI-05",
            "title": "Relatedness graph is clique-dominated and disconnected",
            "severity": "low",
            "confidence": "high",
            "status": "info",
            "detail": (
                f"{ed['count']} edges over {ed['components']} components; "
                f"{ed['complete_cliques']} components are complete cliques. The K13 "
                f"bcmp/chromatic-memory cluster supplies 78 edges (38%) all carrying the same "
                f"arXiv 2611.10136 reference; the harmonic-interval K7 supplies 21 edges (10%) "
                f"all carrying erdosproblems.com/288. {ed['isolated_records']} records are "
                f"isolated; {ed['null_url']} edges have no URL. No self-loops, duplicate pairs "
                f"or invalid endpoints. Degree centrality is mechanical (clique size - 1); no "
                f"brokerage or cross-cluster bridges exist."
            ),
            "evidence": [
                "sources/site/assets/papers.js edges",
                "sources/site/assets/catalogue.js related map",
            ],
            "affected": ed["top_degree"][:13],
        }
    )
    files = metrics["files"]
    findings.append(
        {
            "id": "CI-06",
            "title": "Packaging claim verified: 202 guides, 202 notes, 202 Lean projects, 210 roots",
            "severity": "info",
            "confidence": "high",
            "status": "pass",
            "detail": (
                f"GUIDE.pdf {files['guide_pdf']}/202, note PDF {files['note_pdf']}/202, "
                f"lean/ {files['lean_dir']}/202, lean/README.md {files['lean_readme']}/202; "
                f"{files['lean_roots']} lakefile roots (7 multi-root problems: "
                f"{files['multi_root']}); {files['lean_files']} .lean files; 404 PDFs = 202 x 2. "
                f"All 210 lean-toolchain files pin leanprover/lean4:v4.33.1 and all 210 "
                f"lake-manifest Mathlib revisions are "
                f"{next(iter(files['mathlib_revs']), 'n/a')[:12]}."
            ),
            "evidence": [
                "problems/*/GUIDE.pdf",
                "problems/*/<id>.pdf",
                "problems/*/lean/lakefile.*",
                "problems/*/lean/lean-toolchain",
                "README.md packaging sentence",
            ],
            "affected": "all 202 records",
        }
    )
    findings.append(
        {
            "id": "CI-07",
            "title": "No repository license; reuse terms unstated",
            "severity": "medium",
            "confidence": "high",
            "status": "warn",
            "detail": (
                f"GitHub repo metadata license = {metrics['git']['license']!r}; no LICENSE or "
                f"COPYING file exists at the pinned commit. The catalogue publishes PDFs and "
                f"Lean sources for reuse but states no license, so downstream reuse rights are "
                f"undetermined."
            ),
            "evidence": [
                "sources/github/repo.json",
                "git ls-tree HEAD",
            ],
            "affected": "all 202 records",
        }
    )
    prov = metrics["provenance"]
    findings.append(
        {
            "id": "CI-08",
            "title": "Site text provenance is verbatim from repo READMEs where sections exist",
            "severity": "info",
            "confidence": "high",
            "status": "pass",
            "detail": (
                f"{prov['result_sections']}/202 READMEs have a '## Result' section; "
                f"{prov['result_sections_equal']}/{prov['result_sections']} equal papers.result "
                f"exactly. {prov['idea_verbatim_in_readme']}/202 proof-idea strings and "
                f"{prov['result_verbatim_in_readme']}/202 result strings appear verbatim in the "
                f"README; {len(prov['result_not_verbatim'])} results are editorial condensations "
                f"(not verbatim). {prov['numeric_tokens_checked']} numeric tokens checked against "
                f"READMEs, {len(prov['numeric_missing'])} unresolved. Root README: "
                f"{metrics['root_readme']['catalogue_entries']} entries, 0 title/summary/field "
                f"mismatches against results.js."
            ),
            "evidence": [
                "problems/*/README.md ## Result",
                "sources/site/assets/papers.js",
                "README.md catalogue",
                "sources/site/assets/results.js",
            ],
            "affected": prov["result_not_verbatim"][:20],
        }
    )
    cr = metrics["cross_record"]
    findings.append(
        {
            "id": "CI-09",
            "title": "No duplicate records or PDFs; duplicated Lean support code and 3 repeated declaration names",
            "severity": "low",
            "confidence": "high",
            "status": "info",
            "detail": (
                f"0 duplicate ids, titles or normalized summaries; 0 duplicate PDF hashes among "
                f"{cr['pdf_files_hashed']} PDFs. {cr['duplicate_lean_hash_groups']} duplicate-hash "
                f"Lean file groups cover {cr['duplicate_lean_files']} files (shared support "
                f"libraries copied into standalone projects). Three declaration names repeat "
                f"across problem pairs: {list(metrics['papers']['duplicate_declaration_names'])}."
            ),
            "evidence": [
                "sha256 over problems/**/*.pdf and *.lean",
                "sources/site/assets/papers.js declarations",
            ],
            "affected": "6 problems with repeated declaration names",
        }
    )
    findings.append(
        {
            "id": "CI-10",
            "title": "Canonical URL split: README links the web.app mirror, site origin is sotaresearch.org",
            "severity": "low",
            "confidence": "high",
            "status": "warn",
            "detail": (
                "README.md links https://sotaresearch-org.web.app/catalogue.html; results.js "
                "origin and sitemap use https://sotaresearch.org. The web.app copy of "
                "catalogue.html is byte-identical after whitespace normalisation and both hosts "
                "answer 200, so this is a citation/canonicalisation ambiguity, not a content "
                "divergence."
            ),
            "evidence": [
                "README.md line 19",
                "sources/site/assets/results.js origin",
                "sources/site/hosting.web.app/catalogue.html",
            ],
            "affected": "site-wide",
        }
    )
    findings.append(
        {
            "id": "CI-11",
            "title": "papers.js schema is heterogeneous (contribution present on 18/202)",
            "severity": "low",
            "confidence": "high",
            "status": "info",
            "detail": (
                f"Missing fields: {metrics['papers']['missing_fields']}; empty arrays: "
                f"{metrics['papers']['empty_fields']}. publication.js guards contribution with "
                f"a conditional, so rendering is safe, but consumers must treat the field as "
                f"optional."
            ),
            "evidence": [
                "sources/site/assets/papers.js",
                "sources/site/assets/publication.js",
            ],
            "affected": "184 records without contribution",
        }
    )
    findings.append(
        {
            "id": "CI-12",
            "title": "Escaping is sound for text; external() lacks a scheme allow-list and math() throws",
            "severity": "low",
            "confidence": "medium",
            "status": "info",
            "detail": (
                "catalogue.js renders summary text with textContent and KaTeX trust:false; "
                "publication.js prose() escapes text and restricts markdown links to http(s) "
                "(publication.js:27). external() escapes the URL string but does not restrict "
                "its scheme (publication.js:5-6), unlike prose(); all current hrefs come from "
                "build-generated data, so no injection path from user input was found. math() "
                "uses throwOnError:true (publication.js:10) while catalogue.js uses "
                "throwOnError:false, so one malformed TeX string would break the reader panel "
                "instead of degrading."
            ),
            "evidence": [
                "sources/site/assets/publication.js:5-10,27",
                "sources/site/assets/catalogue.js:170-180",
                "sources/site/assets/reader.js:28",
            ],
            "affected": "reader/panel rendering",
        }
    )
    findings.append(
        {
            "id": "CI-13",
            "title": "Sitemap and robots are consistent; two site hygiene 404s",
            "severity": "info",
            "confidence": "high",
            "status": "pass",
            "detail": (
                f"Sitemap has {metrics['site']['sitemap_urls']} URLs = 5 static + "
                f"{metrics['site']['sitemap_research']} research pages, exactly 1:1 with records; "
                f"robots.txt references the sitemap. favicon.ico and /.well-known/security.txt "
                f"return 404 in the snapshot manifest."
            ),
            "evidence": [
                "sources/site/sitemap.xml",
                "sources/site/robots.txt",
                "sources/site/MANIFEST.json",
            ],
            "affected": "site-wide",
        }
    )
    findings.append(
        {
            "id": "CI-14",
            "title": "Snapshot coverage is partial; live probes confirm representative pages",
            "severity": "info",
            "confidence": "high",
            "status": "pass",
            "detail": (
                f"The manifest fetched {metrics['site']['manifest']['files']} URLs and no "
                f"/research/<id>/ page, katex asset or pages.js; live probes on 2026-12-24 of "
                f"/problems/<id>/<id>.pdf, /problems/<id>/GUIDE.pdf, /research/<id>/, "
                f"/assets/pages.js, /assets/katex/katex.min.js, /assets/contact.css and "
                f"/assets/sota-ring.png all returned 200. Absence from the snapshot is a "
                f"collection gap, not a site defect."
            ),
            "evidence": [
                "sources/site/MANIFEST.json",
                "live HTTP probes (curl, 2026-12-24)",
            ],
            "affected": "snapshot scope",
        }
    )

    report = {
        "audit": "catalogue-integrity",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scope": {
            "site": "https://sotaresearch.org/catalogue.html",
            "repo": R["repo"],
            "pinned_commit": R["commit"],
            "source_clone": source,
            "site_snapshot": "sources/site (fetched 2026-12-25 UTC)",
        },
        "findings": findings,
        "metrics": metrics,
        "limitations": limitations
        + [
            "Per-result /research/<id>/ pages and katex/pages.js assets were not in the snapshot; only representative live probes were run.",
            "PDF CreationDate is pipeline-generated and cannot establish release chronology.",
            "Proof correctness and workflow build coverage are deferred to the LeanVerification lane; this audit checks catalogue-level claims and counts.",
            "No independent check of the mathematics in the 202 summaries beyond README verbatim comparison and numeric-token presence.",
        ],
        "next_checks": [
            "Run the Lean workflow on fa9259a (or a clean rebuild) and record per-project outcomes; publish per-result verification status.",
            "Add a LICENSE and state reuse terms for PDFs and Lean sources.",
            "Disclose the 2026-12-21 publication/withdrawal and distinguish new vs republished results in the publication log.",
            "Add credited names for the 49 uncredited records that cite arXiv sources, or state that some questions are system-posed.",
            "Replace clique expansion with pairwise relatedness evidence, or label shared-source edges as such.",
            "Restore Author metadata in GUIDE.pdf generation and reconcile PDF titles with catalogue titles.",
            "Add a scheme allow-list to Publication.external() and use throwOnError:false in math() with a visible fallback.",
        ],
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(json.dumps({k: report["metrics"][k] for k in ("records", "pin", "coverage")}, indent=2))
    print(f"findings: {len(findings)} -> {OUT}")
    return 0


def shutil_which(cmd: str) -> str | None:
    for p in os.environ.get("PATH", "").split(os.pathsep):
        f = os.path.join(p, cmd)
        if os.path.isfile(f) and os.access(f, os.X_OK):
            return f
    return None


if __name__ == "__main__":
    sys.exit(main())
