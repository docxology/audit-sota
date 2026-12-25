#!/usr/bin/env python3
"""Static audit of the SOTA Research Lean catalogue.

Read-only audit of the pinned source tree and the GitHub Actions evidence
snapshot.  Writes data/lean_static_audit.json.  No Lean toolchain is installed
or invoked; this is a source/metadata audit, not a kernel re-check.

Usage:
    python3 scripts/audit_lean.py
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import tomllib
except Exception:  # pragma: no cover
    tomllib = None

PINNED = "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"
EXPECTED_TOOLCHAIN = "leanprover/lean4:v4.33.1"
EXPECTED_MATHLIB_REV = "0df444a360eaa60ab8c11dca51a86af692955474"
SOURCE = Path("/Volumes/GitVault/Local/tmp/sota-source")
AUDIT = Path("/Volumes/GitVault/Username/docxology/Private/audit-sota")

ANSI = re.compile(r"\x1b\[[0-9;]*m")


# ---------------------------------------------------------------------------
# Lean lexical helper: blank comments and string/char literals while keeping
# newlines (and therefore line numbers) intact.  Best effort: Lean string
# interpolation is treated as a string; raw hits are always reported too.
# ---------------------------------------------------------------------------

def strip_lean(text: str) -> str:
    out: list[str] = []
    i = 0
    n = len(text)
    state = "code"
    depth = 0
    while i < n:
        c = text[i]
        if state == "code":
            if c == "-" and i + 1 < n and text[i + 1] == "-":
                state = "line"
                out.append(" ")
                i += 1
                continue
            if c == "/" and i + 1 < n and text[i + 1] == "-":
                state = "block"
                depth = 1
                out.append(" ")
                i += 1
                continue
            if c == '"':
                state = "string"
                out.append(" ")
                i += 1
                continue
            if c == "'":
                # A prime on an identifier is not a char literal.
                j = i + 1
                ok = False
                while j < n and j < i + 8:
                    if text[j] == "\\":
                        j += 2
                        continue
                    if text[j] == "'":
                        ok = True
                        break
                    if text[j] == "\n":
                        break
                    j += 1
                if ok:
                    state = "char"
                    out.append(" ")
                    i += 1
                    continue
            out.append(c)
            i += 1
        elif state == "line":
            if c == "\n":
                state = "code"
                out.append("\n")
            else:
                out.append(" ")
            i += 1
        elif state == "block":
            if c == "/" and i + 1 < n and text[i + 1] == "-":
                depth += 1
                out.append("  ")
                i += 2
                continue
            if c == "-" and i + 1 < n and text[i + 1] == "/":
                depth -= 1
                out.append("  ")
                i += 2
                if depth == 0:
                    state = "code"
                continue
            out.append("\n" if c == "\n" else " ")
            i += 1
        else:  # string or char
            if c == "\\":
                out.append(" ")
                if i + 1 < n:
                    out.append("\n" if text[i + 1] == "\n" else " ")
                i += 2
                continue
            if (state == "string" and c == '"') or (state == "char" and c == "'"):
                state = "code"
                out.append(" ")
                i += 1
                continue
            out.append("\n" if c == "\n" else " ")
            i += 1
    return "".join(out)


# ---------------------------------------------------------------------------
# Static patterns.  "code" hits are hits after strip_lean; "raw" hits are the
# naive regex count over the unmodified file.  Both are reported because the
# gap between them is itself a finding.
# ---------------------------------------------------------------------------

DECL_MODS = r"(?:(?:private|protected|noncomputable|partial|unsafe|scoped)\s+)*"
ATTRS = r"(?:@\[[^\]]*\]\s*)*"
NAME = r"([^\s:{(]+)"

PATTERNS: dict[str, dict] = {
    "sorry": dict(re=r"\bsorry\b", risk="critical", desc="proof placeholder"),
    "admit": dict(re=r"\badmit\b", risk="critical", desc="proof placeholder alias"),
    "axiom_any": dict(re=r"\baxiom\b", risk="high", desc="axiom token anywhere"),
    "axiom_decl": dict(re=rf"(?m)^\s*{ATTRS}{DECL_MODS}axiom\s+{NAME}", risk="critical", desc="axiom declaration"),
    "constant_any": dict(re=r"\bconstant\b", risk="medium", desc="constant token anywhere"),
    "constant_decl": dict(re=rf"(?m)^\s*{ATTRS}{DECL_MODS}constant\s+{NAME}", risk="critical", desc="constant declaration"),
    "opaque_decl": dict(re=rf"(?m)^\s*{ATTRS}{DECL_MODS}opaque\s+{NAME}", risk="high", desc="opaque declaration"),
    "unsafe": dict(re=r"\bunsafe\b", risk="critical", desc="unsafe definition/command"),
    "implemented_by": dict(re=r"\bimplemented_by\b", risk="critical", desc="runtime replacement"),
    "extern_attr": dict(re=r"@\[\s*extern\b", risk="critical", desc="external implementation attribute"),
    "native_decide": dict(re=r"\bnative_decide\b", risk="critical", desc="compiler-trusted decision"),
    "bv_decide": dict(re=r"\bbv_decide\b", risk="high", desc="bitvector certificate tactic"),
    "decide": dict(re=r"\bdecide\b", risk="info", desc="kernel-trusted decision tactic"),
    "exit_hash": dict(re=r"#exit\b", risk="high", desc="stop elaboration early"),
    "run_cmd": dict(re=r"\brun_cmd\b", risk="high", desc="elaborator IO command"),
    "eval_hash": dict(re=r"#eval\b", risk="high", desc="evaluation command"),
    "run_tac": dict(re=r"\brun_tac\b", risk="high", desc="tactic IO command"),
    "elab": dict(re=r"\belab\b", risk="high", desc="custom elaborator"),
    "elab_rules": dict(re=r"\belab_rules\b", risk="high", desc="custom elaborator rules"),
    "macro": dict(re=r"\bmacro\b", risk="high", desc="macro definition"),
    "macro_rules": dict(re=r"\bmacro_rules\b", risk="high", desc="macro rules"),
    "syntax": dict(re=r"\bsyntax\b", risk="medium", desc="syntax extension"),
    "initialize": dict(re=r"\binitialize\b", risk="high", desc="runtime initializer"),
    "IO": dict(re=r"\bIO\b", risk="high", desc="IO monad"),
    "addDecl": dict(re=r"\baddDecl\b", risk="critical", desc="environment extension"),
    "axiomDecl": dict(re=r"\baxiomDecl\b", risk="critical", desc="axiom declaration constructor"),
    "sorryAx": dict(re=r"\bsorryAx\b", risk="critical", desc="sorry axiom"),
    "ofReduceBool": dict(re=r"\bofReduceBool\b", risk="critical", desc="compiler evaluation axiom"),
    "partial_def": dict(re=r"(?m)^\s*partial\s+(?:def|theorem|lemma)\b", risk="high", desc="partial definition"),
    "print_axioms": dict(re=r"#print\s+axioms\b", risk="positive", desc="axiom audit command"),
    "set_option": dict(re=r"\bset_option\b", risk="info", desc="option setting"),
    "autoImplicit": dict(re=r"\bautoImplicit\b", risk="medium", desc="autoImplicit option"),
    "warningAsError": dict(re=r"\bwarningAsError\b", risk="medium", desc="warning-as-error option"),
    "maxHeartbeats": dict(re=r"\bmaxHeartbeats\b", risk="medium", desc="heartbeat limit"),
}

HIGH_RISK = {
    "sorry", "admit", "axiom_any", "axiom_decl", "constant_decl", "opaque_decl",
    "unsafe", "implemented_by", "extern_attr", "native_decide", "bv_decide",
    "exit_hash", "run_cmd", "eval_hash", "run_tac", "elab", "elab_rules",
    "macro", "macro_rules", "initialize", "IO", "addDecl", "axiomDecl",
    "sorryAx", "ofReduceBool", "partial_def",
}

OPTION_RE = re.compile(r"set_option\s+([A-Za-z0-9_.]+)\s+([^\n]+)")
NUM_OPTION_RE = re.compile(
    r"set_option\s+(maxHeartbeats|synthInstance\.maxHeartbeats|maxRecDepth|synthInstance\.maxSize)\s+(\d+)"
)
LINTER_FALSE_RE = re.compile(r"set_option\s+(linter\.[A-Za-z0-9_.]+)\s+false\b")


def scan_lean_tree(source: Path, roots: list[dict]) -> dict:
    files = sorted((source / "problems").rglob("*.lean"))
    totals = {k: {"raw": 0, "code": 0, "files_raw": 0, "files_code": 0} for k in PATTERNS}
    per_project: dict[str, dict] = collections.defaultdict(lambda: collections.defaultdict(int))
    file_hits: dict[str, dict[str, int]] = {}
    samples: dict[str, list] = {k: [] for k in PATTERNS}
    raw_samples: dict[str, list] = {k: [] for k in PATTERNS}
    options = collections.Counter()
    option_files: dict[str, int] = collections.Counter()
    numeric_max: dict[str, dict] = {}
    linter_false: list[dict] = []
    print_axioms: list[dict] = []
    code_lines_cache: dict[str, list[str]] = {}

    for f in files:
        try:
            text = f.read_text(errors="replace")
        except Exception:
            continue
        code = strip_lean(text)
        code_lines_cache[str(f)] = code.splitlines()
        rel = f.relative_to(source)
        project = rel.parts[1] if len(rel.parts) > 1 else str(rel)
        raw_lines = text.splitlines()
        code_lines = code.splitlines()
        for name, spec in PATTERNS.items():
            raw_matches = list(re.finditer(spec["re"], text))
            code_matches = list(re.finditer(spec["re"], code))
            if raw_matches:
                totals[name]["raw"] += len(raw_matches)
                totals[name]["files_raw"] += 1
            if code_matches:
                totals[name]["code"] += len(code_matches)
                totals[name]["files_code"] += 1
                per_project[project][name] += len(code_matches)
                if name in HIGH_RISK:
                    file_hits.setdefault(str(rel), {})[name] = len(code_matches)
                for m in code_matches:
                    ln = code[: m.start()].count("\n")
                    snippet = code_lines[ln].strip()[:180] if ln < len(code_lines) else ""
                    if len(samples[name]) < 6:
                        samples[name].append({"file": str(rel), "line": ln + 1, "text": snippet})
                if name == "print_axioms":
                    for m in code_matches:
                        ln = code[: m.start()].count("\n")
                        print_axioms.append({"file": str(rel), "line": ln + 1,
                                             "text": code_lines[ln].strip()[:180]})
            if raw_matches and len(raw_samples[name]) < 4:
                for m in raw_matches:
                    ln = text[: m.start()].count("\n")
                    raw_samples[name].append({"file": str(rel), "line": ln + 1,
                                              "text": raw_lines[ln].strip()[:180]})
        # Options, counted from code only.
        for m in OPTION_RE.finditer(code):
            opt = m.group(1)
            val = re.sub(r"\s+", " ", m.group(2).strip())
            options[(opt, val)] += 1
            option_files[opt] += 1
        for m in NUM_OPTION_RE.finditer(code):
            opt, val = m.group(1), int(m.group(2))
            cur = numeric_max.get(opt)
            if cur is None or val > cur["value"]:
                ln = code[: m.start()].count("\n")
                numeric_max[opt] = {"value": val, "file": str(rel), "line": ln + 1}
        for m in LINTER_FALSE_RE.finditer(code):
            ln = code[: m.start()].count("\n")
            linter_false.append({"file": str(rel), "line": ln + 1,
                                 "option": m.group(1)})

    # Per-project counts, keeping only non-zero patterns.
    per_project_clean = {
        p: dict(sorted(v.items())) for p, v in sorted(per_project.items()) if v
    }
    # Option summary, top values.
    option_summary = [
        {"option": o, "value": v, "count": c} for (o, v), c in options.most_common(80)
    ]
    linter_by_option = collections.Counter(x["option"] for x in linter_false)
    linter_by_project = collections.Counter(x["file"].split("/")[1] for x in linter_false
                                            if x["file"].startswith("problems/"))
    return {
        "files_scanned": len(files),
        "patterns": totals,
        "per_project": per_project_clean,
        "file_hits": file_hits,
        "samples": samples,
        "raw_samples": raw_samples,
        "set_options": {
            "top": option_summary,
            "files_by_option": dict(option_files.most_common(60)),
            "numeric_max": numeric_max,
            "linter_false_total": len(linter_false),
            "linter_false_by_option": dict(linter_by_option.most_common()),
            "linter_false_by_project": dict(linter_by_project.most_common()),
            "linter_false_files": linter_false[:400],
        },
        "print_axioms_count": len(print_axioms),
        "print_axioms_files": sorted({x["file"] for x in print_axioms}),
        "decide_count": totals["decide"]["code"],
    }


# ---------------------------------------------------------------------------
# Lake inventory
# ---------------------------------------------------------------------------

REQ_BLOCK = re.compile(r"\[\[require\]\](.*?)(?=\n\[\[|\Z)", re.S)
LEAN_REQUIRE = re.compile(
    r'require\s+"([^"]+)"\s*/\s*"([^"]+)"\s*@\s*(?:git\s+)?"([^"]+)"'
)
LEAN_LIB = re.compile(r"(?:@\[[^\]]*\]\s*)?lean_lib\s+([A-Za-z0-9_'.]+)")
LEAN_GLOB = re.compile(r"globs\s*:=\s*#\[(.*?)\]", re.S)


def read_toml(path: Path) -> dict | None:
    if tomllib is None:
        return None
    try:
        return tomllib.loads(path.read_text(errors="replace"))
    except Exception:
        return None


def parse_lakefile(root: Path, kind: str) -> dict:
    path = root / kind
    text = path.read_text(errors="replace")
    out = {
        "file": kind,
        "package": None,
        "defaultTargets": [],
        "lean_libs": [],
        "requires": [],
        "leanOptions": {},
        "custom": {},
        "raw_sha256": hashlib.sha256(text.encode()).hexdigest(),
    }
    if kind == "lakefile.toml":
        data = read_toml(path)
        if data is None:
            out["parse_error"] = "tomllib unavailable or parse failure"
            return out
        pkg = data.get("package", {})
        out["package"] = pkg.get("name")
        out["defaultTargets"] = data.get("defaultTargets", []) or []
        for lib in data.get("lean_lib", []) or []:
            if isinstance(lib, dict):
                out["lean_libs"].append(lib.get("name"))
        for req in data.get("require", []) or []:
            if isinstance(req, dict):
                out["requires"].append({
                    "name": req.get("name"),
                    "scope": req.get("scope"),
                    "rev": req.get("rev"),
                    "path": req.get("path"),
                })
        out["leanOptions"] = data.get("leanOptions", {}) or {}
        for key in ("moreLeanArgs", "weakLeanArgs", "precompileModules", "script",
                    "buildType", "srcDir", "extraDepTargets", "globs"):
            if key in data:
                out["custom"][key] = data[key]
    else:
        m = re.search(r"package\s+([A-Za-z0-9_'.]+)", text)
        out["package"] = m.group(1) if m else None
        out["lean_libs"] = LEAN_LIB.findall(text)
        for scope, name, rev in LEAN_REQUIRE.findall(text):
            out["requires"].append({"name": name, "scope": scope, "rev": rev, "path": None})
        for key in ("moreLeanArgs", "weakLeanArgs", "precompileModules", "script",
                    "buildType", "srcDir", "extraDepTargets"):
            if re.search(rf"\b{key}\b", text):
                out["custom"][key] = True
        m = LEAN_GLOB.search(text)
        if m:
            out["custom"]["globs"] = m.group(1).strip()[:500]
    return out


def inventory_projects(source: Path) -> dict:
    problems = sorted(p for p in (source / "problems").iterdir() if p.is_dir())
    roots: list[dict] = []
    problem_records: list[dict] = []
    for p in problems:
        lean = p / "lean"
        lakefiles = sorted(list(lean.rglob("lakefile.toml")) + list(lean.rglob("lakefile.lean")))
        pdfs = sorted(x.name for x in p.glob("*.pdf"))
        statements = sorted(str(x.relative_to(p)) for x in p.rglob("Statement.lean"))
        problem_records.append({
            "problem": p.name,
            "readme": (p / "README.md").exists(),
            "lean_dir": lean.is_dir(),
            "pdf_count": len(pdfs),
            "pdfs": pdfs,
            "statement_files": statements,
            "statement_present": bool(statements),
            "root_count": len(lakefiles),
        })
        for lf in lakefiles:
            root = lf.parent
            rel_root = str(root.relative_to(source))
            toolchain_path = root / "lean-toolchain"
            toolchain = toolchain_path.read_text(errors="replace").strip() if toolchain_path.exists() else ""
            manifest_path = root / "lake-manifest.json"
            manifest = None
            manifest_ok = False
            manifest_error = None
            if manifest_path.exists():
                try:
                    manifest = json.loads(manifest_path.read_text(errors="replace"))
                    manifest_ok = isinstance(manifest, dict) and "packages" in manifest
                except Exception as exc:
                    manifest_error = str(exc)
            packages = manifest.get("packages", []) if isinstance(manifest, dict) else []
            mathlib = next((x for x in packages if x.get("name") == "mathlib"), None)
            packages_dir = manifest.get("packagesDir") if isinstance(manifest, dict) else None
            lake = parse_lakefile(root, lf.name)
            libs = [x for x in lake.get("lean_libs", []) if x]
            entry_names = []
            for lib in libs + ([lake.get("package")] if lake.get("package") else []) + [root.name]:
                if lib and lib not in entry_names:
                    entry_names.append(lib)
            entry = None
            for name in entry_names:
                cand = root / f"{name}.lean"
                if cand.exists():
                    entry = str(cand.relative_to(source))
                    break
            lean_files = sorted(root.rglob("*.lean"))
            roots.append({
                "problem": p.name,
                "root": rel_root,
                "kind": lf.name,
                "toolchain": toolchain,
                "toolchain_ok": toolchain == EXPECTED_TOOLCHAIN,
                "manifest_exists": manifest_path.exists(),
                "manifest_ok": manifest_ok,
                "manifest_error": manifest_error,
                "manifest_version": manifest.get("version") if isinstance(manifest, dict) else None,
                "packages_dir": packages_dir,
                "package_count": len(packages),
                "mathlib_rev": mathlib.get("rev") if mathlib else None,
                "mathlib_url": mathlib.get("url") if mathlib else None,
                "mathlib_inputRev": mathlib.get("inputRev") if mathlib else None,
                "mathlib_ok": bool(mathlib) and mathlib.get("rev") == EXPECTED_MATHLIB_REV,
                "non_git_packages": [x.get("name") for x in packages if x.get("type") != "git"],
                "path_requires": [x for x in lake.get("requires", []) if x.get("path")],
                "requires": lake.get("requires", []),
                "lean_libs": libs,
                "defaultTargets": lake.get("defaultTargets", []),
                "leanOptions": lake.get("leanOptions", {}),
                "custom_lakefile": lake.get("custom", {}),
                "readme_root": (root / "README.md").exists(),
                "readme_problem": (p / "README.md").exists(),
                "statement_files": sorted(str(x.relative_to(root)) for x in root.rglob("Statement.lean")),
                "statement_present": any(root.rglob("Statement.lean")),
                "entry_file": entry,
                "lean_file_count": len(lean_files),
                "lean_bytes": sum(x.stat().st_size for x in lean_files),
            })
    # toolchain / manifest / mathlib summary
    toolchains = collections.Counter(x["toolchain"] for x in roots)
    mathlib_revs = collections.Counter(x["mathlib_rev"] for x in roots)
    direct_requires = collections.Counter()
    for x in roots:
        for r in x["requires"]:
            direct_requires[r.get("name")] += 1
    multi = collections.defaultdict(list)
    for x in roots:
        multi[x["problem"]].append(x["root"])
    multi_root = {k: v for k, v in multi.items() if len(v) > 1}
    layout_exceptions = []
    for r in problem_records:
        if r["pdf_count"] != 2 or not r["readme"] or not r["lean_dir"]:
            layout_exceptions.append(r)
    return {
        "problem_count": len(problem_records),
        "root_count": len(roots),
        "problems": problem_records,
        "roots": roots,
        "multi_root": multi_root,
        "layout_exceptions": layout_exceptions,
        "toolchains": dict(toolchains),
        "mathlib_revs": dict(mathlib_revs),
        "direct_requires": dict(direct_requires),
        "manifest_non_git": sum(len(x["non_git_packages"]) for x in roots),
        "path_requires": sum(len(x["path_requires"]) for x in roots),
        "root_readme_missing": [x["root"] for x in roots if not x["readme_root"]],
        "statement_roots": sum(1 for x in roots if x["statement_present"]),
        "statement_files": sum(len(x["statement_files"]) for x in roots),
        "entry_missing": [x["root"] for x in roots if not x["entry_file"]],
        "custom_lakefiles": [{"root": x["root"], "custom": x["custom_lakefile"]}
                             for x in roots if x["custom_lakefile"]],
    }


# ---------------------------------------------------------------------------
# README declaration links
# ---------------------------------------------------------------------------

LINK_RE = re.compile(r"\]\((lean/[^)\s]+)#L(\d+)(?:-L(\d+))?(?:\s+\"([^\"]*)\")?\)")
NS_RE = re.compile(r"^\s*namespace\s+([A-Za-z0-9_'.«»]+)\s*$")
SECTION_RE = re.compile(r"^\s*section(?:\s+([A-Za-z0-9_']+))?\s*$")
END_RE = re.compile(r"^\s*end(?:\s+([A-Za-z0-9_'.«»]+))?\s*$")
DECL_RE = re.compile(
    rf"^\s*{ATTRS}{DECL_MODS}(theorem|lemma|def|abbrev|example|instance|structure|class|opaque|axiom|constant)\b\s*(.*)$"
)


def parse_declarations(path: Path) -> list[dict]:
    text = path.read_text(errors="replace")
    code = strip_lean(text)
    lines = code.splitlines()
    raw_lines = text.splitlines()
    stack: list[tuple[str, str]] = []
    decls: list[dict] = []
    for idx, line in enumerate(lines, 1):
        mns = NS_RE.match(line)
        if mns:
            stack.append(("namespace", mns.group(1)))
            continue
        msec = SECTION_RE.match(line)
        if msec:
            stack.append(("section", msec.group(1) or ""))
            continue
        mend = END_RE.match(line)
        if mend:
            name = mend.group(1)
            if name:
                while stack and stack[-1][1] != name:
                    stack.pop()
                if stack:
                    stack.pop()
            elif stack:
                stack.pop()
            continue
        m = DECL_RE.match(line)
        if not m:
            continue
        kind = m.group(1)
        rest = m.group(2).strip()
        if kind == "example":
            name = ""
        else:
            nm = re.match(r"([^\s:{(]+)", rest)
            name = nm.group(1) if nm else ""
        ns = ".".join(n for k, n in stack if k == "namespace")
        full = f"{ns}.{name}" if ns and name else name
        decls.append({
            "line": idx,
            "kind": kind,
            "name": name,
            "short": name.split(".")[-1] if name else "",
            "namespace": ns,
            "full": full,
            "text": raw_lines[idx - 1].strip()[:200] if idx - 1 < len(raw_lines) else "",
        })
    return decls


def link_readmes(source: Path, inventory: dict) -> dict:
    per_problem: list[dict] = []
    totals = collections.Counter()
    non_theorem: list[dict] = []
    mismatch: list[dict] = []
    no_decl: list[dict] = []
    zero_links: list[str] = []
    main_links: list[dict] = []
    declaration_cache: dict[str, list[dict]] = {}

    for prec in inventory["problems"]:
        p = source / "problems" / prec["problem"]
        readme = p / "README.md"
        text = readme.read_text(errors="replace") if readme.exists() else ""
        links = []
        for m in LINK_RE.finditer(text):
            path_s, line_s, end_s, title = m.groups()
            line = int(line_s)
            end_line = int(end_s) if end_s else line
            target = (p / path_s).resolve()
            rec = {
                "path": path_s,
                "line": line,
                "end_line": end_line,
                "title": title or "",
                "exists": target.exists() and str(target).startswith(str(p.resolve())),
                "line_ok": False,
                "found": False,
                "kind": None,
                "name": None,
                "namespace": None,
                "title_match": None,
                "namespace_match": None,
                "is_theorem": None,
                "body_has_sorry": None,
                "target_file": str(target.relative_to(source)) if target.exists() and str(target).startswith(str(source.resolve())) else None,
            }
            if rec["exists"]:
                try:
                    ftext = target.read_text(errors="replace")
                except Exception:
                    ftext = ""
                nlines = len(ftext.splitlines())
                rec["line_ok"] = 1 <= line <= nlines
                if rec["line_ok"]:
                    key = str(target)
                    if key not in declaration_cache:
                        declaration_cache[key] = parse_declarations(target)
                    decls = declaration_cache[key]
                    candidates = [d for d in decls if abs(d["line"] - line) <= 4]
                    chosen = None
                    if title:
                        short = title.split(".")[-1]
                        named = [d for d in candidates if d["short"] == short]
                        if named:
                            chosen = min(named, key=lambda d: abs(d["line"] - line))
                        else:
                            rec["title_match"] = False
                    if chosen is None and candidates:
                        chosen = min(candidates, key=lambda d: (abs(d["line"] - line), d["line"] > line))
                    if chosen:
                        rec.update({
                            "found": True,
                            "kind": chosen["kind"],
                            "name": chosen["name"],
                            "namespace": chosen["namespace"],
                            "full_name": chosen["full"],
                            "decl_line": chosen["line"],
                            "decl_text": chosen["text"],
                            "is_theorem": chosen["kind"] in ("theorem", "lemma"),
                        })
                        if title:
                            short = title.split(".")[-1]
                            rec["title_match"] = (chosen["short"] == short)
                            ns = chosen["namespace"]
                            # Dotted declaration names (e.g. `Smoothing.core`)
                            # carry their own namespace suffix.
                            rec["namespace_match"] = (
                                title == chosen["full"]
                                or (
                                    title.endswith("." + chosen["name"])
                                    and (not ns or title.startswith(ns + "."))
                                )
                            )
                        # proof-body sorry check: from declaration line to the next
                        # declaration line (or +60 lines), using stripped code.
                        fcode = strip_lean(ftext).splitlines()
                        next_lines = [d["line"] for d in decls if d["line"] > chosen["line"]]
                        stop = min(next_lines) if next_lines else min(len(fcode), chosen["line"] + 60)
                        body = "\n".join(fcode[chosen["line"] - 1:stop - 1])
                        rec["body_has_sorry"] = bool(re.search(r"\b(?:sorry|admit)\b", body))
                        if chosen["kind"] not in ("theorem", "lemma"):
                            non_theorem.append({
                                "problem": prec["problem"], "path": path_s,
                                "line": line, "title": title or "",
                                "kind": chosen["kind"], "name": chosen["name"],
                                "decl_text": chosen["text"],
                            })
                        if title and not rec["title_match"]:
                            mismatch.append({"problem": prec["problem"], "path": path_s,
                                             "line": line, "title": title,
                                             "decl_name": chosen["name"]})
                        if title and rec["namespace_match"] is False:
                            mismatch.append({"problem": prec["problem"], "path": path_s,
                                             "line": line, "title": title,
                                             "decl_name": chosen["name"],
                                             "namespace": chosen["namespace"]})
                    else:
                        no_decl.append({"problem": prec["problem"], "path": path_s,
                                        "line": line, "title": title or ""})
            else:
                totals["broken_path"] += 1
            if rec["exists"] and not rec["line_ok"]:
                totals["out_of_range"] += 1
            if rec["found"]:
                totals["found"] += 1
                totals[f"kind_{rec['kind']}"] += 1
                totals["theorem"] += 1 if rec["is_theorem"] else 0
                if rec["body_has_sorry"]:
                    totals["body_sorry"] += 1
            links.append(rec)
            totals["links"] += 1
            if not rec["title"]:
                totals["no_title"] += 1
            if rec["title"]:
                totals["titled"] += 1
        if not links:
            zero_links.append(prec["problem"])
        # Main link: explicit .main title first, else the first theorem/lemma
        # link (some READMEs put a Statement definition first), else first link.
        mains = [x for x in links if x["title"].split(".")[-1] == "main"]
        main = mains[0] if mains else next(
            (x for x in links if x["is_theorem"]), links[0] if links else None
        )
        first = links[0] if links else None
        if main:
            main_links.append({
                "problem": prec["problem"],
                "path": main["path"],
                "line": main["line"],
                "title": main["title"],
                "kind": main["kind"],
                "is_theorem": main["is_theorem"],
                "found": main["found"],
                "body_has_sorry": main["body_has_sorry"],
            })
        per_problem.append({
            "problem": prec["problem"],
            "link_count": len(links),
            "first_link": {
                "title": first["title"], "kind": first["kind"],
                "is_theorem": first["is_theorem"],
            } if first else None,
            "links": links,
        })
    totals["problems"] = len(per_problem)
    totals["problems_zero_links"] = len(zero_links)
    totals["problems_with_main_title"] = sum(
        1 for x in main_links if x["title"].split(".")[-1] == "main"
    )
    totals["main_links_theorem"] = sum(1 for x in main_links if x["is_theorem"])
    totals["main_links_non_theorem"] = sum(1 for x in main_links if not x["is_theorem"])
    return {
        "totals": dict(totals),
        "per_problem": per_problem,
        "zero_links": zero_links,
        "non_theorem_links": non_theorem,
        "mismatches": mismatch,
        "no_declaration": no_decl,
        "main_links": main_links,
    }


# ---------------------------------------------------------------------------
# Git inventory and CI coverage
# ---------------------------------------------------------------------------

def git(source: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(source), *args], text=True)


def git_tree_inventory(source: Path, ref: str) -> dict[str, tuple]:
    out = subprocess.check_output(
        ["git", "-C", str(source), "ls-tree", "-rz", ref, "--", "problems"]
    )
    files: dict[Path, tuple[str, str]] = {}
    for row in out.split(b"\0"):
        if not row:
            continue
        meta, path = row.split(b"\t", 1)
        mode, typ, blob = meta.decode().split()
        files[Path(path.decode())] = (mode, blob)
    bundles: dict[Path, dict[Path, tuple[str, str]]] = collections.defaultdict(dict)
    for path, meta in files.items():
        parts = path.parts
        if len(parts) < 3:
            continue
        bundle = Path(*parts[:2]) / "lean"
        if parts[2] == "lean":
            bundles[bundle][Path(*parts[3:])] = meta
    result: dict[str, tuple] = {}
    for bundle, fs in sorted(bundles.items()):
        roots = {p.parent for p in fs if p.name in ("lakefile.lean", "lakefile.toml")}
        for root in sorted(roots):
            inputs = tuple(sorted(
                (str(p.relative_to(root)), meta)
                for p, meta in fs.items()
                if p.is_relative_to(root) and p.name != "README.md"
            ))
            if not any(p == "lean-toolchain" for p, _ in inputs) or not any(
                p == "lake-manifest.json" for p, _ in inputs
            ):
                continue
            result[str(bundle / root)] = inputs
    return result


def parse_log(path: Path) -> dict:
    text = path.read_text(errors="replace")
    jobs: dict[str, list[str]] = collections.defaultdict(list)
    for raw in text.splitlines():
        line = ANSI.sub("", raw).replace("\ufeff", "")
        parts = line.split("\t")
        job = parts[0] if parts else ""
        content = parts[-1] if parts else line
        content = re.sub(r"^\S+Z ", "", content)
        jobs[job].append(content)
    plan_text = "\n".join(
        line for k, lines in jobs.items() if k.startswith("Discover") for line in lines
    )
    out = {
        "jobs": {k: len(v) for k, v in jobs.items()},
        "plan": {},
        "groups": {},
        "build_projects": {},
        "errors": [],
        "build_success": 0,
        "base": None,
        "building": None,
        "reusing": None,
        "scope": None,
    }
    m = re.search(r"last verified ancestor on [^:]+: ([a-f0-9]{40})", plan_text)
    if m:
        out["base"] = m.group(1)
    m = re.search(r"Building (\d+) of (\d+) Lake projects; reusing (\d+) verified", plan_text)
    if m:
        out["building"] = int(m.group(1))
        out["reusing"] = int(m.group(3))
        out["total"] = int(m.group(2))
    m = re.search(r"scope: (\d+) project\(s\) changed since ([a-f0-9]{40})", plan_text)
    if m:
        out["scope"] = {"changed": int(m.group(1)), "base": m.group(2)}
    for m in re.finditer(r"^group (\d+): (problems/[^\r\n]+)$", plan_text, re.M):
        out["groups"][int(m.group(1))] = [x.strip() for x in m.group(2).split(",")]
    out["verified_at"] = re.findall(
        r"Verified at ([a-f0-9]{40}) in job (\d+): (problems/[^\r\n]+)", plan_text
    )
    out["identical"] = re.findall(
        r"(problems/[^\r\n:]+): identical to verified (.*)", plan_text
    )
    # Build-job project lists (the matrix env is printed in each build job).
    for job, lines in jobs.items():
        if not job.startswith("Build proof projects"):
            continue
        projs = set()
        for line in lines:
            for m in re.finditer(r'"(problems/[^"]+/lean(?:/[^"]+)?)"', line):
                projs.add(m.group(1))
        if projs:
            out["build_projects"][job] = sorted(projs)
        out["build_success"] += sum(1 for x in lines if "Build completed successfully" in x)
    # Errors and notable events.
    seen = set()
    for job, lines in jobs.items():
        for line in lines:
            low = line.lower()
            if any(x in low for x in (
                "error:", "exceeds the 100 character limit", "build failed",
                "process completed with exit code", "operation was canceled",
                "runner has received a shutdown signal", "keyboardinterrupt",
                "out of memory", "no space left", "killed", "timed out",
            )):
                s = line.strip()[:300]
                if s and s not in seen:
                    seen.add(s)
                    out["errors"].append({"job": job, "text": s})
    return out


def ci_audit(audit: Path, source: Path, inventory: dict) -> dict:
    gh = audit / "sources" / "github"
    runs_raw = json.loads((gh / "workflow_runs.json").read_text())["workflow_runs"]
    runs: list[dict] = []
    jobs_by_run: dict[int, list[dict]] = {}
    for r in sorted(runs_raw, key=lambda x: x["created_at"]):
        rid = r["id"]
        jobs = []
        jf = gh / "jobs" / f"{rid}.json"
        if jf.exists():
            try:
                jobs = json.loads(jf.read_text()).get("jobs", [])
            except Exception:
                jobs = []
        jobs_by_run[rid] = jobs
        log = gh / "logs" / f"run-{rid}.log"
        parsed = parse_log(log) if log.exists() else None
        runs.append({
            "id": rid,
            "number": r.get("run_number"),
            "head_sha": r.get("head_sha"),
            "status": r.get("status"),
            "conclusion": r.get("conclusion"),
            "event": r.get("event"),
            "created_at": r.get("created_at"),
            "updated_at": r.get("updated_at"),
            "run_attempt": r.get("run_attempt"),
            "jobs": [
                {"name": j.get("name"), "conclusion": j.get("conclusion"),
                 "started_at": j.get("started_at"), "completed_at": j.get("completed_at")}
                for j in jobs
            ],
            "log_present": log.exists(),
            "parsed": parsed,
        })
    # Direct successful build evidence per run.
    direct_by_run: dict[int, list[dict]] = {}
    for r in runs:
        parsed = r["parsed"]
        if not parsed:
            direct_by_run[r["id"]] = []
            continue
        # A successful build job is direct evidence even when the overall run
        # was later cancelled or failed in a different group.  This is the
        # same signal the workflow's recovery logic consumes.
        group_jobs = {j["name"]: j["conclusion"] for j in r["jobs"]
                      if j["name"] and j["name"].startswith("Build proof projects")}
        ok_groups = set()
        for name, concl in group_jobs.items():
            m = re.search(r"group (\d+)", name)
            if m and concl == "success":
                ok_groups.add(int(m.group(1)))
        direct = []
        for g, projs in parsed["groups"].items():
            if g in ok_groups:
                for p in projs:
                    direct.append({"group": g, "project": p,
                                   "job": f"Build proof projects (group {g})"})
        # Older logs have no plan group lines; use each successful job's matrix.
        if not parsed["groups"]:
            for job, projs in parsed["build_projects"].items():
                m = re.search(r"group (\d+)", job)
                g = int(m.group(1)) if m else 0
                if group_jobs.get(job) == "success":
                    for p in projs:
                        direct.append({"group": g, "project": p, "job": job})
        direct_by_run[r["id"]] = direct

    # Git inventory for every observed commit.
    commits = git(source, "rev-list", "--all").split()
    inv: dict[str, dict[str, tuple]] = {}
    for c in commits:
        try:
            inv[c] = git_tree_inventory(source, c)
        except subprocess.CalledProcessError:
            inv[c] = {}
    head_sha = git(source, "rev-parse", "HEAD").strip()
    head_inv = inv.get(head_sha) or inv.get(PINNED, {})
    successful_shas = {r["head_sha"] for r in runs if r["conclusion"] == "success"}
    run_by_sha = collections.defaultdict(list)
    for r in runs:
        run_by_sha[r["head_sha"]].append(r)
    # tuple -> newest direct evidence, and all evidence
    direct_by_tuple: dict[tuple, list[dict]] = collections.defaultdict(list)
    path_to_tuple: dict[tuple[str, str], tuple] = {}
    for r in runs:
        sha = r["head_sha"]
        for item in direct_by_run.get(r["id"], []):
            tup = inv.get(sha, {}).get(item["project"])
            if tup is not None:
                path_to_tuple[(sha, item["project"])] = tup
                direct_by_tuple[tup].append({
                    "run_id": r["id"], "run_number": r["number"], "sha": sha,
                    "project": item["project"], "group": item["group"],
                })
    coverage = []
    for root, tup in sorted(head_inv.items()):
        # The same input tuple can appear at another path; find every occurrence.
        match_rows = []
        for c in commits:
            for other, otup in inv.get(c, {}).items():
                if otup == tup:
                    match_rows.append((c, other))
        success_matches = [c for c, _ in match_rows if c in successful_shas]
        newest_success = success_matches[0] if success_matches else None
        direct = direct_by_tuple.get(tup, [])
        pinned_direct = [x for x in direct if x["run_id"] == 51438228280]
        # Pinned plan membership and group conclusion.
        pinned_run = next((r for r in runs if r["id"] == 51438228280), None)
        pinned_group = None
        if pinned_run and pinned_run["parsed"]:
            for g, ps in pinned_run["parsed"]["groups"].items():
                if root in ps:
                    pinned_group = g
                    break
        pinned_group_job = None
        if pinned_run and pinned_group is not None:
            jn = f"Build proof projects (group {pinned_group})"
            pinned_group_job = next((j["conclusion"] for j in pinned_run["jobs"] if j["name"] == jn), None)
        if pinned_direct:
            disposition = "direct_pinned_success"
        elif pinned_group is not None:
            disposition = "pinned_attempt_cancelled"
        elif any(x["run_id"] == 51430986641 for x in direct):
            disposition = "reuse_recovered_00d8007"
        elif direct:
            disposition = "reuse_ancestor_direct"
        elif newest_success:
            disposition = "reuse_ancestor_success_detail_missing"
        else:
            disposition = "no_success_evidence"
        # Prefer the most recent direct evidence for the table.
        direct_sorted = sorted(direct, key=lambda x: x["run_number"] or 0, reverse=True)
        anchor = direct_sorted[0] if direct_sorted else None
        coverage.append({
            "root": root,
            "problem": root.split("/")[1] if root.startswith("problems/") else root,
            "disposition": disposition,
            "pinned_group": pinned_group,
            "pinned_job_conclusion": pinned_group_job,
            "direct_pinned": bool(pinned_direct),
            "ancestor_direct": anchor,
            "newest_success_commit": newest_success,
            "match_commits": [c for c, _ in match_rows],
            "match_paths": [p for _, p in match_rows],
            "all_direct_runs": [
                {"run_id": x["run_id"], "sha": x["sha"], "project": x["project"]}
                for x in direct_sorted
            ],
            "input_tuple_hash": hashlib.sha256(
                json.dumps([list(x) for x in tup]).encode()
            ).hexdigest()[:16],
        })
    disposition_counts = collections.Counter(x["disposition"] for x in coverage)
    direct_runs_counts = collections.Counter(
        (x["ancestor_direct"]["run_id"] if x["ancestor_direct"] else "none")
        for x in coverage
    )
    pinned_run = next((r for r in runs if r["id"] == 51438228280), None)
    pinned_group1 = None
    if pinned_run and pinned_run["parsed"]:
        group1 = pinned_run["parsed"].get("groups", {}).get(1, [])
        job_name = "Build proof projects (group 1)"
        job = next((j for j in pinned_run["jobs"] if j["name"] == job_name), None)
        log_text = (gh / "logs" / "run-51438228280.log").read_text(errors="replace")
        pack = re.findall(r"Built ExactGapFamilyTwo\.BasePackG5 \((\d+)s\)", log_text)
        pinned_group1 = {
            "projects": group1,
            "job": job_name,
            "conclusion": job.get("conclusion") if job else None,
            "started_at": job.get("started_at") if job else None,
            "completed_at": job.get("completed_at") if job else None,
            "basepackg5_seconds": int(pack[-1]) if pack else None,
            "baseh4_started": "Building ExactGapFamilyTwo.BaseH4" in log_text,
        }
    no_full_success = [
        x["root"] for x in coverage
        if x["disposition"] == "pinned_attempt_cancelled"
    ]
    # Unique inputs / duplicate projects
    tuple_counts = collections.Counter(tup for tup in head_inv.values())
    duplicate_inputs = [
        {"hash": hashlib.sha256(json.dumps([list(x) for x in tup]).encode()).hexdigest()[:16],
         "count": n,
         "roots": [r for r, t in head_inv.items() if t == tup]}
        for tup, n in tuple_counts.items() if n > 1
    ]
    # Repairs of the 00d8007 style failures.
    repairs = []
    style_errors = []
    for r in runs:
        if r["id"] != 51430986641 or not r["parsed"]:
            continue
        for e in r["parsed"]["errors"]:
            m = re.search(r"([A-Za-z0-9_./]+\.lean):(\d+):\d+: This line exceeds the 100 character limit", e["text"])
            if m:
                style_errors.append({"file": m.group(1), "line": int(m.group(2)), "job": e["job"]})
    for se in style_errors:
        candidates = list((source / "problems").rglob(Path(se["file"]).name))
        checked = []
        for c in candidates:
            try:
                lines = c.read_text(errors="replace").splitlines()
                length = len(lines[se["line"] - 1]) if se["line"] <= len(lines) else None
            except Exception:
                length = None
            if length is not None:
                checked.append({"path": str(c.relative_to(source)), "line": se["line"],
                                "length": length, "repaired": length <= 100})
        repairs.append({"error": se, "candidates": checked,
                        "repaired": any(x["repaired"] for x in checked)})
    # Latest run / last success.
    latest = runs[-1] if runs else None
    last_success = next((r for r in reversed(runs) if r["conclusion"] == "success"), None)
    last_success_with_build = next(
        (r for r in reversed(runs) if r["conclusion"] == "success" and r["parsed"]
         and (r["parsed"]["build_success"] > 0 or any(direct_by_run.get(r["id"], [])))),
        None,
    )
    # Workflow text and security notes.
    wf = (gh / "workflow_file_lean.yml").read_text(errors="replace")
    uses = re.findall(r"uses:\s*(\S+)", wf)
    action_pins = [{"action": u, "sha_pinned": bool(re.search(r"@[0-9a-f]{40}$", u))} for u in uses]
    permissions = re.search(r"permissions:\s*\n((?:\s+\w+:\s*\w+\s*\n)+)", wf)
    repo = json.loads((gh / "repo.json").read_text()) if (gh / "repo.json").exists() else {}
    site_about = (audit / "sources" / "site" / "about.html").read_text(errors="replace")
    site_text = re.sub(r"<[^>]+>", " ", site_about)
    site_text = re.sub(r"\s+", " ", site_text)
    site_claim = None
    if "builds every project" in site_text:
        idx = site_text.find("builds every project")
        site_claim = site_text[max(0, idx - 180): idx + 120]
    catalogue_js = (audit / "sources" / "site" / "assets" / "results.js")
    site_commit = None
    if catalogue_js.exists():
        m = re.search(r'"commit"\s*:\s*"([a-f0-9]{40})"', catalogue_js.read_text(errors="replace"))
        site_commit = m.group(1) if m else None
    readme_text = (source / "README.md").read_text(errors="replace")
    readme_verify = ""
    if "## Verify a result" in readme_text:
        readme_verify = readme_text.split("## Verify a result", 1)[1].split("## ", 1)[0].strip()
    local_tools = {name: shutil.which(name) for name in ("lean", "lake", "elan")}
    toolchains = []
    elan_dir = Path.home() / ".elan" / "toolchains"
    if elan_dir.exists():
        toolchains = sorted(x.name for x in elan_dir.iterdir() if x.is_dir())
    return {
        "runs": runs,
        "coverage": coverage,
        "summary": {
            "run_count": len(runs),
            "latest_run": {
                "id": latest["id"], "conclusion": latest["conclusion"],
                "head_sha": latest["head_sha"], "created_at": latest["created_at"],
                "updated_at": latest["updated_at"],
            } if latest else None,
            "last_success": {
                "id": last_success["id"], "head_sha": last_success["head_sha"],
                "conclusion": last_success["conclusion"],
                "build_success": (last_success["parsed"] or {}).get("build_success"),
                "building": (last_success["parsed"] or {}).get("building"),
                "reusing": (last_success["parsed"] or {}).get("reusing"),
            } if last_success else None,
            "last_success_with_build": {
                "id": last_success_with_build["id"],
                "head_sha": last_success_with_build["head_sha"],
                "build_success": (last_success_with_build["parsed"] or {}).get("build_success"),
            } if last_success_with_build else None,
            "dispositions": dict(disposition_counts),
            "direct_runs": {str(k): v for k, v in direct_runs_counts.items()},
            "direct_pinned": sum(1 for x in coverage if x["direct_pinned"]),
            "ancestor_direct": sum(1 for x in coverage if x["ancestor_direct"]),
            "no_success_evidence": [x["root"] for x in coverage if x["disposition"] == "no_success_evidence"],
            "duplicate_inputs": duplicate_inputs,
        },
        "pinned_group1": pinned_group1,
        "no_full_success": no_full_success,
        "repairs": repairs,
        "workflow": {
            "uses": action_pins,
            "permissions": permissions.group(1).strip() if permissions else None,
            "pull_request": "pull_request:" in wf,
            "pull_request_target": "pull_request_target:" in wf,
            "persist_credentials_false_count": wf.count("persist-credentials: false"),
            "cache_get": "cache\", \"get\"" in wf or 'cache", "get"' in wf,
            "timeout_expression": re.search(r"timeout-minutes:\s*(.+)", wf).group(1).strip()
            if re.search(r"timeout-minutes:\s*(.+)", wf) else None,
        },
        "security": {
            "license": repo.get("license"),
            "visibility": repo.get("visibility"),
            "default_branch": repo.get("default_branch"),
            "has_license_file": any((source / n).exists() for n in ("LICENSE", "LICENSE.md", "COPYING")),
            "has_security_file": (source / "SECURITY.md").exists(),
            "has_codeowners": (source / ".github" / "CODEOWNERS").exists(),
            "action_pins": action_pins,
            "permissions": permissions.group(1).strip() if permissions else None,
            "pull_request_runs_project_code": "pull_request:" in wf and "lake" in wf,
            "nanoda": False,
            "leanchecker": False,
            "lean4checker": False,
            "mathlib_cache_get": True,
            "persist_credentials_false": wf.count("persist-credentials: false"),
        },
        "claims": {
            "site_claim": site_claim,
            "site_commit": site_commit,
            "pinned_commit": PINNED,
            "site_commit_matches": site_commit == PINNED,
            "readme_verify_section": readme_verify,
            "results_in_source": inventory["problem_count"],
        },
        "local": {
            "tools": local_tools,
            "elan_toolchains": toolchains,
            "kernel_recheck_performed": False,
        },
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(SOURCE))
    ap.add_argument("--audit", default=str(AUDIT))
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    source = Path(args.source)
    audit = Path(args.audit)
    out = Path(args.out) if args.out else audit / "data" / "lean_static_audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)

    if not (source / "problems").is_dir():
        print(f"source not found: {source}", file=sys.stderr)
        return 2
    head = git(source, "rev-parse", "HEAD").strip()
    print(f"source HEAD {head}")
    inventory = inventory_projects(source)
    print(f"problems={inventory['problem_count']} roots={inventory['root_count']}")
    scan = scan_lean_tree(source, inventory["roots"])
    print("static scan done")
    links = link_readmes(source, inventory)
    print("README links done")
    ci = ci_audit(audit, source, inventory)
    print("CI audit done")

    result = {
        "meta": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "source": str(source),
            "source_head": head,
            "pinned": PINNED,
            "pinned_matches_head": head == PINNED,
            "audit_repo": str(audit),
            "expected_toolchain": EXPECTED_TOOLCHAIN,
            "expected_mathlib_rev": EXPECTED_MATHLIB_REV,
            "note": "Static source/metadata audit only; no Lean toolchain was installed and no kernel re-check was performed.",
        },
        "inventory": inventory,
        "static_scan": scan,
        "readme_links": links,
        "ci": ci,
    }
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    # Short console summary.
    print("dispositions:", ci["summary"]["dispositions"])
    print("static critical code hits:", {
        k: v["code"] for k, v in scan["patterns"].items()
        if k in HIGH_RISK and v["code"]
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
