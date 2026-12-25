#!/usr/bin/env python3
"""Fail on Lean proof holes, project axioms, or audit-obscuring escapes."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Iterable


ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP_PARTS = {".git", ".lake", "build"}
AXIOM_REPORT = pathlib.Path("RNTTest/V2/Axioms.lean")

RETIRED_MODULE_PATHS = (
    pathlib.Path("RNT/Basic.lean"),
    pathlib.Path("RNT/Legacy.lean"),
    pathlib.Path("RNT/V2/Compatibility.lean"),
    pathlib.Path("RNT/Algebra/BasisAlgebra.lean"),
    pathlib.Path("RNT/Algebra/Defs.lean"),
    pathlib.Path("RNT/Algebra/Generators.lean"),
    pathlib.Path("RNT/Algebra/Homology.lean"),
    pathlib.Path("RNT/Algebra/Instances.lean"),
    pathlib.Path("RNT/Algebra/Operations.lean"),
    pathlib.Path("RNT/Algebra/Structure.lean"),
    pathlib.Path("RNT/Core/BraidedCategory.lean"),
    pathlib.Path("RNT/Core/Defs.lean"),
    pathlib.Path("RNT/Core/DirectedSystem.lean"),
    pathlib.Path("RNT/Core/Integration.lean"),
    pathlib.Path("RNT/Core/UniversalSystem.lean"),
)
RETIRED_IMPORT = re.compile(
    r"(?m)^[ \t]*import[ \t]+(?:"
    r"RNT\.Basic|RNT\.Legacy|RNT\.V2\.Compatibility|"
    r"RNT\.Algebra\.(?:BasisAlgebra|Defs|Generators|Homology|Instances|Operations|Structure)|"
    r"RNT\.Core\.(?:BraidedCategory|Defs|DirectedSystem|Integration|UniversalSystem)"
    r")\b"
)

HARD_STOP = re.compile(
    r"\b(sorry|admit|axiom|constant|parameter|parameters|unsafe|meta|run_tac|elab_rules)\b"
)
CLASSICAL_ESCAPE = re.compile(r"\b(?:open\s+Classical|by\s+classical)\b")
RUNTIME_PROOF_ESCAPE = re.compile(r"#(?:eval|reduce)\b")
PRINT_COMMAND = re.compile(r"#print\b")
VARIABLE_DECL = re.compile(
    r"(?m)^[ \t]*(?:variable|variables)\b[^\n]*(?:\n[ \t]+[^\n]*)*"
)
ALLOWED_VARIABLE_DECLARATIONS = {
    (
        "RNT/V2/Jet/Response.lean",
        "variable {E F : Type*} [AddCommMonoid E] [Module ℂ E] "
        "[AddCommMonoid F] [Module ℂ F]",
    )
}


def lean_files() -> Iterable[pathlib.Path]:
    for path in sorted(ROOT.rglob("*.lean")):
        relative = path.relative_to(ROOT)
        if not any(part in SKIP_PARTS for part in relative.parts):
            yield path


def strip_comments_and_strings(source: str) -> str:
    """Preserve positions/newlines while removing nested comments and strings."""
    out: list[str] = []
    index = 0
    block_depth = 0
    in_string = False
    escaped = False
    while index < len(source):
        char = source[index]
        pair = source[index : index + 2]
        if block_depth:
            if pair == "/-":
                block_depth += 1
                out.extend((" ", " "))
                index += 2
            elif pair == "-/":
                block_depth -= 1
                out.extend((" ", " "))
                index += 2
            else:
                out.append("\n" if char == "\n" else " ")
                index += 1
            continue
        if in_string:
            out.append("\n" if char == "\n" else " ")
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
            index += 1
            continue
        if pair == "--":
            while index < len(source) and source[index] != "\n":
                out.append(" ")
                index += 1
            continue
        if pair == "/-":
            block_depth = 1
            out.extend((" ", " "))
            index += 2
            continue
        if char == '"':
            in_string = True
            out.append(" ")
            index += 1
            continue
        out.append(char)
        index += 1
    return "".join(out)


def location(source: str, start: int) -> tuple[int, int]:
    line = source.count("\n", 0, start) + 1
    column = start - source.rfind("\n", 0, start)
    return line, column


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json", action="store_true", help="emit machine-readable output"
    )
    args = parser.parse_args()

    violations: list[dict[str, object]] = []
    reviewed_variables: list[dict[str, object]] = []
    scanned = 0
    for relative in RETIRED_MODULE_PATHS:
        if (ROOT / relative).exists():
            violations.append(
                {
                    "file": str(relative),
                    "line": 1,
                    "column": 1,
                    "kind": "retired legacy module is present in the live tree",
                    "token": str(relative),
                }
            )
    for path in lean_files():
        scanned += 1
        relative = path.relative_to(ROOT)
        source = path.read_text(encoding="utf-8")
        code = strip_comments_and_strings(source)
        for match in RETIRED_IMPORT.finditer(code):
            line, column = location(code, match.start())
            violations.append(
                {
                    "file": str(relative),
                    "line": line,
                    "column": column,
                    "kind": "import of a retired legacy module",
                    "token": match.group(0).strip(),
                }
            )
        checks = (
            ("hard-stop token", HARD_STOP),
            ("unreviewed classical escape", CLASSICAL_ESCAPE),
            ("runtime proof escape", RUNTIME_PROOF_ESCAPE),
        )
        for kind, pattern in checks:
            for match in pattern.finditer(code):
                line, column = location(code, match.start())
                violations.append(
                    {
                        "file": str(relative),
                        "line": line,
                        "column": column,
                        "kind": kind,
                        "token": match.group(0),
                    }
                )
        if relative != AXIOM_REPORT:
            for match in PRINT_COMMAND.finditer(code):
                line, column = location(code, match.start())
                violations.append(
                    {
                        "file": str(relative),
                        "line": line,
                        "column": column,
                        "kind": "#print outside the pinned axiom report",
                        "token": match.group(0),
                    }
                )
        for match in VARIABLE_DECL.finditer(code):
            line, column = location(code, match.start())
            record = {
                "file": str(relative),
                "line": line,
                "column": column,
                "declaration": " ".join(match.group(0).split()),
            }
            reviewed_variables.append(record)
            normalized = " ".join(match.group(0).split())
            if (str(relative), normalized) not in ALLOWED_VARIABLE_DECLARATIONS:
                violations.append(
                    {
                        **record,
                        "kind": "top-level variable declaration is not in the exact allowlist",
                        "token": match.group(0).strip(),
                    }
                )

    report = {
        "schema": "rnt-light.lean-surface-audit.v1",
        "lean_files_scanned": scanned,
        "violations": violations,
        "reviewed_top_level_variables": reviewed_variables,
        "permitted_kernel_axioms": ["propext", "Classical.choice", "Quot.sound"],
        "axiom_regression_file": str(AXIOM_REPORT),
    }
    if args.json:
        print(json.dumps(report, sort_keys=True, separators=(",", ":")))
    elif violations:
        for item in violations:
            print(
                f"{item['file']}:{item['line']}:{item['column']}: "
                f"{item['kind']}: {item['token']}",
                file=sys.stderr,
            )
    else:
        print(
            "Lean surface audit passed: "
            f"{scanned} files; no holes, project axioms, unsafe/meta escapes, "
            "or unreviewed proposition variables."
        )
        for item in reviewed_variables:
            print(
                "Reviewed parametric declaration: "
                f"{item['file']}:{item['line']}: {item['declaration']}"
            )
    return 1 if violations else 0


if __name__ == "__main__":
    raise SystemExit(main())
