#!/usr/bin/env python3
"""Aggregate fail-closed static analysis for every published code surface."""

from __future__ import annotations

import ast
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tokenize
from collections.abc import Callable, Sequence
from importlib import metadata
from typing import NoReturn, TypeAlias


ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPECTED_RUFF_VERSION = "ruff 0.16.4"
EXPECTED_PYRIGHT_VERSION = "pyright 1.1.411"
EXPECTED_ACTIONLINT_VERSION = "1.7.12"
EXPECTED_SHELLCHECK_VERSION = "0.11.0"
EXPECTED_JSONSCHEMA_VERSION = "4.26.0"
EXPECTED_JSON_SCHEMA_DRAFT = "https://json-schema.org/draft/2020-12/schema"
VENV_BIN = ROOT / ".venv" / "bin"
TOOLS_BIN = ROOT / ".tools" / "bin"
RESPONSE_SCHEMA = (
    ROOT / "benchmarks" / "schema" / "response-jet-benchmark-v1.schema.json"
)
STAR_SCHEMA = ROOT / "benchmarks" / "schema" / "star-response-benchmark-v1.schema.json"
STAR_ARTIFACT = ROOT / "artifacts" / "star-response-benchmark-v1.json"
RESPONSE_RUNNER = ROOT / "benchmarks" / "response_jet_reference.py"
STAR_RUNNER = ROOT / "benchmarks" / "star" / "run_star_benchmark.py"
LEAN_ENTRYPOINTS = (
    "RNT.lean",
    "RNTTest.lean",
    "RNTLint.lean",
    "Main.lean",
    "docs/READMEExamples.lean",
)
EXPECTED_CPP_SURFACE = ("benchmarks/star/star_benchmark.cpp",)
CPP_PATTERNS = ("*.c", "*.cc", "*.cpp", "*.cxx", "*.h", "*.hh", "*.hpp", "*.hxx")
SHELL_PATTERNS = ("*.sh", "*.bash", "*.zsh")
LEAN_IMPORT = re.compile(r"(?m)^[ \t]*import[ \t]+([A-Za-z_][A-Za-z0-9_'.]*)[ \t]*$")
SCHEMA_KEYWORDS = {
    "$defs",
    "$id",
    "$ref",
    "$schema",
    "additionalProperties",
    "allOf",
    "const",
    "enum",
    "items",
    "maxItems",
    "minItems",
    "minProperties",
    "minimum",
    "oneOf",
    "pattern",
    "prefixItems",
    "properties",
    "required",
    "title",
    "type",
}
SCHEMA_MAP_KEYWORDS = {"$defs", "properties"}
SCHEMA_ARRAY_KEYWORDS = {"allOf", "oneOf", "prefixItems"}
SCHEMA_SINGLE_KEYWORDS = {"additionalProperties", "items"}


class StaticAnalysisError(RuntimeError):
    """The repository does not satisfy its declared static-analysis law."""


Layer = tuple[str, Callable[[], None]]
JsonValue: TypeAlias = (
    str | int | float | bool | None | dict[str, "JsonValue"] | list["JsonValue"]
)


def fail(message: str) -> NoReturn:
    raise StaticAnalysisError(message)


def expect_object(value: object, label: str) -> dict[str, object]:
    if not isinstance(value, dict):
        fail(f"{label} is not a JSON object")
    return value


def expect_array(value: object, label: str) -> list[object]:
    if not isinstance(value, list):
        fail(f"{label} is not a JSON array")
    return value


def expect_int(value: object, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        fail(f"{label} is not an integer")
    return value


def tool_path(directory: pathlib.Path, name: str) -> pathlib.Path:
    path = directory / name
    if not path.is_file():
        fail(f"{name} not found at {path}; run the pinned lint-tool bootstrap")
    return path


def run_process(argv: Sequence[str]) -> subprocess.CompletedProcess[str]:
    environment = os.environ.copy()
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONWARNINGS"] = "error"
    return subprocess.run(
        argv,
        cwd=ROOT,
        env=environment,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def run_captured(
    argv: Sequence[str], *, label: str
) -> subprocess.CompletedProcess[str]:
    completed = run_process(argv)
    if completed.returncode != 0:
        output = (completed.stdout + completed.stderr).strip()
        fail(f"{label} failed with exit code {completed.returncode}\n{output}")
    return completed


def require_exact_version(path: pathlib.Path, expected: str) -> None:
    completed = run_captured(
        (str(path), "--version"), label=f"{path.name} version check"
    )
    actual = (completed.stdout + completed.stderr).strip()
    if actual != expected:
        fail(f"{path.name} version is {actual!r}, expected {expected!r}")


def tracked_files(*patterns: str) -> tuple[str, ...]:
    completed = run_captured(
        ("git", "ls-files", "-z", "--", *patterns),
        label=f"tracked-file inventory for {', '.join(patterns)}",
    )
    return tuple(path for path in completed.stdout.split("\0") if path)


def repository_files(*patterns: str) -> tuple[str, ...]:
    completed = run_captured(
        (
            "git",
            "ls-files",
            "-z",
            "--cached",
            "--others",
            "--exclude-standard",
            "--",
            *patterns,
        ),
        label=f"repository-file inventory for {', '.join(patterns)}",
    )
    return tuple(sorted(set(path for path in completed.stdout.split("\0") if path)))


def strip_lean_comments_and_strings(source: str) -> str:
    """Erase nested comments and strings while preserving line boundaries."""
    output: list[str] = []
    index = 0
    block_depth = 0
    in_string = False
    escaped = False
    while index < len(source):
        character = source[index]
        pair = source[index : index + 2]
        if block_depth:
            if pair == "/-":
                block_depth += 1
                output.extend((" ", " "))
                index += 2
            elif pair == "-/":
                block_depth -= 1
                output.extend((" ", " "))
                index += 2
            else:
                output.append("\n" if character == "\n" else " ")
                index += 1
            continue
        if in_string:
            output.append("\n" if character == "\n" else " ")
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == '"':
                in_string = False
            index += 1
            continue
        if pair == "--":
            while index < len(source) and source[index] != "\n":
                output.append(" ")
                index += 1
            continue
        if pair == "/-":
            block_depth = 1
            output.extend((" ", " "))
            index += 2
            continue
        if character == '"':
            in_string = True
            output.append(" ")
            index += 1
            continue
        output.append(character)
        index += 1
    return "".join(output)


def lean_module_name(relative: str) -> str:
    return str(pathlib.PurePosixPath(relative).with_suffix("")).replace("/", ".")


def unreachable_lean_sources(
    graph: dict[str, tuple[str, ...]], roots: Sequence[str]
) -> tuple[str, ...]:
    missing_roots = sorted(set(roots) - graph.keys())
    if missing_roots:
        fail("Lean source inventory lacks entrypoints: " + ", ".join(missing_roots))
    reachable: set[str] = set()
    pending = list(roots)
    while pending:
        current = pending.pop()
        if current in reachable:
            continue
        reachable.add(current)
        pending.extend(graph[current])
    return tuple(sorted(set(graph) - reachable))


def check_source_inventory() -> None:
    lean_files = repository_files("*.lean")
    if "lakefile.lean" not in lean_files:
        fail("Lean source inventory lacks lakefile.lean")
    compiled_lean = tuple(path for path in lean_files if path != "lakefile.lean")
    module_paths = {lean_module_name(path): path for path in compiled_lean}
    if len(module_paths) != len(compiled_lean):
        fail("two Lean source paths map to the same module name")
    graph: dict[str, tuple[str, ...]] = {}
    for relative in compiled_lean:
        try:
            source = (ROOT / relative).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            fail(f"cannot read Lean source {relative}: {error}")
        code = strip_lean_comments_and_strings(source)
        local_imports = tuple(
            module_paths[module]
            for module in LEAN_IMPORT.findall(code)
            if module in module_paths
        )
        graph[relative] = local_imports
    unreachable = unreachable_lean_sources(graph, LEAN_ENTRYPOINTS)
    if unreachable:
        fail(
            "Lean sources are outside all warning-clean entrypoints: "
            + ", ".join(unreachable)
        )

    cpp_files = repository_files(*CPP_PATTERNS)
    if cpp_files != EXPECTED_CPP_SURFACE:
        fail(
            "C/C++ inventory differs from the canonical compile surface: "
            f"found={cpp_files!r}, expected={EXPECTED_CPP_SURFACE!r}"
        )
    python_files = repository_files("*.py", "*.pyi")
    if not python_files:
        fail("Python source inventory is empty")
    shell_files = repository_files(*SHELL_PATTERNS)
    workflows = repository_files(".github/workflows/*.yml", ".github/workflows/*.yaml")
    if not workflows:
        fail("workflow source inventory is empty")
    print(
        "Source inventory: PASS "
        f"({len(compiled_lean)} compiled Lean, {len(python_files)} Python, "
        f"{len(cpp_files)} C/C++, {len(shell_files)} shell, {len(workflows)} workflow)"
    )


def python_escape_findings(source: str, *, label: str) -> list[str]:
    findings: list[str] = []
    try:
        tree = ast.parse(source, filename=label)
    except SyntaxError as error:
        fail(f"cannot parse {label} for the Python escape audit: {error}")
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == "typing":
            for alias in node.names:
                if alias.name == "Any":
                    findings.append(f"{label}:{node.lineno}: imports typing.Any")
        if (
            isinstance(node, ast.Attribute)
            and node.attr == "Any"
            and isinstance(node.value, ast.Name)
            and node.value.id == "typing"
        ):
            findings.append(f"{label}:{node.lineno}: references typing.Any")
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for token in tokens:
            if token.type != tokenize.COMMENT:
                continue
            normalized = "".join(token.string.lower().split())
            if "noqa" in normalized:
                findings.append(
                    f"{label}:{token.start[0]}: contains a noqa suppression"
                )
            if "type:ignore" in normalized:
                findings.append(
                    f"{label}:{token.start[0]}: contains a type-ignore suppression"
                )
            if "pyright:ignore" in normalized:
                findings.append(
                    f"{label}:{token.start[0]}: contains a Pyright suppression"
                )
    except tokenize.TokenError as error:
        fail(f"cannot tokenize {label} for the Python escape audit: {error}")
    return findings


def check_python_escapes() -> None:
    python_files = repository_files("*.py", "*.pyi")
    findings: list[str] = []
    for relative in python_files:
        path = ROOT / relative
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            fail(f"cannot read Python source {relative}: {error}")
        findings.extend(python_escape_findings(source, label=relative))
    if findings:
        fail("forbidden Python escape hatches found\n" + "\n".join(findings))
    print(
        f"Python escape audit: PASS ({len(python_files)} files, zero suppressions or Any)"
    )


def validate_pyright_report(report: object, *, expected_files: int) -> None:
    report_object = expect_object(report, "pyright report")
    diagnostics = expect_array(
        report_object.get("generalDiagnostics"), "pyright diagnostics"
    )
    summary = expect_object(report_object.get("summary"), "pyright summary")
    blocking: list[dict[str, object]] = []
    for index, raw_item in enumerate(diagnostics):
        item = expect_object(raw_item, f"pyright diagnostic {index}")
        severity = item.get("severity")
        if severity in {"error", "warning"}:
            blocking.append(item)
    analyzed = expect_int(summary.get("filesAnalyzed"), "pyright filesAnalyzed")
    if analyzed != expected_files:
        fail(
            f"pyright analyzed {analyzed} files, expected all {expected_files} tracked files"
        )
    errors = expect_int(summary.get("errorCount"), "pyright errorCount")
    warnings = expect_int(summary.get("warningCount"), "pyright warningCount")
    if errors != 0 or warnings != 0 or blocking:
        preview = json.dumps(blocking[:10], sort_keys=True, ensure_ascii=False)
        fail(
            "pyright reported blocking diagnostics: "
            f"errors={errors}, warnings={warnings}, records={len(blocking)}\n{preview}"
        )


def check_ruff() -> None:
    ruff = tool_path(VENV_BIN, "ruff")
    require_exact_version(ruff, EXPECTED_RUFF_VERSION)
    python_files = repository_files("*.py", "*.pyi")
    if not python_files:
        fail("Ruff coverage inventory is empty")
    completed = run_process(
        (
            str(ruff),
            "check",
            "--no-cache",
            "--output-format",
            "json",
            "--config",
            str(ROOT / "ruff.toml"),
            *python_files,
        )
    )
    try:
        findings = expect_array(json.loads(completed.stdout), "Ruff report")
    except json.JSONDecodeError as error:
        fail(f"Ruff did not emit parseable JSON: {error}; stderr={completed.stderr!r}")
    if completed.returncode != 0 or findings or completed.stderr:
        fail(
            f"Ruff failed with {len(findings)} findings and exit code {completed.returncode}\n"
            f"{completed.stdout}{completed.stderr}"
        )
    print(f"Ruff: PASS ({len(python_files)} repository Python files, zero findings)")


def check_ruff_format() -> None:
    ruff = tool_path(VENV_BIN, "ruff")
    require_exact_version(ruff, EXPECTED_RUFF_VERSION)
    python_files = repository_files("*.py", "*.pyi")
    if not python_files:
        fail("Ruff format coverage inventory is empty")
    completed = run_process(
        (
            str(ruff),
            "format",
            "--check",
            "--no-cache",
            "--config",
            str(ROOT / "ruff.toml"),
            *python_files,
        )
    )
    if completed.returncode != 0:
        output = (completed.stdout + completed.stderr).strip()
        fail(
            f"Ruff format check failed with exit code {completed.returncode}\n{output}"
        )
    print(f"Ruff format: PASS ({len(python_files)} files)")


def check_pyright() -> None:
    pyright = tool_path(VENV_BIN, "pyright")
    require_exact_version(pyright, EXPECTED_PYRIGHT_VERSION)
    python_files = repository_files("*.py", "*.pyi")
    if not python_files:
        fail("Pyright coverage inventory is empty")
    completed = run_process(
        (
            str(pyright),
            "--project",
            str(ROOT / "pyrightconfig.json"),
            "--outputjson",
            *python_files,
        )
    )
    try:
        report: object = json.loads(completed.stdout)
    except json.JSONDecodeError as error:
        fail(
            f"Pyright did not emit parseable JSON: {error}; stderr={completed.stderr!r}"
        )
    validate_pyright_report(report, expected_files=len(python_files))
    if completed.returncode != 0:
        fail(
            f"Pyright exited with {completed.returncode} despite a clean parsed report"
        )
    if completed.stderr:
        fail(f"Pyright emitted unexpected stderr: {completed.stderr.strip()}")
    print(f"Pyright: PASS ({len(python_files)} files, zero errors and warnings)")


def check_cpp() -> None:
    completed = run_captured(
        (sys.executable, "-m", "benchmarks.star.run_star_benchmark", "--compile-only"),
        label="canonical C++17 warning-clean compilation",
    )
    if completed.stdout or completed.stderr:
        fail("canonical C++17 compile-only path emitted unexpected output")
    print("C++17: PASS (canonical compiler contract, warnings are errors)")


def reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            fail(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def reject_nonfinite_json(value: str) -> NoReturn:
    fail(f"non-standard non-finite JSON number {value!r}")


def narrow_json(value: object, *, label: str) -> JsonValue:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, list):
        return [narrow_json(item, label=f"{label}[]") for item in value]
    if isinstance(value, dict):
        narrowed: dict[str, JsonValue] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                fail(f"{label} contains a non-string object key")
            narrowed[key] = narrow_json(item, label=f"{label}.{key}")
        return narrowed
    fail(f"{label} contains a non-JSON runtime value")


def parse_json_text(text: str, *, label: str) -> JsonValue:
    try:
        decoded: object = json.loads(
            text,
            object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_nonfinite_json,
        )
    except json.JSONDecodeError as error:
        fail(f"invalid JSON in {label}: {error}")
    return narrow_json(decoded, label=label)


def parse_json_file(path: pathlib.Path) -> JsonValue:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        fail(f"cannot read UTF-8 JSON {path.relative_to(ROOT)}: {error}")
    return parse_json_text(text, label=str(path.relative_to(ROOT)))


def check_json() -> None:
    paths = repository_files("*.json")
    if not paths:
        fail("JSON coverage inventory is empty")
    for relative in paths:
        parse_json_file(ROOT / relative)
    print(
        f"JSON: PASS ({len(paths)} repository files; UTF-8, duplicate keys, and non-finite numbers checked)"
    )


def audit_schema_keywords(schema: object, *, label: str, root: bool = True) -> None:
    if isinstance(schema, bool):
        return
    schema_object = expect_object(schema, label)
    if root and schema_object.get("$schema") != EXPECTED_JSON_SCHEMA_DRAFT:
        fail(f"{label} does not declare the exact Draft 2020-12 metaschema")
    unknown = sorted(set(schema_object) - SCHEMA_KEYWORDS)
    if unknown:
        fail(f"{label} contains unknown JSON Schema keywords: {', '.join(unknown)}")
    for keyword in SCHEMA_MAP_KEYWORDS:
        value = schema_object.get(keyword)
        if value is None:
            continue
        subschemas = expect_object(value, f"{label}.{keyword}")
        for name, subschema in subschemas.items():
            audit_schema_keywords(
                subschema, label=f"{label}.{keyword}.{name}", root=False
            )
    for keyword in SCHEMA_ARRAY_KEYWORDS:
        value = schema_object.get(keyword)
        if value is None:
            continue
        subschemas = expect_array(value, f"{label}.{keyword}")
        for index, subschema in enumerate(subschemas):
            audit_schema_keywords(
                subschema, label=f"{label}.{keyword}[{index}]", root=False
            )
    for keyword in SCHEMA_SINGLE_KEYWORDS:
        value = schema_object.get(keyword)
        if value is not None:
            audit_schema_keywords(value, label=f"{label}.{keyword}", root=False)


def check_json_schema() -> None:
    try:
        from jsonschema.exceptions import SchemaError, ValidationError
        from jsonschema.validators import validator_for
    except ImportError as error:
        fail(f"jsonschema is unavailable in the pinned lint environment: {error}")
    try:
        actual_version = metadata.version("jsonschema")
    except metadata.PackageNotFoundError as error:
        fail(f"jsonschema distribution metadata is unavailable: {error}")
    if actual_version != EXPECTED_JSONSCHEMA_VERSION:
        fail(
            f"jsonschema version is {actual_version!r}, "
            f"expected {EXPECTED_JSONSCHEMA_VERSION!r}"
        )

    response_schema = expect_object(parse_json_file(RESPONSE_SCHEMA), "response schema")
    star_schema = expect_object(parse_json_file(STAR_SCHEMA), "star schema")
    audit_schema_keywords(response_schema, label="response schema")
    audit_schema_keywords(star_schema, label="star schema")
    response_report = run_captured(
        (sys.executable, str(RESPONSE_RUNNER)),
        label="response report generation for schema validation",
    )
    response_instance = parse_json_text(
        response_report.stdout, label="fresh response report"
    )
    star_instance = parse_json_file(STAR_ARTIFACT)
    try:
        for schema, instance in (
            (response_schema, response_instance),
            (star_schema, star_instance),
        ):
            validator_class = validator_for(schema)
            validator_class.check_schema(schema)
            validator_class(schema).validate(instance)
    except (SchemaError, ValidationError) as error:
        fail(f"Draft 2020-12 JSON Schema validation failed: {error}")
    print("JSON Schema: PASS (metaschemas and current instances)")


def shellcheck_version(path: pathlib.Path) -> str:
    completed = run_captured((str(path), "--version"), label="ShellCheck version check")
    for line in completed.stdout.splitlines():
        if line.startswith("version: "):
            return line.removeprefix("version: ").strip()
    fail("ShellCheck version output lacks a version field")


def check_workflows() -> None:
    actionlint = tool_path(TOOLS_BIN, "actionlint")
    shellcheck = tool_path(TOOLS_BIN, "shellcheck")
    actionlint_output = run_captured(
        (str(actionlint), "-version"), label="actionlint version check"
    ).stdout.splitlines()
    if not actionlint_output:
        fail("actionlint version output is empty")
    actionlint_version = actionlint_output[0].strip()
    if actionlint_version != EXPECTED_ACTIONLINT_VERSION:
        fail(
            f"actionlint version is {actionlint_version!r}, "
            f"expected {EXPECTED_ACTIONLINT_VERSION!r}"
        )
    actual_shellcheck = shellcheck_version(shellcheck)
    if actual_shellcheck != EXPECTED_SHELLCHECK_VERSION:
        fail(
            f"ShellCheck version is {actual_shellcheck!r}, "
            f"expected {EXPECTED_SHELLCHECK_VERSION!r}"
        )
    workflows = repository_files(".github/workflows/*.yml", ".github/workflows/*.yaml")
    if not workflows:
        fail("workflow coverage inventory is empty")
    completed = run_captured(
        (
            str(actionlint),
            "-no-color",
            f"-shellcheck={shellcheck}",
            *workflows,
        ),
        label="GitHub Actions and embedded-shell lint",
    )
    if completed.stdout or completed.stderr:
        fail("workflow lint succeeded but emitted diagnostics")
    shell_files = repository_files(*SHELL_PATTERNS)
    if shell_files:
        completed = run_captured(
            (str(shellcheck), "--severity=style", *shell_files),
            label="standalone shell lint",
        )
        if completed.stdout or completed.stderr:
            fail("standalone ShellCheck succeeded but emitted diagnostics")
    print(
        f"GitHub Actions/shell: PASS ({len(workflows)} workflows, "
        f"{len(shell_files)} standalone scripts; actionlint + ShellCheck)"
    )


def default_layers() -> tuple[Layer, ...]:
    return (
        ("Source inventory", check_source_inventory),
        ("Ruff", check_ruff),
        ("Ruff format", check_ruff_format),
        ("Pyright", check_pyright),
        ("Python escape audit", check_python_escapes),
        ("C++17", check_cpp),
        ("JSON", check_json),
        ("JSON Schema", check_json_schema),
        ("GitHub Actions", check_workflows),
    )


def evaluate_layers(layers: Sequence[Layer]) -> list[str]:
    failures: list[str] = []
    for name, check in layers:
        try:
            check()
        except (StaticAnalysisError, OSError, subprocess.SubprocessError) as error:
            failures.append(f"{name}: {error}")
    return failures


def main() -> int:
    failures = evaluate_layers(default_layers())
    if failures:
        print("Repository static analysis: FAIL", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1
    print("Repository static analysis: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
