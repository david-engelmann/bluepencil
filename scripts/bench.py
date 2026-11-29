#!/usr/bin/env python3
"""Reproducible scale benchmark harness for bluepencil.

Usage:
    python3 scripts/bench.py [--bin PATH] [--rules 500] [--obs 10000] [--json]
"""
import argparse
import json
import os
import pathlib
import subprocess
import tempfile
import time


def measure(cmd: list[str], runs: int = 5) -> float:
    # The sink is a write-only null handle opened here, not
    # subprocess.DEVNULL: CPython opens its DEVNULL read-write (the
    # same backing it gives a missing standard stream), and the
    # binary reads that access mode on stdout as closed at launch
    # and refuses to emit, exiting 1. A write-only handle discards
    # the output without tripping the probe.
    with open(os.devnull, "wb") as sink:
        samples = []
        for _ in range(runs):
            t0 = time.perf_counter()
            subprocess.run(cmd, check=True, stdout=sink, stderr=sink)
            samples.append((time.perf_counter() - t0) * 1000.0)
    samples.sort()
    return round(samples[len(samples) // 2], 2)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", default="target/release/bluepencil")
    ap.add_argument("--rules", type=int, default=500)
    ap.add_argument("--obs", type=int, default=10000)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    bin_path = pathlib.Path(args.bin)
    if not bin_path.exists():
        subprocess.run(["cargo", "build", "--release", "--locked"], check=True)

    with tempfile.TemporaryDirectory() as tmp:
        tdir = pathlib.Path(tmp)
        half = max(1, args.rules // 2)
        md_lines = ["# Core Principles", ""]
        for i in range(half):
            md_lines.append(f"- Rule statement number {i} governing repository hygiene.")
        md_lines.extend(["", "# Operational Details", ""])
        for i in range(half, args.rules):
            md_lines.append(f"- Rule statement number {i} governing repository hygiene.")
        rules_p = tdir / "rules.md"
        rules_p.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

        obs_list = []
        kinds = ["followed", "ignored", "misreading"]
        for j in range(args.obs):
            r_idx = j % args.rules
            obs_list.append({
                "rule": f"Rule statement number {r_idx} governing repository hygiene.",
                "kind": kinds[j % 3],
                "quote": f"Session {j} trace excerpt.",
            })
        obs_p = tdir / "obs.json"
        obs_p.write_text(json.dumps({"observations_version": "1.0", "observations": obs_list}), encoding="utf-8")
        prop_p = tdir / "proposals.json"

        propose_ms = measure([str(bin_path), "propose", str(rules_p), str(obs_p), "-o", str(prop_p)])
        diff_ms = measure([str(bin_path), "diff", str(rules_p), str(prop_p)])
        obs_per_sec = round(args.obs / (max(propose_ms, 0.001) / 1000.0))
        results = {
            "rules": args.rules,
            "observations": args.obs,
            "propose_ms": propose_ms,
            "diff_ms": diff_ms,
            "obs_per_sec": obs_per_sec,
            "throughput_obs_per_sec": obs_per_sec,
        }

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for k, v in results.items():
            print(f"{k}: {v}")


if __name__ == "__main__":
    main()
