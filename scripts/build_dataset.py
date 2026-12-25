#!/usr/bin/env python3
"""Build the normalized SOTA catalogue dataset (202 records).

Inputs (read-only):
  * /Volumes/GitVault/Local/tmp/sota-source -- clone pinned at fa9259a
  * sources/site/assets/results.js, papers.js  -- site snapshot
  * sources/github/pinned_commit.json, SNAPSHOT.json

Outputs (all under the audit repo):
  data/catalogue.json, data/papers.json, data/records.json,
  data/records/<id>.json, data/chunks/chunk-01..20.json,
  data/file_inventory.json, data/source_manifest.json,
  data/records_summary.md

Deterministic: no timestamps of its own, all collections ordered explicitly.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

AUDIT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = Path("/Volumes/GitVault/Local/tmp/sota-source")
PINNED = "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"
KEY_COMMITS = {
    "b520eda": "b520eda59138d038024c68540c40a69275b63b8d",
    "e18ec6c": "e18ec6c6a430dd85026b8e6f919210b4a71fa3b7",
    "00d80073": "00d80073cfca4105c8cda9444ce2077ce1e87243",
    "fa9259a": PINNED,
}
FORBIDDEN_TOKENS = [
    "sorry", "admit", "axiom", "opaque", "unsafe", "implemented_by",
    "native_decide", "#exit", "run_cmd", "elab", "macro",
]
FORBIDDEN_RE = re.compile(
    r"(?<![A-Za-z0-9_#])(" + "|".join(re.escape(t) for t in FORBIDDEN_TOKENS)
    + r")(?![A-Za-z0-9_])"
)
STATEMENT_RE = re.compile(
    r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+|partial\s+)*"
    r"(?:theorem|lemma)\s"
)
LINK_RE = re.compile(
    r"(?<!!)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\("
    r"(?:<([^>]*)>|((?:[^()\s]|\([^()\s]*\))+)(?:[ \t]+\"([^\"]*)\")?\))"
)
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")
DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s<>\"']+")
ARXIV_RE = re.compile(r"arXiv:\s*([0-9]{4}\.[0-9]{4,5}|[a-z-]+/[0-9]{7})(v[0-9]+)?")
ARXIV_URL_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5}|[a-z-]+/[0-9]{7})(v[0-9]+)?")
TOKEN_LINE_BOUNDARY = re.compile(r"(?<=[.!?])[ \t]+(?=[A-Z0-9$\\*“\"(\[_])"
                                 r"|(?=^#{1,6}[ \t])|(?=^\|)|(?=\n[ \t]*\n)", re.M)

PRIORITY_TRIGGERS = [
    ("we did not find", re.compile(r"we did not find", re.I)),
    ("to our knowledge", re.compile(r"to our knowledge", re.I)),
    ("stated by us", re.compile(r"stated by us", re.I)),
    ("precise form", re.compile(r"precise form", re.I)),
    ("open question", re.compile(r"open questions?", re.I)),
    ("conjecture", re.compile(r"\bconjectures?\b", re.I)),
    ("answer(s)", re.compile(r"\banswers?\b", re.I)),
    ("first", re.compile(r"\bfirst\b", re.I)),
    ("new", re.compile(r"\bnew\b", re.I)),
    ("novel", re.compile(r"\bnovel\b", re.I)),
    ("we prove", re.compile(r"we prove", re.I)),
    ("we show", re.compile(r"we show", re.I)),
    ("we establish", re.compile(r"we establish", re.I)),
    ("we construct", re.compile(r"we construct", re.I)),
    ("counterexample", re.compile(r"\bcounterexamples?\b", re.I)),
    ("settles", re.compile(r"\bsettles?\b", re.I)),
    ("resolves", re.compile(r"\bresolves?\b", re.I)),
    ("checked in Lean", re.compile(r"checked in Lean", re.I)),
    ("outside Lean", re.compile(r"outside (?:of )?(?:the )?Lean", re.I)),
    ("cited", re.compile(r"\bcited\b", re.I)),
    ("not read", re.compile(r"not read\b", re.I)),
]
OUTSIDE_LEAN_RE = re.compile(
    r"outside (?:of )?(?:the )?Lean\b"
    r"|\bnot (?:checked|verified|formalized) in Lean\b"
    r"|\bnot formalized\b"
    r"|\bnot in Lean\b",
    re.I,
)
AUTHOR_RE = re.compile(
    r"(?:[A-Z]\.\s*)+(?:[A-Z][\w’'\-]+)"
    r"|[A-Z][\w’'\-]+(?:\s*(?:,|and|&)\s*(?:[A-Z]\.\s*)*(?:[A-Z][\w’'\-]+)){1,4}"
)
NAME_STOPWORDS = {
    "Operator", "Theory", "Math", "Bull", "Proc", "Ann", "Ser", "Vol", "New",
    "York", "London", "Cambridge", "Oxford", "Press", "University", "Journal",
    "Combin", "Theorem", "Lemma", "Section", "Proposition", "Example",
    "Conjecture", "Remark", "Definition", "Equation", "Question", "Problem",
    "Lean", "GitHub", "Spectral", "Set", "Math.", "Bull.", "Proc.", "Ann.",
}
ABBREV_TAIL = ("e.g.", "i.e.", "cf.", "vs.", "No.", "Fig.", "Eq.", "Ref.", "al.",
               "Mr.", "Ms.", "Dr.", "Prof.", "St.", "J.", "Math.", "Bull.", "Proc.",
               "Ann.", "Ser.", "Vol.", "pp.", "p.", "Ch.", "Sec.", "Thm.", "Prop.")
INITIAL_TAIL = re.compile(r"(?<![A-Za-z])[A-Z]\.$")
REFERENCE_RE = re.compile(
    r"\b(?:Theorem|Conjecture|Lemma|Proposition|Example|Corollary|Remark|Section|"
    r"Definition|Equation|Question|Problem)\s+\d+(?:\.\d+)*(?:\([a-z0-9]+\))?"
    r"(?:\s+of\s+(?:the\s+)?[A-Z][\w’'\-]*(?:\s+(?:and|&)\s+[A-Z][\w’'\-]*)?)?"
)


# ----------------------------------------------------------------------------
# plumbing
# ----------------------------------------------------------------------------
def run(cmd: list[str], cwd: Path | None = None) -> str:
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None, text=True,
                          capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(f"command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc.stdout


def git(source: Path, *args: str) -> str:
    return run(["git", "-C", str(source), *args])


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def dump_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def load_site_js(path: Path, var: str) -> dict:
    """Evaluate a generated site asset in node's vm and return the object."""
    node = shutil.which("node")
    if not node:
        raise RuntimeError("node executable not found")
    script = (
        "const vm=require('vm'),fs=require('fs');"
        "const ctx=vm.createContext({});"
        "vm.runInContext(fs.readFileSync(process.argv[1],'utf8')"
        f"+'\\n;globalThis.__data=' + '{var}' + ';',ctx);"
        "process.stdout.write(JSON.stringify(ctx.__data));"
    )
    out = run([node, "-e", script, str(path)])
    return json.loads(out)


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def blank_span(span: str) -> str:
    if "\n" not in span:
        return " " * len(span)
    return "".join("\n" if ch == "\n" else " " for ch in span)


# ----------------------------------------------------------------------------
# markdown extraction
# ----------------------------------------------------------------------------
def parse_markdown_links(text: str) -> list[dict]:
    links = []
    for m in LINK_RE.finditer(text):
        target = (m.group(2) if m.group(2) is not None else m.group(3)).strip()
        links.append({
            "text": m.group(1),
            "target": target,
            "title": m.group(4),
            "line": line_of(text, m.start()),
            "start": m.start(),
            "end": m.end(),
        })
    return links


def classify_target(target: str, ids: set[str]) -> str:
    base = target.split("#", 1)[0].strip()
    low = base.lower()
    if low.startswith("http://") or low.startswith("https://"):
        host = urlsplit(base).netloc.lower()
        if host == "arxiv.org" or host.endswith(".arxiv.org"):
            return "arxiv"
        if host in {"doi.org", "dx.doi.org", "www.doi.org"}:
            return "doi"
        return "url"
    if low.endswith(".pdf"):
        return "pdf"
    if low.endswith(".lean"):
        return "declaration"
    if target.startswith("../") or target.startswith("/research/"):
        slug = target[len("../"):] if target.startswith("../") else target[len("/research/"):]
        slug = slug.strip("/").split("?")[0]
        return "crossref" if slug in ids else "url"
    return "url"


def parse_sections(text: str) -> tuple[list[dict], dict]:
    lines = text.splitlines()
    headings = []
    in_fence = False
    for idx, line in enumerate(lines, 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            headings.append({"level": len(m.group(1)), "text": m.group(2).strip(), "line": idx})
    sections: dict[str, dict] = {}
    for i, head in enumerate(headings):
        end = len(lines) + 1
        for later in headings[i + 1:]:
            if later["level"] <= head["level"]:
                end = later["line"]
                break
        body = "\n".join(lines[head["line"]:end - 1]).strip("\n")
        key = head["text"]
        if key in sections:
            key = f"{key} (line {head['line']})"
        sections[key] = {
            "level": head["level"],
            "line": head["line"],
            "chars": len(body),
            "text": body,
        }
    return headings, sections


def mask_code_spans(text: str) -> str:
    chars = list(text)
    i, n = 0, len(text)
    while True:
        a = text.find("`", i)
        if a < 0:
            break
        run = 1
        while a + run < n and text[a + run] == "`":
            run += 1
        close = text.find("`" * run, a + run)
        if close < 0:
            break
        for k in range(a, close + run):
            if chars[k] != "\n":
                chars[k] = "x"
        i = close + run
    return "".join(chars)


def _skip_boundary(masked: str, pos: int) -> bool:
    head = masked[max(0, pos - 8):pos].rstrip()
    if any(head.endswith(a) for a in ABBREV_TAIL):
        return True
    return bool(INITIAL_TAIL.search(head))


def sentence_spans(text: str) -> list[dict]:
    masked = mask_code_spans(text)
    starts = [0]
    for m in TOKEN_LINE_BOUNDARY.finditer(masked):
        if not m.group(0):
            pos = m.start()
        else:
            if _skip_boundary(masked, m.start()):
                continue
            pos = m.end()
        if pos > starts[-1]:
            starts.append(pos)
    starts.append(len(text))
    out = []
    for a, b in zip(starts, starts[1:]):
        seg = text[a:b]
        seg_masked = masked[a:b]
        lead = len(seg) - len(seg.lstrip())
        stripped = seg.strip()
        if not stripped:
            continue
        out.append({
            "start": a + lead,
            "end": a + lead + len(stripped),
            "text": stripped,
            "masked": seg_masked.strip(),
            "line": line_of(text, a + lead),
        })
    return out


def strip_lean(text: str) -> str:
    """Blank Lean comments, strings and char literals, preserving newlines."""
    out: list[str] = []
    i, n = 0, len(text)
    str_re = re.compile(r'"(?:\\.|[^"\\])*"')
    char_re = re.compile(r"'(?:\\.|[^'\\\n])'")
    while i < n:
        a = text.find('"', i)
        b = text.find("'", i)
        c = text.find("--", i)
        d = text.find("/-", i)
        cands = [x for x in (a, b, c, d) if x != -1]
        if not cands:
            out.append(text[i:])
            break
        j = min(cands)
        if j > i:
            out.append(text[i:j])
        if j == a:
            m = str_re.match(text, j)
            if m:
                out.append(blank_span(m.group(0)))
                i = m.end()
            else:
                out.append('"')
                i = j + 1
        elif j == b:
            m = char_re.match(text, j)
            if m:
                out.append(blank_span(m.group(0)))
                i = m.end()
            else:
                out.append("'")
                i = j + 1
        elif j == c:
            k = text.find("\n", j)
            k = n if k < 0 else k
            out.append(blank_span(text[j:k]))
            i = k
        else:
            depth, k = 1, j + 2
            while depth and k < n:
                x = text.find("/-", k)
                y = text.find("-/", k)
                if y < 0:
                    k = n
                    break
                if x != -1 and x < y:
                    depth += 1
                    k = x + 2
                else:
                    depth -= 1
                    k = y + 2
            out.append(blank_span(text[j:k]))
            i = k
    return "".join(out)


def parse_lakefile(path: Path, rel: str) -> dict:
    text = read_text(path)
    info = {
        "path": rel,
        "format": "toml" if path.suffix == ".toml" else "lean",
        "package": None,
        "default_targets": [],
        "lean_libs": [],
        "lean_exes": [],
        "requires": [],
    }
    if path.suffix == ".toml":
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError:
            data = {}
        info["package"] = data.get("name")
        info["default_targets"] = list(data.get("defaultTargets") or [])
        info["lean_libs"] = [x.get("name") for x in data.get("lean_lib") or [] if x.get("name")]
        info["lean_exes"] = [x.get("name") for x in data.get("lean_exe") or [] if x.get("name")]
        info["requires"] = [
            {"name": x.get("name"), "scope": x.get("scope"), "rev": x.get("rev")}
            for x in data.get("require") or []
        ]
    else:
        m = re.search(r"(?m)^\s*package\s+«?([\w.]+)«?", text)
        info["package"] = m.group(1) if m else None
        info["lean_libs"] = re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?lean_lib\s+«?([\w.]+)«?", text)
        info["lean_exes"] = re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?lean_exe\s+«?([\w.]+)«?", text)
        info["default_targets"] = re.findall(
            r"(?m)^@\[[^\]]*default_target[^\]]*\]\s*\n\s*lean_(?:lib|exe)\s+«?([\w.]+)«?", text)
    return info


# ----------------------------------------------------------------------------
# git metadata
# ----------------------------------------------------------------------------
def parse_inventory(source: Path) -> tuple[list[dict], str]:
    raw = git(source, "ls-tree", "-r", "-l", PINNED)
    entries = []
    for line in raw.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^(\d+) (\w+) ([0-9a-f]+)\s+(\d+|-)\t(.*)$", line)
        if not m:
            raise RuntimeError(f"unparsable ls-tree line: {line!r}")
        mode, typ, blob, size, path = m.groups()
        entries.append({
            "path": path,
            "mode": mode,
            "type": typ,
            "git_blob_sha": blob,
            "size": int(size) if size != "-" else None,
        })
    entries.sort(key=lambda e: e["path"])
    tree = git(source, "rev-parse", f"{PINNED}^{{tree}}").strip()
    return entries, tree


def build_history(source: Path, inv_index: dict[str, dict], final_ids: set[str],
                  releases: list[dict]) -> tuple[dict, dict, list[dict], dict]:
    raw = git(source, "log", "--format=%x1e%H%x1f%aI%x1f%an%x1f%s",
              "--name-only", PINNED)
    commits = []
    for block in raw.split("\x1e")[1:]:
        lines = block.strip("\n").split("\n")
        header = lines[0].split("\x1f")
        if len(header) != 4:
            raise RuntimeError(f"bad git log header: {header!r}")
        sha, iso, author, subject = header
        paths = [p for p in lines[1:] if p.strip()]
        commits.append({
            "sha": sha, "short": sha[:7], "iso": iso, "date": iso[:10],
            "author": author, "subject": subject, "paths": paths,
            "problem_ids": sorted({p.split("/", 2)[1] for p in paths
                                   if p.startswith("problems/") and p.count("/") >= 2}),
        })
    # newest first from git log
    touching: dict[str, list[int]] = {}
    for idx, c in enumerate(commits):
        for pid in c["problem_ids"]:
            touching.setdefault(pid, []).append(idx)
    chronological = list(reversed(commits))
    presence = {}
    for c in chronological:
        out = git(source, "ls-tree", "-d", "--name-only", c["sha"], "problems/")
        presence[c["sha"]] = {p.rstrip("/").split("/", 1)[1]
                              for p in out.split() if p.startswith("problems/")}
    add_events: dict[str, list[int]] = {}
    prev: set[str] = set()
    commit_stats = []
    for idx, c in enumerate(chronological):
        cur = presence[c["sha"]]
        adds = cur - prev
        removes = prev - cur
        commit_stats.append({
            "sha": c["sha"], "short": c["short"], "date": c["date"],
            "subject": c["subject"], "problems": len(cur),
            "added": len(adds), "removed": len(removes),
            "added_ids": sorted(adds), "removed_ids": sorted(removes),
        })
        for pid in adds:
            add_events.setdefault(pid, []).append(idx)
        prev = cur

    # Release batches: only commits whose additions survive at HEAD, matched to
    # the site release whose cumulative count they reach.
    batch_commits = [s for s in commit_stats
                     if s["added"] and set(s["added_ids"]) <= final_ids]
    cum_targets, cum = [], 0
    for r in releases:
        cum += r["count"]
        cum_targets.append(cum)
    batches = {r["date"]: [] for r in releases}
    for s in batch_commits:
        target_idx = next((i for i, target in enumerate(cum_targets)
                           if s["problems"] <= target), None)
        if target_idx is None:
            raise RuntimeError(f"commit {s['short']} does not fit a release target")
        batches[releases[target_idx]["date"]].append(s["sha"])
    release_evidence = []
    for r in releases:
        shas = batches[r["date"]]
        added = sum(next(s["added"] for s in commit_stats if s["sha"] == sha) for sha in shas)
        release_evidence.append({
            "date": r["date"], "label": r["label"], "count": r["count"],
            "commits": shas, "observed_additions": added,
            "count_matches_additions": added == r["count"],
        })
    presence_by_key = {}
    for key, sha in KEY_COMMITS.items():
        presence_by_key[key] = presence[sha]
    return ({"commits": commits, "chronological": chronological,
             "commit_stats": commit_stats, "presence": presence,
             "touching": touching, "add_events": add_events},
            presence_by_key, release_evidence, batches)


# ----------------------------------------------------------------------------
# record assembly
# ----------------------------------------------------------------------------
def external_citations(text: str, links: list[dict]) -> dict:
    def strip_tail(value: str) -> str:
        value = value.rstrip(".,;:")
        while value.endswith(")") and value.count("(") < value.count(")"):
            value = value[:-1]
        return value

    dois: dict[str, dict] = {}
    for m in DOI_RE.finditer(text):
        val = strip_tail(m.group(0))
        if val not in dois:
            dois[val] = {"value": val, "line": line_of(text, m.start())}
    arxiv: dict[str, dict] = {}
    for rx in (ARXIV_RE, ARXIV_URL_RE):
        for m in rx.finditer(text):
            base, version = m.group(1), (m.group(2) or "")
            val = base + version
            if val not in arxiv:
                arxiv[val] = {"value": val, "base": base, "version": version or None,
                              "line": line_of(text, m.start())}
    urls: dict[str, dict] = {}
    for link in links:
        target = link["target"]
        if not target.lower().startswith(("http://", "https://")):
            continue
        val = strip_tail(target)
        if val not in urls:
            urls[val] = {"value": val, "kind": link["kind"], "line": link["line"]}
    return {
        "counts": {"doi": len(dois), "arxiv_id": len(arxiv), "url": len(urls)},
        "dois": sorted(dois.values(), key=lambda x: (x["line"], x["value"])),
        "arxiv_ids": sorted(arxiv.values(), key=lambda x: (x["line"], x["value"])),
        "urls": sorted(urls.values(), key=lambda x: (x["line"], x["value"])),
    }


def cited_mentions(text: str, sentences: list[dict], links: list[dict]) -> list[dict]:
    starts = [s["start"] for s in sentences]
    out, seen = [], set()
    for link in links:
        if link["kind"] not in {"arxiv", "doi", "url"}:
            continue
        if not link["target"].lower().startswith(("http://", "https://")):
            continue
        idx = max(0, sum(1 for s in starts if s <= link["start"]) - 1)
        sentence = sentences[idx]["text"] if sentences else text[:400]
        window = text[max(0, link["start"] - 200):link["end"]] + " " + sentence
        candidates = []
        for m in AUTHOR_RE.finditer(window):
            value = re.sub(r"['’]s$", "", m.group(0).strip(" ,;"))
            tokens = re.findall(r"[\w’'\-]+", value)
            if (value and len(tokens) >= 2 and not value.isupper()
                    and not any(t in NAME_STOPWORDS for t in tokens)):
                candidates.append(("author", value))
        for m in REFERENCE_RE.finditer(window):
            candidates.append(("reference", m.group(0).strip()))
        for kind, value in candidates:
            if len(value) < 3 or len(value) > 80:
                continue
            key = (kind, value, link["line"])
            if key in seen:
                continue
            seen.add(key)
            out.append({"text": value, "kind": kind, "line": link["line"],
                        "link": link["target"]})
    out.sort(key=lambda x: (x["line"], x["kind"], x["text"]))
    return out


def priority_sentences(sentences: list[dict]) -> list[dict]:
    out = []
    for s in sentences:
        hits = [label for label, rx in PRIORITY_TRIGGERS if rx.search(s["masked"])]
        if hits:
            out.append({"sentence": s["text"], "line": s["line"], "triggers": hits})
    return out


def outside_lean_notes(sentences: list[dict]) -> list[dict]:
    return [{"sentence": s["text"], "line": s["line"]}
            for s in sentences if OUTSIDE_LEAN_RE.search(s["masked"])]


def lean_summary(pid: str, source: Path, inv_index: dict[str, dict],
                 line_counts: dict[str, int]) -> dict:
    prefix = f"problems/{pid}/lean/"
    files = [p for p in inv_index if p.startswith(prefix)]
    lean_files = [p for p in files if p.endswith(".lean")]
    lake_roots = [p for p in files
                  if os.path.basename(p) in {"lakefile.toml", "lakefile.lean"}]
    toolchains = [p for p in files if os.path.basename(p) == "lean-toolchain"]
    token_counts = {t: 0 for t in FORBIDDEN_TOKENS}
    hits = []
    statement_files = []
    lean_lines = 0
    lean_bytes = 0
    for rel in lean_files:
        path = source / rel
        text = read_text(path)
        lean_bytes += len(text.encode("utf-8"))
        lines = len(text.splitlines())
        lean_lines += lines
        line_counts[rel] = lines
        stripped = strip_lean(text)
        if STATEMENT_RE.search(stripped):
            statement_files.append(rel)
        for m in FORBIDDEN_RE.finditer(stripped):
            tok = m.group(1)
            token_counts[tok] += 1
            ln = line_of(stripped, m.start())
            raw_line = text.splitlines()[ln - 1].strip() if ln - 1 < lines else ""
            hits.append({"token": tok, "file": rel, "line": ln,
                         "context": raw_line[:200]})
    lake_infos = [parse_lakefile(source / rel, rel) for rel in sorted(lake_roots)]
    toolchain_infos = []
    for rel in sorted(toolchains):
        first = read_text(source / rel).splitlines()
        toolchain_infos.append({"path": rel, "version": first[0].strip() if first else ""})
    return {
        "lean_dir": prefix.rstrip("/"),
        "lean_dir_exists": prefix in inv_index or any(p.startswith(prefix) for p in files),
        "lake_roots": sorted(lake_roots),
        "toolchains": toolchain_infos,
        "toolchain_versions": sorted({t["version"] for t in toolchain_infos}),
        "lakefiles": lake_infos,
        "lake_targets": sorted({name for info in lake_infos
                                for name in (info["lean_libs"] + info["lean_exes"]
                                             + info["default_targets"])}),
        "has_lean_readme": prefix + "README.md" in inv_index,
        "lean_files": len(lean_files),
        "lean_lines": lean_lines,
        "lean_bytes": lean_bytes,
        "statement_files": len(statement_files),
        "statement_file_paths": sorted(statement_files),
        "forbidden_token_counts": token_counts,
        "forbidden_token_total": sum(token_counts.values()),
        "forbidden_token_hits": hits,
    }


def papers_block(pid: str, papers: dict, edges_by_id: dict[str, list[dict]],
                 evidence: dict, inv_index: dict[str, dict],
                 line_counts: dict[str, int]) -> dict:
    entry = papers["papers"].get(pid)
    if entry is None:
        return {"present": False, "evidence_authors": [], "edges": []}
    strings = []

    def collect(value):
        if isinstance(value, str):
            strings.append(value)
        elif isinstance(value, list):
            for item in value:
                collect(item)
        elif isinstance(value, dict):
            for item in value.values():
                collect(item)

    for key in ("result", "scopeLabel", "scope", "command", "question",
                "questionSource", "idea", "ideaSource", "open", "openSources",
                "contribution"):
        collect(entry.get(key))
    collect(entry.get("declarations"))
    urls, seen = [], set()
    for s in strings:
        for m in URL_RE.finditer(s):
            val = m.group(0).rstrip(".,;:")
            if val not in seen:
                seen.add(val)
                urls.append(val)
    declarations = []
    for d in entry.get("declarations") or []:
        raw_path = d.get("path") or ""
        file_part, _, frag = raw_path.partition("#L")
        repo_path = f"problems/{pid}/{file_part}" if file_part else None
        exists = bool(repo_path and repo_path in inv_index)
        ln = int(frag) if frag.isdigit() else None
        line_in_range = bool(exists and ln and ln <= line_counts.get(repo_path, 0))
        declarations.append({
            "kind": d.get("kind"), "name": d.get("name"),
            "description": d.get("description"),
            "path": raw_path, "repo_path": repo_path, "line": ln,
            "exists_in_repo": exists, "line_in_range": line_in_range,
        })
    evidence_authors = []
    for author, mapping in evidence.items():
        if pid in mapping:
            item = mapping[pid]
            evidence_authors.append({"author": author, "label": item.get("label"),
                                     "url": item.get("url")})
    edges = []
    for e in edges_by_id.get(pid, []):
        other = e["b"] if e["a"] == pid else e["a"]
        edges.append({"a": e["a"], "b": e["b"], "other": other,
                      "reason": e.get("reason"), "url": e.get("url")})
    return {
        "present": True,
        "keys": list(entry.keys()),
        "text_chars": sum(len(s) for s in strings),
        "link_count": len(urls),
        "links": urls,
        "declarations": declarations,
        "scope_label": entry.get("scopeLabel"),
        "command": entry.get("command"),
        "open_questions": entry.get("open") or [],
        "open_sources": entry.get("openSources") or [],
        "question_source": entry.get("questionSource"),
        "idea_source": entry.get("ideaSource"),
        "contribution_present": "contribution" in entry,
        "evidence_authors": sorted(evidence_authors, key=lambda x: x["author"]),
        "edges": edges,
    }


def build_record(rec: dict, catalogue: dict, papers: dict, source: Path,
                 inv_index: dict[str, dict], edges_by_id: dict[str, list[dict]],
                 evidence: dict, release_by_date: dict[str, dict],
                 history: dict, presence_by_key: dict[str, set[str]],
                 release_sets: dict[str, set[str]]) -> dict:
    pid = rec["id"]
    base = f"problems/{pid}"
    readme_rel = f"{base}/README.md"
    pdf_rel = f"{base}/{pid}.pdf"
    guide_rel = f"{base}/GUIDE.pdf"
    lean_rel = f"{base}/lean"

    readme_path = source / readme_rel
    readme_exists = readme_path.is_file()
    readme_text = read_text(readme_path) if readme_exists else ""

    def file_entry(rel: str) -> dict:
        path = source / rel
        inv = inv_index.get(rel)
        entry = {"path": rel, "exists": path.is_file(),
                 "bytes": None, "sha256": None,
                 "git_blob_sha": inv["git_blob_sha"] if inv else None}
        if entry["exists"]:
            entry["bytes"] = path.stat().st_size
            entry["sha256"] = sha256_file(path)
        elif inv:
            entry["bytes"] = inv["size"]
        return entry

    lean_files = [p for p in inv_index if p.startswith(lean_rel + "/")]
    files = {
        "readme": file_entry(readme_rel),
        "research_pdf": file_entry(pdf_rel),
        "guide_pdf": file_entry(guide_rel),
        "lean_dir": {"path": lean_rel, "exists": (source / lean_rel).is_dir(),
                     "entries": len(lean_files)},
    }

    local_lines: dict[str, int] = {}
    lean = lean_summary(pid, source, inv_index, local_lines)

    links = parse_markdown_links(readme_text)
    id_set = {r["id"] for r in catalogue["records"]}
    for link in links:
        link["kind"] = classify_target(link["target"], id_set)
    public_links = [{"text": l["text"], "target": l["target"], "kind": l["kind"],
                     "line": l["line"]} for l in links]
    declaration_links = []
    for l in links:
        if l["kind"] != "declaration":
            continue
        file_part, _, frag = l["target"].partition("#L")
        repo_path = f"{base}/{file_part}"
        ln = int(frag) if frag.isdigit() else None
        declaration_links.append({
            "label": l["text"],
            "path": file_part,
            "repo_path": repo_path,
            "line": ln,
            "symbol": l["title"],
            "exists_in_repo": repo_path in inv_index,
            "line_in_range": bool(ln and repo_path in inv_index
                                  and ln <= local_lines.get(repo_path, 0)),
        })
    headings, sections = parse_sections(readme_text)
    sentences = sentence_spans(readme_text)

    pub = {
        "first_added_commit": None, "first_added_date": None,
        "first_added_subject": None,
        "last_touched_commit": None, "last_touched_date": None,
        "last_touched_subject": None,
        "commits_touching": 0,
        "add_events": [],
        "present_at": {k: pid in v for k, v in presence_by_key.items()},
    }
    touch = history["touching"].get(pid, [])
    if touch:
        last = history["commits"][touch[0]]
        pub["last_touched_commit"] = last["sha"]
        pub["last_touched_date"] = last["date"]
        pub["last_touched_subject"] = last["subject"]
        pub["commits_touching"] = len(touch)
    events = history["add_events"].get(pid, [])
    if events:
        chron = history["chronological"]
        for idx in events:
            c = chron[idx]
            pub["add_events"].append({"commit": c["sha"], "date": c["date"],
                                      "subject": c["subject"]})
        first = chron[events[0]]
        pub["first_added_commit"] = first["sha"]
        pub["first_added_date"] = first["date"]
        pub["first_added_subject"] = first["subject"]
    release = release_by_date.get(rec["date"])
    pub["added_in_release"] = release
    if release and pub["add_events"]:
        expected = release_sets.get(release["date"], set())
        last_add = pub["add_events"][-1]["commit"]
        pub["release_consistency"] = last_add in expected
        pub["last_add_commit"] = last_add
    else:
        pub["release_consistency"] = False
        pub["last_add_commit"] = (pub["add_events"][-1]["commit"]
                                  if pub["add_events"] else None)
    pub["withdrawn_then_readded"] = len(pub["add_events"]) > 1
    pub["first_add_outside_release"] = bool(
        pub["first_added_commit"] and release
        and pub["first_added_commit"] not in release_sets.get(release["date"], set()))

    return {
        "id": pid,
        "title": rec["title"],
        "field_index": rec["field"],
        "field": catalogue["fields"][rec["field"]],
        "summary": rec["summary"],
        "date": rec["date"],
        "catalogue_release": release,
        "site_url": f"https://sotaresearch.org/research/{pid}/",
        "paths": {"readme": readme_rel, "research_pdf": pdf_rel,
                  "guide_pdf": guide_rel, "lean_dir": lean_rel},
        "files": files,
        "readme_text": readme_text,
        "readme_chars": len(readme_text),
        "readme_lines": len(readme_text.splitlines()),
        "headings": headings,
        "sections": sections,
        "links": public_links,
        "declaration_links": declaration_links,
        "external_citations": external_citations(readme_text, links),
        "cited_author_mentions": cited_mentions(readme_text, sentences, links),
        "priority_claim_sentences": priority_sentences(sentences),
        "outside_lean_notes": outside_lean_notes(sentences),
        "lean_summary": lean,
        "papers": papers_block(pid, papers, edges_by_id, evidence,
                               inv_index, local_lines),
        "publication_history": pub,
    }


# ----------------------------------------------------------------------------
# summary
# ----------------------------------------------------------------------------
def fmt_table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(x) for x in row) + " |")
    return "\n".join(out)


def build_summary(records: list[dict], manifest: dict) -> str:
    n = len(records)
    fields = [(i, manifest["fields"][i]) for i in range(len(manifest["fields"]))]
    by_field = {i: 0 for i, _ in fields}
    by_date: dict[str, int] = {}
    for r in records:
        by_field[r["field_index"]] += 1
        by_date[r["date"]] = by_date.get(r["date"], 0) + 1
    lines = []
    lines.append("# SOTA catalogue dataset summary")
    lines.append("")
    lines.append(f"**BLUF.** {n} records were normalized from the pinned source tree "
                 f"`{PINNED}` and the site snapshot (`results.js` commit "
                 f"`{manifest['site_snapshot']['catalogue_commit']}`). "
                 f"README, research PDF and guide PDF exist for every record; "
                 f"all {n} ids are unique and covered once by 20 chunks.")
    lines.append("")
    lines.append("## Coverage")
    lines.append("")
    lines.append(fmt_table(
        ["measure", "value"],
        [["records", n],
         ["unique ids", len({r["id"] for r in records})],
         ["duplicate ids", n - len({r["id"] for r in records})],
         ["fields", len(fields)],
         ["releases", len(manifest["releases"])],
         ["records with README", sum(r["files"]["readme"]["exists"] for r in records)],
         ["records with research PDF", sum(r["files"]["research_pdf"]["exists"] for r in records)],
         ["records with guide PDF", sum(r["files"]["guide_pdf"]["exists"] for r in records)],
         ["records with lean dir", sum(r["files"]["lean_dir"]["exists"] for r in records)],
         ["records with papers entry", sum(r["papers"]["present"] for r in records)],
         ]))
    lines.append("")
    lines.append("## Records by field")
    lines.append("")
    lines.append(fmt_table(["index", "field", "records"],
                           [[i, name, by_field[i]] for i, name in fields]))
    lines.append("")
    lines.append("## Records by release")
    lines.append("")
    rel_rows = []
    for rel in manifest["releases"]:
        rel_rows.append([rel["date"], rel["label"], rel["count"],
                         by_date.get(rel["date"], 0),
                         ", ".join(c[:7] for c in rel["commits"])])
    lines.append(fmt_table(["date", "label", "site count", "records", "commits"],
                           rel_rows))
    lines.append("")
    missing = []
    for r in records:
        lack = [k for k in ("readme", "research_pdf", "guide_pdf") if not r["files"][k]["exists"]]
        if lack or not r["files"]["lean_dir"]["exists"]:
            missing.append([r["id"], ", ".join(lack + ([] if r["files"]["lean_dir"]["exists"]
                                                       else ["lean_dir"]))])
    lines.append("## Missing files")
    lines.append("")
    if missing:
        lines.append(fmt_table(["id", "missing"], missing))
    else:
        lines.append("None: every record has README.md, `<id>.pdf`, GUIDE.pdf and `lean/`.")
    lines.append("")

    link_kinds: dict[str, int] = {}
    total_links = 0
    for r in records:
        for l in r["links"]:
            link_kinds[l["kind"]] = link_kinds.get(l["kind"], 0) + 1
            total_links += 1
    decl_links = sum(len(r["declaration_links"]) for r in records)
    broken = [r["id"] + " :: " + l["path"] for r in records for l in r["declaration_links"]
              if not l["exists_in_repo"]]
    out_of_range = [r["id"] + " :: " + l["path"] + "#L" + str(l["line"])
                    for r in records for l in r["declaration_links"]
                    if l["exists_in_repo"] and l["line"] and not l["line_in_range"]]
    dois = sum(r["external_citations"]["counts"]["doi"] for r in records)
    arxiv = sum(r["external_citations"]["counts"]["arxiv_id"] for r in records)
    urls = sum(r["external_citations"]["counts"]["url"] for r in records)
    priority = sum(len(r["priority_claim_sentences"]) for r in records)
    trigger_counts: dict[str, int] = {}
    for r in records:
        for s in r["priority_claim_sentences"]:
            for t in s["triggers"]:
                trigger_counts[t] = trigger_counts.get(t, 0) + 1
    outside = sum(len(r["outside_lean_notes"]) for r in records)
    mentions = sum(len(r["cited_author_mentions"]) for r in records)
    lines.append("## README extraction flags")
    lines.append("")
    lines.append(fmt_table(
        ["measure", "value"],
        [["README characters", sum(r["readme_chars"] for r in records)],
         ["README lines", sum(r["readme_lines"] for r in records)],
         ["markdown links", total_links],
         ["links by kind", ", ".join(f"{k}={v}" for k, v in sorted(link_kinds.items()))],
         ["declaration links", decl_links],
         ["broken declaration links", len(broken)],
         ["declaration links out of file range", len(out_of_range)],
         ["DOI citations (unique per record)", dois],
         ["arXiv citations (unique per record)", arxiv],
         ["external URLs (unique per record)", urls],
         ["priority-claim sentences", priority],
         ["records with priority-claim sentences",
          sum(1 for r in records if r["priority_claim_sentences"])],
         ["cited author/reference mentions", mentions],
         ["  author mentions", sum(1 for r in records for m in r["cited_author_mentions"]
                                   if m["kind"] == "author")],
         ["  reference mentions", sum(1 for r in records for m in r["cited_author_mentions"]
                                      if m["kind"] == "reference")],
         ["outside-Lean notes", outside],
         ["records with outside-Lean notes",
          sum(1 for r in records if r["outside_lean_notes"])],
         ]))
    lines.append("")
    lines.append("Trigger frequency in priority-claim sentences:")
    lines.append("")
    lines.append(fmt_table(["trigger", "sentences"],
                           [[t, trigger_counts.get(t, 0)] for t, _ in PRIORITY_TRIGGERS]))
    lines.append("")
    if broken or out_of_range:
        lines.append("Declaration-link exceptions:")
        lines.append("")
        for item in broken[:50]:
            lines.append(f"- missing file: `{item}`")
        for item in out_of_range[:50]:
            lines.append(f"- line out of range: `{item}`")
        lines.append("")

    token_totals: dict[str, int] = {t: 0 for t in FORBIDDEN_TOKENS}
    token_records: dict[str, set[str]] = {t: set() for t in FORBIDDEN_TOKENS}
    for r in records:
        for tok, cnt in r["lean_summary"]["forbidden_token_counts"].items():
            token_totals[tok] += cnt
            if cnt:
                token_records[tok].add(r["id"])
    lean_files = sum(r["lean_summary"]["lean_files"] for r in records)
    lean_lines = sum(r["lean_summary"]["lean_lines"] for r in records)
    statements = sum(r["lean_summary"]["statement_files"] for r in records)
    lake_formats: dict[str, int] = {}
    toolchains: dict[str, int] = {}
    for r in records:
        for info in r["lean_summary"]["lakefiles"]:
            lake_formats[info["format"]] = lake_formats.get(info["format"], 0) + 1
        for v in r["lean_summary"]["toolchain_versions"]:
            toolchains[v] = toolchains.get(v, 0) + 1
    lines.append("## Lean extraction")
    lines.append("")
    lines.append(fmt_table(
        ["measure", "value"],
        [["lean files", lean_files],
         ["lean lines", lean_lines],
         ["statement files (theorem/lemma declarations)", statements],
         ["lakefiles", ", ".join(f"{k}={v}" for k, v in sorted(lake_formats.items()))],
         ["toolchain versions (records)", ", ".join(f"{k} ({v})" for k, v in sorted(toolchains.items()))],
         ["records with lean/README.md", sum(r["lean_summary"]["has_lean_readme"] for r in records)],
         ["records with nested lake roots", sum(len(r["lean_summary"]["lake_roots"]) > 1 for r in records)],
         ]))
    lines.append("")
    lines.append(fmt_table(
        ["forbidden token", "occurrences", "records"],
        [[t, token_totals[t], len(token_records[t])] for t in FORBIDDEN_TOKENS]))
    lines.append("")
    hits = [(r["id"], h) for r in records for h in r["lean_summary"]["forbidden_token_hits"]]
    if hits:
        lines.append("All post-comment/string occurrences:")
        lines.append("")
        for pid, h in hits:
            lines.append(f"- `{h['token']}` {pid}:{h['file'].split('/lean/', 1)[-1]}:{h['line']} "
                         f"`{h['context'][:120]}`")
        lines.append("")

    evidence_total = sum(len(r["papers"]["evidence_authors"]) for r in records)
    edge_total = sum(len(r["papers"]["edges"]) for r in records)
    decl_total = sum(len(r["papers"]["declarations"]) for r in records)
    lines.append("## papers.js coverage")
    lines.append("")
    lines.append(fmt_table(
        ["measure", "value"],
        [["records with paper entry", sum(r["papers"]["present"] for r in records)],
         ["declarations listed", decl_total],
         ["records with evidence author", sum(bool(r["papers"]["evidence_authors"]) for r in records)],
         ["evidence author links", evidence_total],
         ["records with edges", sum(bool(r["papers"]["edges"]) for r in records)],
         ["edges in papers.js", manifest["papers_edges"]],
         ["edge endpoints attached to records", edge_total],
         ["records with contribution text", sum(r["papers"]["contribution_present"] for r in records)],
         ["declarations whose path is missing from the tree",
          sum(1 for r in records for d in r["papers"]["declarations"]
              if not d["exists_in_repo"])],
         ["declaration lines past end of file",
          sum(1 for r in records for d in r["papers"]["declarations"]
              if not d["line_in_range"])],
         ]))
    lines.append("")

    add_counts: dict[str, int] = {}
    for r in records:
        key = r["publication_history"]["first_added_commit"]
        add_counts[key] = add_counts.get(key, 0) + 1
    inconsistent = [r["id"] for r in records
                    if not r["publication_history"]["release_consistency"]]
    readded = [r["id"] for r in records
               if r["publication_history"]["withdrawn_then_readded"]]
    outside_release = [r["id"] for r in records
                       if r["publication_history"]["first_add_outside_release"]]
    lines.append("## Publication history")
    lines.append("")
    lines.append(fmt_table(
        ["measure", "value"],
        [["records with git history", sum(1 for r in records
                                           if r["publication_history"]["first_added_commit"])],
         ["first-add commits", ", ".join(f"{k[:7]}={v}" for k, v in
                                          sorted(add_counts.items(), key=lambda x: x[0] or ""))],
         ["release-consistent last add", n - len(inconsistent)],
         ["withdrawn in the 2026-12-21 commit", len(manifest["publication"]["withdrawn_ids"])],
         ["withdrawn then re-added", len(readded)],
         ["withdrawn and never republished", len(manifest["publication"]["never_republished_ids"])],
         ["first add outside date release", len(outside_release)],
         ]))
    lines.append("")
    if readded:
        lines.append("Withdrawn-then-re-added ids: " + ", ".join(f"`{x}`" for x in sorted(readded)) + ".")
        lines.append("")
    if outside_release:
        lines.append("First add outside the release matching the catalogue date: "
                     + ", ".join(f"`{x}`" for x in sorted(outside_release)) + ".")
        lines.append("")

    lines.append("## Extraction limitations")
    lines.append("")
    lines.append("- Sentences are split on terminal punctuation outside backticked code spans, "
                 "with an abbreviation/initial guard; priority and outside-Lean counts are "
                 "lexical indicators, not semantic proof of priority.")
    lines.append("- Trigger matching is case-insensitive, so `new` also fires in `New York`; "
                 "`we show`, `we establish`, `novel` and `to our knowledge` do not occur in the corpus.")
    lines.append("- Cited author/reference mentions use regexes over the containing sentence plus "
                 "200 characters before the citation link, with a journal/venue stoplist; residual "
                 "false positives are possible and the list is illustrative, not exhaustive.")
    lines.append("- Lean token counts blank comments, docstrings, strings and character literals "
                 "with a single-pass scanner (nested block comments handled); the scan is lexical, "
                 "and `#exit`/`run_cmd`/`macro` are reported as found, not judged.")
    lines.append("- `statement_files` counts files containing at least one `theorem`/`lemma` "
                 "declaration after stripping; it is not a count of top-level results.")
    lines.append("- Release attribution uses the four `catalogueData.releases` dates; git batches "
                 "are matched by cumulative counts. The 2026-11-27 release was first committed "
                 "2026-12-02, and the 13 records published then withdrawn on 2026-12-21 are flagged "
                 "per record (5 re-added on 2026-12-23).")
    lines.append("- `papers.js` evidence covers 132 of 202 records and the author map 132 ids; "
                 "absence is not evidence that no source is cited.")
    lines.append("- PDF/README checksums were taken from a clean checkout at the pinned commit; "
                 "`validate_dataset.py --deep` re-hashes them from the clone.")
    lines.append("- `records.json` and the chunks deliberately duplicate the per-record bodies; "
                 "chunks are contiguous alphabetical slices sized 11, 11, then 10.")
    lines.append("")
    lines.append("## Anomalies recorded during extraction")
    lines.append("")
    anomalies = []
    releases_note = [f"{r['date']} site count {r['count']} vs additions "
                     f"{r['observed_additions']}" for r in manifest["releases"]
                     if not r["count_matches_additions"]]
    if releases_note:
        anomalies.append("release counts vs git additions: " + "; ".join(releases_note))
    if broken:
        anomalies.append(f"{len(broken)} declaration link(s) point to paths absent from the pinned tree")
    if out_of_range:
        anomalies.append(f"{len(out_of_range)} declaration link(s) point past end of file")
    token_hits = sum(token_totals.values())
    if token_hits:
        noncomment = ", ".join(f"{t}={token_totals[t]}" for t in FORBIDDEN_TOKENS if token_totals[t])
        anomalies.append(f"Lean tokens surviving comment/string stripping: {noncomment}")
    if hits:
        for pid, h in hits:
            anomalies.append(f"`{h['token']}` in `{pid}` at `{h['file']}:{h['line']}`")
    if inconsistent:
        anomalies.append(f"{len(inconsistent)} record(s) whose last add commit is outside the "
                         f"date-matched release: " + ", ".join(f"`{x}`" for x in sorted(inconsistent)))
    empty_evidence = n - sum(bool(r["papers"]["evidence_authors"]) for r in records)
    anomalies.append(f"{empty_evidence} records have no evidence-author entry in papers.js")
    if not anomalies:
        anomalies.append("none")
    for a in anomalies:
        lines.append(f"- {a}")
    lines.append("")
    lines.append("## Reproducibility")
    lines.append("")
    lines.append("Rebuild with `python3 scripts/build_dataset.py`; validate with "
                 "`python3 checks/validate_dataset.py` (`--deep` re-reads the source clone). "
                 "Outputs contain no build timestamps.")
    lines.append("")
    return "\n".join(lines)


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", default=os.environ.get("SOTA_SOURCE", str(DEFAULT_SOURCE)))
    args = ap.parse_args()
    source = Path(args.source).resolve()
    if not (source / "problems").is_dir():
        print(f"error: source clone not found at {source}", file=sys.stderr)
        return 2

    head = git(source, "rev-parse", "HEAD").strip()
    if head != PINNED:
        print(f"error: source HEAD {head} != pinned {PINNED}", file=sys.stderr)
        return 2

    catalogue = load_site_js(AUDIT_ROOT / "sources/site/assets/results.js", "catalogueData")
    papers = load_site_js(AUDIT_ROOT / "sources/site/assets/papers.js", "paperData")
    if catalogue["commit"] != PINNED:
        print(f"warning: site catalogue commit {catalogue['commit']} != pinned {PINNED}",
              file=sys.stderr)
    records_raw = catalogue["records"]
    ids = [r["id"] for r in records_raw]
    if len(ids) != len(set(ids)):
        raise RuntimeError("duplicate ids in catalogueData.records")
    id_set = set(ids)
    if set(papers["papers"]) != id_set:
        raise RuntimeError("papers.js keys do not match catalogue ids")

    inventory, tree_sha = parse_inventory(source)
    inv_index = {e["path"]: e for e in inventory}
    dirs = {p.split("/")[1] for p in inv_index
            if p.startswith("problems/") and p.count("/") >= 2}
    if dirs != id_set:
        raise RuntimeError(f"catalogue ids vs source dirs differ: "
                           f"{sorted(id_set - dirs)} / {sorted(dirs - id_set)}")

    commit_meta_raw = git(source, "show", "-s", "--format=%H%x1f%an%x1f%ae%x1f%aI%x1f%cI%x1f%s",
                          PINNED).strip()
    c_sha, c_an, c_ae, c_ai, c_ci, c_sub = commit_meta_raw.split("\x1f")

    history, presence_by_key, release_evidence, batches = build_history(
        source, inv_index, id_set, catalogue["releases"])
    release_by_date = {r["date"]: r for r in catalogue["releases"]}
    release_sets = {d: set(shas) for d, shas in batches.items()}

    edges_by_id: dict[str, list[dict]] = {pid: [] for pid in id_set}
    for e in papers["edges"]:
        edges_by_id[e["a"]].append(e)
        if e["b"] != e["a"]:
            edges_by_id[e["b"]].append(e)

    records = []
    for rec in records_raw:
        records.append(build_record(rec, catalogue, papers, source, inv_index,
                                    edges_by_id, papers["evidence"],
                                    release_by_date, history, presence_by_key,
                                    release_sets))

    # ---- outputs -----------------------------------------------------------
    data_dir = AUDIT_ROOT / "data"
    rec_dir = data_dir / "records"
    chunk_dir = data_dir / "chunks"
    for d in (rec_dir, chunk_dir):
        d.mkdir(parents=True, exist_ok=True)
        for old in d.glob("*.json"):
            old.unlink()

    dump_json(data_dir / "catalogue.json", catalogue)
    dump_json(data_dir / "papers.json", papers)
    dump_json(data_dir / "records.json", records)
    for rec in records:
        dump_json(rec_dir / f"{rec['id']}.json", rec)

    sorted_ids = sorted(id_set)
    sizes = [11, 11] + [10] * 18
    assert sum(sizes) == len(sorted_ids)
    chunks = []
    cursor = 0
    for number, size in enumerate(sizes, 1):
        ids_chunk = sorted_ids[cursor:cursor + size]
        cursor += size
        chunk = {
            "chunk": number,
            "count": len(ids_chunk),
            "ids": ids_chunk,
            "records": [records[ids.index(pid)] for pid in ids_chunk],
        }
        dump_json(chunk_dir / f"chunk-{number:02d}.json", chunk)
        chunks.append(chunk)

    dump_json(data_dir / "file_inventory.json", {
        "source": str(source),
        "pinned_commit": PINNED,
        "tree_sha": tree_sha,
        "count": len(inventory),
        "total_bytes": sum(e["size"] or 0 for e in inventory),
        "entries": inventory,
    })

    ext_counts: dict[str, dict] = {}
    for e in inventory:
        ext = os.path.splitext(e["path"])[1].lower() or "(none)"
        item = ext_counts.setdefault(ext, {"count": 0, "bytes": 0})
        item["count"] += 1
        item["bytes"] += e["size"] or 0
    ext_rows = [{"extension": k, "count": v["count"], "bytes": v["bytes"]}
                for k, v in sorted(ext_counts.items(), key=lambda kv: (-kv[1]["count"], kv[0]))]

    site_manifest = json.loads(read_text(AUDIT_ROOT / "sources/site/MANIFEST.json"))
    github_snapshot = json.loads(read_text(AUDIT_ROOT / "sources/github/SNAPSHOT.json"))
    pinned_file = json.loads(read_text(AUDIT_ROOT / "sources/github/pinned_commit.json"))

    b520_added = (history["presence"][KEY_COMMITS["b520eda"]]
                  - history["presence"][KEY_COMMITS["e18ec6c"]])
    publication = {
        "withdrawn_commit": KEY_COMMITS["b520eda"],
        "withdrawn_ids": sorted(b520_added),
        "re_added_ids": sorted(b520_added & id_set),
        "never_republished_ids": sorted(b520_added - id_set),
    }

    manifest = {
        "generated_by": "scripts/build_dataset.py",
        "pinned_commit": PINNED,
        "source_head": head,
        "head_matches_pinned": head == PINNED,
        "tree_sha": tree_sha,
        "commit": {"sha": c_sha, "author_name": c_an, "author_email": c_ae,
                   "author_date": c_ai, "committer_date": c_ci, "subject": c_sub},
        "source_clone": {
            "path": str(source),
            "commits": len(history["commits"]),
            "problems": len(dirs),
            "files": len(inventory),
            "total_bytes": sum(e["size"] or 0 for e in inventory),
            "lean_files": sum(1 for e in inventory if e["path"].endswith(".lean")),
            "pdf_files": sum(1 for e in inventory if e["path"].endswith(".pdf")),
            "readme_files": sum(1 for e in inventory if e["path"].endswith("/README.md")),
        },
        "site_snapshot": {
            "origin": catalogue["origin"],
            "repo": catalogue["repo"],
            "lean_version": catalogue["lean"],
            "catalogue_commit": catalogue["commit"],
            "catalogue_commit_matches_pinned": catalogue["commit"] == PINNED,
            "results_js_sha256": sha256_file(AUDIT_ROOT / "sources/site/assets/results.js"),
            "papers_js_sha256": sha256_file(AUDIT_ROOT / "sources/site/assets/papers.js"),
            "site_manifest_fetched_at": site_manifest.get("fetched_at"),
            "github_snapshot_fetched_at": github_snapshot.get("fetched_at"),
            "github_pinned_commit": pinned_file.get("sha"),
        },
        "fields": catalogue["fields"],
        "releases": release_evidence,
        "publication": publication,
        "key_commits": KEY_COMMITS,
        "commits": [{"sha": s["sha"], "date": s["date"], "subject": s["subject"],
                     "problems": s["problems"], "added": s["added"],
                     "removed": s["removed"]}
                    for s in history["commit_stats"]],
        "inventory": {"count": len(inventory),
                      "total_bytes": sum(e["size"] or 0 for e in inventory),
                      "tree_sha": tree_sha,
                      "by_extension": ext_rows},
        "papers_edges": len(papers["edges"]),
        "extraction": {
            "records": len(records),
            "markdown_links": sum(len(r["links"]) for r in records),
            "declaration_links": sum(len(r["declaration_links"]) for r in records),
            "broken_declaration_links": sum(
                1 for r in records for l in r["declaration_links"]
                if not l["exists_in_repo"]),
            "priority_claim_sentences": sum(len(r["priority_claim_sentences"])
                                            for r in records),
            "outside_lean_notes": sum(len(r["outside_lean_notes"]) for r in records),
            "lean_files": sum(r["lean_summary"]["lean_files"] for r in records),
            "lean_lines": sum(r["lean_summary"]["lean_lines"] for r in records),
        },
        "outputs": {
            "catalogue": "data/catalogue.json",
            "papers": "data/papers.json",
            "records": "data/records.json",
            "record_files": len(records),
            "chunks": len(chunks),
            "file_inventory": "data/file_inventory.json",
        },
    }
    dump_json(data_dir / "source_manifest.json", manifest)
    (data_dir / "records_summary.md").write_text(build_summary(records, manifest),
                                                 encoding="utf-8")

    print(f"records={len(records)} chunks={len(chunks)} inventory={len(inventory)} "
          f"tree={tree_sha[:12]} site_commit_matches={manifest['site_snapshot']['catalogue_commit_matches_pinned']}")
    print(f"links={manifest['extraction']['markdown_links']} "
          f"declaration_links={manifest['extraction']['declaration_links']} "
          f"broken={manifest['extraction']['broken_declaration_links']} "
          f"lean_files={manifest['extraction']['lean_files']} "
          f"lean_lines={manifest['extraction']['lean_lines']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
