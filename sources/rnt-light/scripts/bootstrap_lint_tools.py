#!/usr/bin/env python3
"""Install pinned actionlint and ShellCheck binaries after SHA-256 verification."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import io
import pathlib
import platform
import subprocess
import sys
import tarfile
import urllib.error
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parents[1]
DESTINATION = ROOT / ".tools" / "bin"


@dataclass(frozen=True)
class ArchiveSpec:
    url: str
    sha256: str
    member: str


ACTIONLINT_BASE = "https://github.com/rhysd/actionlint/releases/download/v1.7.12"
SHELLCHECK_BASE = "https://github.com/koalaman/shellcheck/releases/download/v0.11.0"
SPECS: dict[tuple[str, str], dict[str, ArchiveSpec]] = {
    ("darwin", "arm64"): {
        "actionlint": ArchiveSpec(
            f"{ACTIONLINT_BASE}/actionlint_1.7.12_darwin_arm64.tar.gz",
            "aba9ced2dee8d27fecca3dc7feb1a7f9a52caefa1eb46f3271ea66b6e0e6953f",
            "actionlint",
        ),
        "shellcheck": ArchiveSpec(
            f"{SHELLCHECK_BASE}/shellcheck-v0.11.0.darwin.aarch64.tar.xz",
            "56affdd8de5527894dca6dc3d7e0a99a873b0f004d7aabc30ae407d3f48b0a79",
            "shellcheck-v0.11.0/shellcheck",
        ),
    },
    ("darwin", "x86_64"): {
        "actionlint": ArchiveSpec(
            f"{ACTIONLINT_BASE}/actionlint_1.7.12_darwin_amd64.tar.gz",
            "5b44c3bc2255115c9b69e30efc0fecdf498fdb63c5d58e17084fd5f16324c644",
            "actionlint",
        ),
        "shellcheck": ArchiveSpec(
            f"{SHELLCHECK_BASE}/shellcheck-v0.11.0.darwin.x86_64.tar.xz",
            "3c89db4edcab7cf1c27bff178882e0f6f27f7afdf54e859fa041fca10febe4c6",
            "shellcheck-v0.11.0/shellcheck",
        ),
    },
    ("linux", "x86_64"): {
        "actionlint": ArchiveSpec(
            f"{ACTIONLINT_BASE}/actionlint_1.7.12_linux_amd64.tar.gz",
            "8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8",
            "actionlint",
        ),
        "shellcheck": ArchiveSpec(
            f"{SHELLCHECK_BASE}/shellcheck-v0.11.0.linux.x86_64.tar.xz",
            "8c3be12b05d5c177a04c29e3c78ce89ac86f1595681cab149b65b97c4e227198",
            "shellcheck-v0.11.0/shellcheck",
        ),
    },
    ("linux", "aarch64"): {
        "actionlint": ArchiveSpec(
            f"{ACTIONLINT_BASE}/actionlint_1.7.12_linux_arm64.tar.gz",
            "325e971b6ba9bfa504672e29be93c24981eeb1c07576d730e9f7c8805afff0c6",
            "actionlint",
        ),
        "shellcheck": ArchiveSpec(
            f"{SHELLCHECK_BASE}/shellcheck-v0.11.0.linux.aarch64.tar.xz",
            "12b331c1d2db6b9eb13cfca64306b1b157a86eb69db83023e261eaa7e7c14588",
            "shellcheck-v0.11.0/shellcheck",
        ),
    },
}


def platform_key() -> tuple[str, str]:
    system = platform.system().lower()
    machine = platform.machine().lower()
    aliases = {"amd64": "x86_64", "arm64": "arm64" if system == "darwin" else "aarch64"}
    return system, aliases.get(machine, machine)


def download(spec: ArchiveSpec) -> bytes:
    request = urllib.request.Request(
        spec.url, headers={"User-Agent": "RNT-LIGHT-lint-bootstrap/1"}
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            payload = response.read()
    except (OSError, urllib.error.URLError) as error:
        raise RuntimeError(f"download failed for {spec.url}: {error}") from error
    actual = hashlib.sha256(payload).hexdigest()
    if actual != spec.sha256:
        raise RuntimeError(
            f"archive digest mismatch for {spec.url}: obtained {actual}, expected {spec.sha256}"
        )
    return payload


def install(name: str, spec: ArchiveSpec) -> None:
    payload = download(spec)
    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:*") as archive:
        member = archive.getmember(spec.member)
        source = archive.extractfile(member)
        if source is None or not member.isfile():
            raise RuntimeError(f"archive member {spec.member!r} is not a regular file")
        executable = source.read()
    destination = DESTINATION / name
    temporary = destination.with_suffix(".tmp")
    temporary.write_bytes(executable)
    temporary.chmod(0o755)
    temporary.replace(destination)


def verify_executable(name: str) -> None:
    destination = DESTINATION / name
    completed = subprocess.run(
        (str(destination), "-version" if name == "actionlint" else "--version"),
        cwd=ROOT,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            f"installed {name} failed its version probe: {completed.stdout}{completed.stderr}"
        )


def main() -> int:
    key = platform_key()
    specs = SPECS.get(key)
    if specs is None:
        supported = ", ".join(
            f"{system}/{machine}" for system, machine in sorted(SPECS)
        )
        raise SystemExit(
            f"unsupported lint-tool platform {key[0]}/{key[1]}; supported: {supported}"
        )
    DESTINATION.mkdir(parents=True, exist_ok=True)
    for name, spec in specs.items():
        install(name, spec)
        verify_executable(name)
        print(f"installed verified {name}: {DESTINATION / name}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as error:
        print(f"lint-tool bootstrap failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
