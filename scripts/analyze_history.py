#!/usr/bin/env python3
"""Offline replication of lean.yml plan inventory over the pinned clone.

Reads only git object data (ls-tree) from the read-only clone; never checks out.
Computes, per commit, the Lake project set keyed by content-addressed inputs
(file mode + blob id) exactly as the workflow's inventory() does.
"""
import json, os, subprocess, sys
from collections import defaultdict
from pathlib import Path

REPO = "/Volumes/GitVault/Local/tmp/sota-source"

def ls_tree(ref, path="problems"):
    out = subprocess.check_output(["git", "-C", REPO, "ls-tree", "-rz", ref, "--", path])
    rows = []
    for row in out.split(b"\0"):
        if not row:
            continue
        meta, p = row.split(b"\t", 1)
        rows.append((meta.decode(), os.fsdecode(p)))
    return rows

def inventory(ref):
    bundles = defaultdict(dict)
    for meta, path in ls_tree(ref):
        parts = Path(path).parts
        if len(parts) < 3:
            continue
        bundle = Path(*parts[:2]) / "lean"
        files = bundles[bundle]
        if parts[2] == "lean":
            files[Path(*parts[3:])] = meta
    for bundle, files in sorted(bundles.items()):
        roots = {p.parent for p in files if p.name in ("lakefile.lean", "lakefile.toml")}
        if not roots or any(len(p.parts) > 1 for p in roots) or (Path(".") in roots and len(roots) > 1):
            raise ValueError(f"Missing or ambiguous Lake layout in {bundle}")
        if Path(".") not in roots:
            for path in files:
                if path != Path("README.md") and Path(path.parts[0]) not in roots:
                    raise ValueError(f"Unassigned file in {bundle}: {path}")
        for root in sorted(roots):
            project = bundle / root
            inputs = {p.relative_to(root): meta for p, meta in files.items() if p.is_relative_to(root)}
            inputs.pop(Path("README.md"), None)
            if not {Path("lean-toolchain"), Path("lake-manifest.json")} <= inputs.keys():
                raise ValueError(f"Missing lock file or toolchain in {project}")
            yield str(project), tuple(sorted(inputs.items()))

def tree_sha(ref, path):
    out = subprocess.check_output(["git", "-C", REPO, "rev-parse", f"{ref}:{path}"], text=True)
    return out.strip()

COMMITS = {
 "dc2042a":"dc2042a72892bfa7567084dca72cba2077774a04",
 "99d5fe0":"99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee",
 "025fee4":"025fee441c61ecd385fe081ef175935cd1e83f5b",
 "497661c":"497661c3e7036e8ea94106b2cbb7c860adb3a557",
 "13e636e":"13e636ec9a7e695b98db112f79be6d94654793c5",
 "44bdfc0":"44bdfc0d939cc83e9a504ca1db34f7499f47e3b2",
 "7ee92fc":"7ee92fce9b747dcb22562c5665475d63b4ad2e0e",
 "b520eda":"b520eda59138d038024c68540c40a69275b63b8d",
 "9379fbf":"9379fbf1a4154f1d8b481de1153fcf1ac904486d",
 "e7d8a14":"e7d8a147be97ee60665c52f957ca1d5fa5e325e1",
 "e18ec6c":"e18ec6c6a430dd85026b8e6f919210b4a71fa3b7",
 "00d8007":"00d80073cfca4105c8cda9444ce2077ce1e87243",
 "37cdde5":"37cdde57d04bec7bb63abf2ddce58439df2b06aa",
 "7b4591f":"7b4591f5aa7b20efd90f2c5172e2e2502c76a296",
 "fa9259a":"fa9259a13ae1a2f902e2bbe50e4909ff180f4154",
}
ORDER = list(COMMITS)

def main():
    out = {"projects": {}, "bundles": {}, "deltas": {}, "coverage": {}}
    inv = {}
    for c in ORDER:
        inv[c] = dict(inventory(c))
        out["projects"][c] = sorted(inv[c])
        out["bundles"][c] = len({p.split("/lean")[0] for p in inv[c]})
    for a, b in zip(ORDER, ORDER[1:]):
        added = sorted(set(inv[b]) - set(inv[a]))
        removed = sorted(set(inv[a]) - set(inv[b]))
        changed = sorted(p for p in set(inv[a]) & set(inv[b]) if inv[a][p] != inv[b][p])
        out["deltas"][f"{a}->{b}"] = {"added": added, "removed": removed, "changed": changed}

    # Replicate fa9259a plan: base=e18ec6c, history=e7d8a14 (other successes), recovery from 00d8007
    base, hist, head = "e18ec6c", ["e7d8a14"], "fa9259a"
    verified = {inputs: p for p, inputs in inv[base].items()}
    for sha in hist:
        for p, inputs in inv[sha].items():
            verified.setdefault(inputs, f"{p} at {sha}")
    recovered = {
      "problems/binary-rota-basis-ranks-four-five/lean": "158923708802",
      "problems/depolarizing-threshold-bracket/lean": "158923708802",
      "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerNelsonSeven": "158923708898",
      "problems/hamiltonian-cayley-p-times-two/lean": "158923708898",
      "problems/lieb-thirring-sum-three/lean/LiebThirringSum": "158923708898",
      "problems/mub-ten-six-parity-classes/lean/MubSixMaximum": "158923708802",
    }
    for p in recovered:
        assert p in inv["00d8007"], p
        verified[inv["00d8007"][p]] = p
    selected = []
    for p, inputs in inv[head].items():
        if inputs in verified:
            continue
        selected.append(p)
    base_inputs = set(inv[base].values())
    out["coverage"] = {
        "head_projects": len(inv[head]),
        "base_projects": len(inv[base]),
        "history": hist,
        "reused": len(inv[head]) - len(selected),
        "selected": sorted(selected),
        "selected_count": len(selected),
        "base_inputs_reused": sum(1 for p, i in inv[head].items() if i in base_inputs),
    }
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
