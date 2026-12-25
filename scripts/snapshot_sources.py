#!/usr/bin/env python3
"""Snapshot public evidence for the SOTA RESEARCH audit.

Fetches sotaresearch.org pages/assets and GitHub API metadata into
sources/, recording URL, UTC fetch time, HTTP status, and SHA-256.
Read-only: no writes to the audited site or repository.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "sources" / "site"
GITHUB = ROOT / "sources" / "github"
OWNER = "continuable-intelligence"
REPO = "continuable-intelligence-mathematical-results"
PINNED = "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"

PAGES = [
    "index.html",
    "about.html",
    "catalogue.html",
    "invitation.html",
    "contact.html",
]
ASSETS = [
    "assets/catalogue.css",
    "assets/compare.css",
    "assets/equations.css",
    "assets/papers.css",
    "assets/reading.css",
    "assets/site.css",
    "assets/visits.css",
    "assets/ring.svg",
    "assets/actions.js",
    "assets/catalogue.js",
    "assets/compare.js",
    "assets/equations.js",
    "assets/fields.js",
    "assets/papers.js",
    "assets/publication.js",
    "assets/reader.js",
    "assets/relations.js",
    "assets/results.js",
    "assets/visits.js",
    "assets/swarm.js",
]
EXTRAS = [
    "robots.txt",
    "sitemap.xml",
    "favicon.ico",
    ".well-known/security.txt",
]
BASE = "https://sotaresearch.org/"


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch(url: str, out: Path, manifest: list[dict], records_dir: Path) -> None:
    rec = {"url": url, "fetched_at": now()}
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (audit-sota; evidence snapshot)",
                "Accept": "*/*",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
            rec["status"] = resp.status
            rec["headers"] = dict(resp.headers.items())
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(body)
            rec["bytes"] = len(body)
            rec["sha256"] = sha256(body)
            rec["saved_as"] = str(out.relative_to(ROOT))
    except urllib.error.HTTPError as exc:
        rec["status"] = exc.code
        rec["error"] = str(exc)
    except Exception as exc:  # network errors recorded, never hidden
        rec["error"] = f"{type(exc).__name__}: {exc}"
    manifest.append(rec)
    print(f"{rec.get('status', 'ERR')} {url} -> {rec.get('bytes', rec.get('error'))}")


def gh(*args: str) -> str:
    proc = subprocess.run(
        ["gh", *args], capture_output=True, text=True, check=False
    )
    if proc.returncode != 0:
        return json.dumps(
            {"error": proc.stderr.strip(), "gh_args": list(args)}
        )
    return proc.stdout


def gh_save(name: str, endpoint: str, *extra: str) -> None:
    out = GITHUB / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(gh("api", endpoint, *extra))
    print(f"gh {name}: {out.stat().st_size} bytes")


def main() -> int:
    SITE.mkdir(parents=True, exist_ok=True)
    GITHUB.mkdir(parents=True, exist_ok=True)
    records_dir = ROOT / "sources"
    manifest: list[dict] = []

    for page in PAGES:
        fetch(BASE + page, SITE / page, manifest, records_dir)
    for asset in ASSETS:
        fetch(BASE + asset, SITE / asset, manifest, records_dir)
    for extra in EXTRAS:
        fetch(BASE + extra, SITE / extra, manifest, records_dir)

    # Network / transport provenance (public infrastructure only).
    net: dict[str, object] = {
        "fetched_at": now(),
        "base_url": BASE,
        "dns": subprocess.run(
            ["dig", "+short", "sotaresearch.org", "A"], capture_output=True, text=True
        ).stdout,
        "dns_aaaa": subprocess.run(
            ["dig", "+short", "sotaresearch.org", "AAAA"], capture_output=True, text=True
        ).stdout,
        "ns": subprocess.run(
            ["dig", "+short", "sotaresearch.org", "NS"], capture_output=True, text=True
        ).stdout,
        "mx": subprocess.run(
            ["dig", "+short", "sotaresearch.org", "MX"], capture_output=True, text=True
        ).stdout,
        "txt": subprocess.run(
            ["dig", "+short", "sotaresearch.org", "TXT"], capture_output=True, text=True
        ).stdout,
        "whois": subprocess.run(
            ["whois", "sotaresearch.org"], capture_output=True, text=True, timeout=30
        ).stdout,
        "tls": subprocess.run(
            [
                "bash",
                "-lc",
                "echo | openssl s_client -servername sotaresearch.org -connect sotaresearch.org:443 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName",
            ],
            capture_output=True,
            text=True,
            timeout=30,
        ).stdout,
    }
    (SITE / "network.txt").write_text(
        "\n\n".join(f"## {k}\n{v}" for k, v in net.items())
    )
    fetch(
        "https://sotaresearch-org.web.app/catalogue.html",
        SITE / "hosting.web.app" / "catalogue.html",
        manifest,
        records_dir,
    )

    (SITE / "MANIFEST.json").write_text(
        json.dumps(
            {
                "site": "https://sotaresearch.org",
                "fetched_at": now(),
                "files": manifest,
            },
            indent=2,
        )
        + "\n"
    )

    # GitHub repository state (public API through authenticated gh).
    gh_save("repo.json", f"repos/{OWNER}/{REPO}")
    gh_save("contributors.json", f"repos/{OWNER}/{REPO}/contributors?per_page=100")
    gh_save("branches.json", f"repos/{OWNER}/{REPO}/branches?per_page=100")
    gh_save("tags.json", f"repos/{OWNER}/{REPO}/tags?per_page=100")
    gh_save("releases.json", f"repos/{OWNER}/{REPO}/releases?per_page=100")
    gh_save("issues.json", f"repos/{OWNER}/{REPO}/issues?state=all&per_page=100")
    gh_save("pulls.json", f"repos/{OWNER}/{REPO}/pulls?state=all&per_page=100")
    gh_save("commits.json", f"repos/{OWNER}/{REPO}/commits?per_page=100")
    gh_save("workflows.json", f"repos/{OWNER}/{REPO}/actions/workflows")
    gh_save(
        "workflow_runs.json",
        f"repos/{OWNER}/{REPO}/actions/runs?per_page=100",
    )
    gh_save(
        "workflow_file_lean.yml",
        f"repos/{OWNER}/{REPO}/contents/.github/workflows/lean.yml?ref={PINNED}",
        "-H",
        "Accept: application/vnd.github.raw",
    )
    gh_save(
        "pinned_commit.json",
        f"repos/{OWNER}/{REPO}/commits/{PINNED}",
    )

    # Per-run jobs for all observed runs, saved individually.
    runs_path = GITHUB / "workflow_runs.json"
    jobs_dir = GITHUB / "jobs"
    jobs_dir.mkdir(exist_ok=True)
    try:
        runs = json.loads(runs_path.read_text()).get("workflow_runs", [])
    except Exception:
        runs = []
    for run in runs:
        rid = run["id"]
        out = jobs_dir / f"{rid}.json"
        out.write_text(
            gh(
                "api",
                f"repos/{OWNER}/{REPO}/actions/runs/{rid}/jobs?per_page=100",
            )
        )
    print(f"jobs saved for {len(runs)} runs")

    # Logs for the decisive recent runs (latest, failing, last successful, withdrawal).
    logs_dir = GITHUB / "logs"
    logs_dir.mkdir(exist_ok=True)
    log_ids = []
    for run in runs:
        if run["id"] in {
            51438228280,
            51430986641,
            50964215943,
            50927171072,
            48877345746,
            48856044837,
            46982714685,
        }:
            log_ids.append(run["id"])
    manifest_logs = []
    for rid in log_ids:
        target = logs_dir / f"run-{rid}.log"
        proc = subprocess.run(
            ["gh", "run", "view", str(rid), "--repo", f"{OWNER}/{REPO}", "--log"],
            capture_output=True,
            text=True,
            timeout=180,
        )
        target.write_text(proc.stdout + ("\n---STDERR---\n" + proc.stderr if proc.stderr else ""))
        manifest_logs.append(
            {
                "run_id": rid,
                "bytes": target.stat().st_size,
                "sha256": sha256(target.read_bytes()),
            }
        )
        print(f"log {rid}: {target.stat().st_size} bytes rc={proc.returncode}")
    (logs_dir / "MANIFEST.json").write_text(
        json.dumps({"fetched_at": now(), "logs": manifest_logs}, indent=2) + "\n"
    )

    (GITHUB / "SNAPSHOT.json").write_text(
        json.dumps(
            {
                "repo": f"{OWNER}/{REPO}",
                "pinned_commit": PINNED,
                "fetched_at": now(),
            },
            indent=2,
        )
        + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
