#!/usr/bin/env python3
"""Validate the normalized SOTA dataset.

Default checks are structural (JSON + cross-file consistency).  --deep re-reads
the pinned source clone to re-hash files, recount Lean files/lines/tokens and
re-check declaration-link line numbers.

Exit code 0 only when every assertion holds and no file exceptions were found.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parent.parent
PINNED = "fa9259a13ae1a2f902e2bbe50e4909ff180f4154"
DEFAULT_SOURCE = Path("/Volumes/GitVault/Local/tmp/sota-source")
CHUNK_COUNT = 20
REQUIRED_RECORD_KEYS = [
    "id", "title", "field_index", "field", "summary", "date",
    "catalogue_release", "site_url", "paths", "files", "readme_text",
    "readme_chars", "headings", "sections", "links", "declaration_links",
    "external_citations", "cited_author_mentions", "priority_claim_sentences",
    "outside_lean_notes", "lean_summary", "papers", "publication_history",
]

failures: list[str] = []
exceptions: list[str] = []
passes: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> bool:
    if cond:
        passes.append(name)
        print(f"[PASS] {name}")
    else:
        failures.append(name + (f" :: {detail}" if detail else ""))
        print(f"[FAIL] {name}" + (f" :: {detail}" if detail else ""))
    return cond


def exception(name: str, detail: str) -> None:
    exceptions.append(f"{name} :: {detail}")
    print(f"[EXCEPTION] {name} :: {detail}")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except Exception as exc:  # noqa: BLE001 - report parse failure precisely
        return None, str(exc)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--deep", action="store_true",
                    help="re-read the source clone and re-hash every catalogued file")
    ap.add_argument("--source", default=str(DEFAULT_SOURCE))
    args = ap.parse_args()
    source = Path(args.source).resolve()
    data = AUDIT / "data"

    catalogue, err = load_json(data / "catalogue.json")
    check("data/catalogue.json parses", catalogue is not None, err or "")
    papers, err = load_json(data / "papers.json")
    check("data/papers.json parses", papers is not None, err or "")
    records_json, err = load_json(data / "records.json")
    check("data/records.json parses", records_json is not None, err or "")
    inventory, err = load_json(data / "file_inventory.json")
    check("data/file_inventory.json parses", inventory is not None, err or "")
    manifest, err = load_json(data / "source_manifest.json")
    check("data/source_manifest.json parses", manifest is not None, err or "")
    if not all(x is not None for x in (catalogue, papers, records_json,
                                       inventory, manifest)):
        print("\nfatal: cannot continue without all top-level JSON artifacts")
        return 1

    # ---- catalogue --------------------------------------------------------
    cat_records = catalogue.get("records") or []
    cat_ids = [r["id"] for r in cat_records]
    check("catalogue has 202 records", len(cat_records) == 202, f"got {len(cat_records)}")
    check("catalogue ids unique", len(cat_ids) == len(set(cat_ids)),
          f"{len(cat_ids)} ids / {len(set(cat_ids))} unique")
    fields = catalogue.get("fields") or []
    check("catalogue has 10 fields", len(fields) == 10, f"got {len(fields)}")
    bad_field = [r["id"] for r in cat_records
                 if not isinstance(r.get("field"), int) or not 0 <= r["field"] < len(fields)]
    check("every record field index in range", not bad_field, ", ".join(bad_field[:5]))
    releases = catalogue.get("releases") or []
    rel_dates = {r["date"] for r in releases}
    check("release counts sum to 202", sum(r["count"] for r in releases) == 202,
          f"got {sum(r['count'] for r in releases)}")
    bad_dates = [r["id"] for r in cat_records if r.get("date") not in rel_dates]
    check("every record date matches a release", not bad_dates, ", ".join(bad_dates[:5]))

    # ---- pinned commit ----------------------------------------------------
    pinned_file, err = load_json(AUDIT / "sources/github/pinned_commit.json")
    check("sources/github/pinned_commit.json parses", pinned_file is not None, err or "")
    pinned_sha = (pinned_file or {}).get("sha")
    check("catalogue commit equals pinned commit",
          catalogue.get("commit") == PINNED == pinned_sha,
          f"catalogue={catalogue.get('commit')} pinned_file={pinned_sha}")
    site = manifest.get("site_snapshot") or {}
    check("manifest records site commit match",
          site.get("catalogue_commit") == PINNED
          and site.get("catalogue_commit_matches_pinned") is True,
          str(site.get("catalogue_commit")))
    check("manifest pinned commit and tree match the tree",
          manifest.get("pinned_commit") == PINNED
          and inventory.get("tree_sha") == manifest.get("tree_sha"),
          f"{manifest.get('tree_sha')} vs {inventory.get('tree_sha')}")

    # ---- records ----------------------------------------------------------
    ids = set(cat_ids)
    check("data/records.json has 202 entries", isinstance(records_json, list)
          and len(records_json) == 202,
          f"{type(records_json).__name__} / {len(records_json) if isinstance(records_json, list) else '?'}")
    if isinstance(records_json, list):
        check("records.json ids match catalogue order",
              [r.get("id") for r in records_json] == cat_ids)
    rec_dir = data / "records"
    rec_files = sorted(rec_dir.glob("*.json"))
    check("data/records/ has 202 files", len(rec_files) == 202, f"got {len(rec_files)}")
    check("record filenames equal record ids",
          {p.stem for p in rec_files} == ids,
          f"{len({p.stem for p in rec_files})} stems")

    records: dict[str, dict] = {}
    parse_fail = []
    for path in rec_files:
        obj, err = load_json(path)
        if obj is None:
            parse_fail.append(f"{path.name}: {err}")
        else:
            records[path.stem] = obj
    check("every data/records/*.json parses", not parse_fail, "; ".join(parse_fail[:3]))
    check("every record file id matches filename",
          all(pid == obj.get("id") for pid, obj in records.items()),
          ", ".join(pid for pid, obj in records.items() if pid != obj.get("id"))[:200])
    missing_keys = [(pid, k) for pid, obj in records.items()
                    for k in REQUIRED_RECORD_KEYS if k not in obj]
    check("every record has the required keys", not missing_keys,
          "; ".join(f"{pid}:{k}" for pid, k in missing_keys[:5]))
    check("record bodies equal records.json entries",
          isinstance(records_json, list)
          and all(records.get(r["id"]) == r for r in records_json))

    field_counts: dict[int, int] = {i: 0 for i in range(len(fields))}
    for r in cat_records:
        field_counts[r["field"]] += 1
    check("field counts sum to 202", sum(field_counts.values()) == 202,
          str(field_counts))
    check("record count equals catalogue count", len(records) == len(cat_records),
          f"{len(records)} vs {len(cat_records)}")

    # ---- per-record invariants + file exceptions --------------------------
    bad_chars, bad_url, bad_release, bad_hash = [], [], [], []
    for pid, rec in sorted(records.items()):
        files = rec.get("files") or {}
        for key in ("readme", "research_pdf", "guide_pdf"):
            entry = files.get(key) or {}
            if not entry.get("exists"):
                exception("missing file", f"{pid}: {key}")
            if entry.get("exists") and not (isinstance(entry.get("bytes"), int)
                                            and entry["bytes"] > 0):
                exception("empty file", f"{pid}: {key}")
            if entry.get("sha256") and not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
                bad_hash.append(f"{pid}:{key}")
        if not (files.get("lean_dir") or {}).get("exists"):
            exception("missing lean dir", pid)
        if rec.get("readme_chars") != len(rec.get("readme_text") or ""):
            bad_chars.append(pid)
        if rec.get("site_url") != f"https://sotaresearch.org/research/{pid}/":
            bad_url.append(pid)
        rel = rec.get("catalogue_release") or {}
        if rel.get("date") != rec.get("date") or rel.get("date") not in rel_dates:
            bad_release.append(pid)
    check("readme_chars equals readme_text length", not bad_chars, ", ".join(bad_chars[:5]))
    check("site_url follows the catalogue pattern", not bad_url, ", ".join(bad_url[:5]))
    check("catalogue_release matches record date", not bad_release,
          ", ".join(bad_release[:5]))
    check("sha256 fields are well formed", not bad_hash, ", ".join(bad_hash[:5]))

    # ---- chunks -----------------------------------------------------------
    chunk_dir = data / "chunks"
    chunk_files = sorted(chunk_dir.glob("chunk-*.json"))
    expected_names = [f"chunk-{i:02d}.json" for i in range(1, CHUNK_COUNT + 1)]
    check("20 chunk files with canonical names",
          [p.name for p in chunk_files] == expected_names,
          f"got {[p.name for p in chunk_files][:5]}...")
    seen_ids: list[str] = []
    chunk_bad_records, chunk_bad_counts, chunk_bad_number = [], [], []
    for i, path in enumerate(chunk_files, 1):
        chunk, err = load_json(path)
        if chunk is None:
            failures.append(f"chunk parse {path.name}: {err}")
            continue
        if chunk.get("chunk") != i:
            chunk_bad_number.append(path.name)
        ids_c = chunk.get("ids") or []
        seen_ids.extend(ids_c)
        if chunk.get("count") != len(ids_c) or len(chunk.get("records") or []) != len(ids_c):
            chunk_bad_counts.append(path.name)
        if ids_c != sorted(ids_c):
            chunk_bad_counts.append(f"{path.name}:unsorted")
        for pid, obj in zip(ids_c, chunk.get("records") or []):
            if records.get(pid) != obj:
                chunk_bad_records.append(f"{path.name}:{pid}")
    check("chunk numbering and counts consistent", not chunk_bad_number and not chunk_bad_counts,
          ", ".join((chunk_bad_number + chunk_bad_counts)[:5]))
    check("chunks cover exactly 202 ids once",
          len(seen_ids) == 202 and len(set(seen_ids)) == 202 and set(seen_ids) == ids,
          f"{len(seen_ids)} entries / {len(set(seen_ids))} unique")
    check("chunk record bodies equal data/records/<id>.json",
          not chunk_bad_records, ", ".join(chunk_bad_records[:5]))

    # ---- papers -----------------------------------------------------------
    paper_map = papers.get("papers") or {}
    check("papers.json has one entry per record", set(paper_map) == ids,
          f"{len(paper_map)} keys")
    edges = papers.get("edges") or []
    check("papers.json edge count matches manifest",
          len(edges) == manifest.get("papers_edges"), f"{len(edges)} vs {manifest.get('papers_edges')}")
    bad_edges = [e for e in edges if e.get("a") not in ids or e.get("b") not in ids]
    check("every edge endpoint is a catalogue id", not bad_edges, str(bad_edges[:2]))
    ev_ids = {pid for mapping in (papers.get("evidence") or {}).values() for pid in mapping}
    check("every evidence id is a catalogue id", ev_ids <= ids,
          ", ".join(sorted(ev_ids - ids)[:5]))

    # ---- inventory --------------------------------------------------------
    entries = inventory.get("entries") or []
    inv_paths = [e["path"] for e in entries]
    check("inventory count matches manifest",
          inventory.get("count") == len(entries) == manifest["inventory"]["count"],
          f"{inventory.get('count')} / {len(entries)} / {manifest['inventory']['count']}")
    check("inventory paths sorted and unique",
          inv_paths == sorted(inv_paths) and len(inv_paths) == len(set(inv_paths)))
    check("inventory total bytes match",
          sum(e["size"] or 0 for e in entries) == inventory.get("total_bytes"))
    inv_index = set(inv_paths)
    needed = {r["files"][k]["path"] for r in records.values()
              for k in ("readme", "research_pdf", "guide_pdf")}
    check("all catalogued files appear in the inventory", needed <= inv_index,
          ", ".join(sorted(needed - inv_index)[:5]))
    check("inventory covers the 202 problem directories",
          {p.split("/")[1] for p in inv_paths if p.startswith("problems/")} == ids)

    # ---- manifest extraction totals --------------------------------------
    ex = manifest.get("extraction") or {}
    computed = {
        "records": len(records),
        "markdown_links": sum(len(r["links"]) for r in records.values()),
        "declaration_links": sum(len(r["declaration_links"]) for r in records.values()),
        "broken_declaration_links": sum(1 for r in records.values()
                                        for l in r["declaration_links"]
                                        if not l["exists_in_repo"]),
        "priority_claim_sentences": sum(len(r["priority_claim_sentences"])
                                        for r in records.values()),
        "outside_lean_notes": sum(len(r["outside_lean_notes"]) for r in records.values()),
        "lean_files": sum(r["lean_summary"]["lean_files"] for r in records.values()),
        "lean_lines": sum(r["lean_summary"]["lean_lines"] for r in records.values()),
    }
    diffs = [f"{k}: {ex.get(k)} != {v}" for k, v in computed.items() if ex.get(k) != v]
    check("manifest extraction totals match records", not diffs, "; ".join(diffs[:4]))
    summary_path = data / "records_summary.md"
    check("data/records_summary.md exists", summary_path.is_file())
    if summary_path.is_file():
        check("summary states the 202-record BLUF",
              "202 records were normalized" in summary_path.read_text(encoding="utf-8"))

    # ---- deep checks ------------------------------------------------------
    if args.deep:
        print("\n-- deep checks against " + str(source) + " --")
        bad_size, bad_sha, bad_exists = [], [], []
        for pid, rec in sorted(records.items()):
            for key in ("readme", "research_pdf", "guide_pdf"):
                entry = rec["files"][key]
                path = source / entry["path"]
                if not path.is_file():
                    bad_exists.append(f"{pid}:{key}")
                    continue
                if path.stat().st_size != entry["bytes"]:
                    bad_size.append(f"{pid}:{key}")
                if sha256_file(path) != entry["sha256"]:
                    bad_sha.append(f"{pid}:{key}")
        check("deep: catalogued files exist on disk", not bad_exists, ", ".join(bad_exists[:5]))
        check("deep: file sizes match", not bad_size, ", ".join(bad_size[:5]))
        check("deep: sha256 values match", not bad_sha, ", ".join(bad_sha[:5]))

        missing_inv, size_inv = [], []
        for e in entries:
            path = source / e["path"]
            if not path.is_file():
                missing_inv.append(e["path"])
            elif e["size"] is not None and path.stat().st_size != e["size"]:
                size_inv.append(e["path"])
        check("deep: every inventory path exists", not missing_inv,
              ", ".join(missing_inv[:3]))
        check("deep: inventory sizes match disk", not size_inv, ", ".join(size_inv[:3]))

        sys.path.insert(0, str(AUDIT / "scripts"))
        try:
            from build_dataset import FORBIDDEN_TOKENS, strip_lean  # noqa: PLC0415
        except Exception as exc:  # noqa: BLE001
            check("deep: import build helpers", False, str(exc))
            FORBIDDEN_TOKENS, strip_lean = [], None
        if strip_lean is not None:
            token_re = re.compile(
                r"(?<![A-Za-z0-9_#])(" + "|".join(re.escape(t) for t in FORBIDDEN_TOKENS)
                + r")(?![A-Za-z0-9_])")
            bad_lean_count, bad_lines, bad_tokens, bad_ranges = [], [], [], []
            for pid, rec in sorted(records.items()):
                ls = rec["lean_summary"]
                prefix = f"problems/{pid}/lean/"
                files = [source / p for p in inv_paths if p.startswith(prefix) and p.endswith(".lean")]
                if len(files) != ls["lean_files"]:
                    bad_lean_count.append(pid)
                line_counts = {}
                tokens = 0
                for path in files:
                    text = path.read_text(encoding="utf-8", errors="replace")
                    line_counts[str(path.relative_to(source))] = len(text.splitlines())
                    tokens += len(token_re.findall(strip_lean(text)))
                if sum(line_counts.values()) != ls["lean_lines"]:
                    bad_lines.append(pid)
                if tokens != ls["forbidden_token_total"]:
                    bad_tokens.append(pid)
                for link in rec["declaration_links"]:
                    limit = line_counts.get(link["repo_path"])
                    if link["line"] and limit is not None and link["line"] > limit:
                        bad_ranges.append(f"{pid}:{link['path']}#L{link['line']}")
            check("deep: lean file counts match disk", not bad_lean_count,
                  ", ".join(bad_lean_count[:5]))
            check("deep: lean line counts match disk", not bad_lines,
                  ", ".join(bad_lines[:5]))
            check("deep: forbidden-token totals match rescanned tree", not bad_tokens,
                  ", ".join(bad_tokens[:5]))
            check("deep: declaration link lines within files", not bad_ranges,
                  ", ".join(bad_ranges[:5]))

    # ---- verdict ----------------------------------------------------------
    print("\n" + "=" * 72)
    print(f"checks passed: {len(passes)}   failures: {len(failures)}   "
          f"file exceptions: {len(exceptions)}")
    if exceptions:
        print("\nFile exceptions (not hidden):")
        for item in exceptions:
            print(f"  - {item}")
    if failures:
        print("\nFailures:")
        for item in failures:
            print(f"  - {item}")
    verdict = "PASS" if not failures and not exceptions else "FAIL"
    print(f"VERDICT: {verdict}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
