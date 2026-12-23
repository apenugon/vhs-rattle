#!/usr/bin/env python3
"""Head-to-head cold-start benchmark for `vhs-rattle`.

Compares the wall-clock time of a full `vhs-rattle <tape>` render against a
Chromium-headless reference capture of the same kind of work, plus an optional
in-binary `--bench` self-timing mode. Every function is fully type-annotated.

Run:
    python3 bench/bench.py                # uses examples/demo_maraca.tape
    python3 bench/bench.py path/to/tape   # custom tape
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from typing import List, Optional, Tuple

REPO_ROOT: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN_PATH: str = os.path.join(REPO_ROOT, "target", "release", "vhs_rattle")
DEFAULT_TAPE: str = os.path.join(REPO_ROOT, "examples", "demo_maraca.tape")
OUT_DIR: str = os.path.join(REPO_ROOT, "target", "bench-out")


@dataclass
class Timing:
    """One measured cold-start run."""

    label: str
    seconds: float
    ok: bool
    detail: str


def _which(name: str) -> Optional[str]:
    """Return the absolute path of `name` on PATH, or None."""
    return shutil.which(name)


def run_timed(argv: List[str], cwd: str, timeout: float = 120.0) -> Timing:
    """Run `argv` once, measuring wall-clock seconds. Never raises."""
    label: str = " ".join(argv[:3])
    start: float = time.perf_counter()
    try:
        proc = subprocess.run(
            argv,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
        )
        elapsed: float = time.perf_counter() - start
        ok: bool = proc.returncode == 0
        detail: str = proc.stdout.decode("utf-8", "replace").strip()[:200]
        if not ok:
            detail = proc.stderr.decode("utf-8", "replace").strip()[:200]
        return Timing(label=label, seconds=elapsed, ok=ok, detail=detail)
    except subprocess.TimeoutExpired:
        return Timing(label=label, seconds=timeout, ok=False, detail="timeout")
    except FileNotFoundError as exc:
        return Timing(label=label, seconds=0.0, ok=False, detail=str(exc))


def cold_start_runs(argv: List[str], cwd: str, repeats: int) -> List[Timing]:
    """Run `argv` `repeats` times as fresh cold processes; return each timing."""
    results: List[Timing] = []
    for _ in range(repeats):
        results.append(run_timed(argv, cwd))
    return results


def median_seconds(timings: List[Timing]) -> float:
    """Median wall-clock seconds over successful runs (0.0 if none)."""
    vals: List[float] = sorted(t.seconds for t in timings if t.ok and t.seconds > 0.0)
    if not vals:
        return 0.0
    n: int = len(vals)
    mid: int = n // 2
    if n % 2 == 1:
        return vals[mid]
    return 0.5 * (vals[mid - 1] + vals[mid])


def best_seconds(timings: List[Timing]) -> float:
    """Fastest successful wall-clock seconds (0.0 if none)."""
    vals: List[float] = [t.seconds for t in timings if t.ok and t.seconds > 0.0]
    return min(vals) if vals else 0.0


def self_bench(argv: List[str], cwd: str, iters: int) -> Optional[float]:
    """Run `vhs-rattle <tape> --bench N` and parse us/render from stdout."""
    proc = subprocess.run(
        argv + ["--bench", str(iters)],
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=180.0,
    )
    out: str = proc.stdout.decode("utf-8", "replace")
    # Format: "vhs_rattle bench: N full renders | X.Y us/render | ..."
    marker: str = "us/render"
    idx: int = out.find(marker)
    if idx < 0:
        return None
    # Number precedes the marker: "... | 1234.5 us/render"
    before: str = out[:idx]
    tail: str = before.strip().split()[-1] if before.strip() else ""
    try:
        us: float = float(tail)
        return us / 1.0e6  # seconds per full render
    except ValueError:
        return None


def chromium_reference(repeats: int) -> List[Timing]:
    """Time a headless Chromium screenshot as an external reference workload."""
    chrome: Optional[str] = _which("chromium") or _which("chromium-browser")
    if chrome is None:
        return []
    os.makedirs(OUT_DIR, exist_ok=True)
    html: str = os.path.join(OUT_DIR, "ref.html")
    with open(html, "w", encoding="utf-8") as fh:
        fh.write(
            "<!doctype html><meta charset=utf-8>"
            "<body style='margin:0;background:#111'>"
            "<pre style='color:#f8f8f2;font:16px monospace;padding:24px'>"
            "$ maraca shake --brief\n"
            "  proof tier : Memory-Safe Only\n"
            "  axioms     : 0\n"
            "</pre></body>"
        )
    shot: str = os.path.join(OUT_DIR, "ref.png")
    argv: List[str] = [
        chrome,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        f"--screenshot={shot}",
        "--window-size=900,540",
        f"file://{html}",
    ]
    return cold_start_runs(argv, REPO_ROOT, repeats)


def fmt_ms(seconds: float) -> str:
    """Format seconds as a millisecond string."""
    return f"{seconds * 1000.0:.1f}"


def main() -> int:
    """Parse args, run the benchmark, print a markdown table, return exit code."""
    parser = argparse.ArgumentParser(description="vhs-rattle cold-start benchmark")
    parser.add_argument("tape", nargs="?", default=DEFAULT_TAPE, help="path to a .tape")
    parser.add_argument("--repeats", type=int, default=5, help="cold-start repeats")
    parser.add_argument("--self-iters", type=int, default=50, help="--bench iters")
    parser.add_argument("--no-chromium", action="store_true", help="skip reference")
    args = parser.parse_args()

    tape: str = args.tape
    if not os.path.exists(BIN_PATH):
        print(f"error: binary not found at {BIN_PATH} (run `maraca build` first)", file=sys.stderr)
        return 2
    if not os.path.exists(tape):
        print(f"error: tape not found at {tape}", file=sys.stderr)
        return 2

    os.makedirs(OUT_DIR, exist_ok=True)
    gif_out: str = os.path.join(OUT_DIR, "bench.gif")

    # vhs-rattle cold-start: render a full GIF from the tape.
    rattle_argv: List[str] = [BIN_PATH, tape, "-o", gif_out]
    rattle_times = cold_start_runs(rattle_argv, REPO_ROOT, args.repeats)

    # vhs-rattle in-binary self timing (excludes process startup).
    self_sec: Optional[float] = self_bench([BIN_PATH, tape], REPO_ROOT, args.self_iters)

    # External reference: headless Chromium screenshot.
    chrome_times: List[Timing] = [] if args.no_chromium else chromium_reference(args.repeats)

    rows: List[Tuple[str, str, str]] = []
    rows.append(("vhs-rattle cold-start (full GIF render)", fmt_ms(median_seconds(rattle_times)), fmt_ms(best_seconds(rattle_times))))
    if self_sec is not None:
        rows.append(("vhs-rattle --bench (render only, no startup)", fmt_ms(self_sec), fmt_ms(self_sec)))
    if chrome_times:
        rows.append(("Chromium headless screenshot (reference)", fmt_ms(median_seconds(chrome_times)), fmt_ms(best_seconds(chrome_times))))
    else:
        rows.append(("Chromium headless (reference)", "n/a", "not installed"))

    print("\n## Benchmark — real measured wall-clock (median / best)\n")
    print("| workload | median (ms) | best (ms) |")
    print("|---|---:|---:|")
    for label, med, best in rows:
        print(f"| {label} | {med} | {best} |")

    speedup: str = "n/a"
    if chrome_times and median_seconds(rattle_times) > 0.0:
        ratio = median_seconds(chrome_times) / median_seconds(rattle_times)
        speedup = f"{ratio:.1f}x"
    print(f"\nRelative speed vs Chromium reference: **{speedup}**")

    payload = {
        "repeats": args.repeats,
        "self_iters": args.self_iters,
        "vhs_rattle_median_ms": median_seconds(rattle_times) * 1000.0,
        "vhs_rattle_best_ms": best_seconds(rattle_times) * 1000.0,
        "self_render_ms": (self_sec * 1000.0) if self_sec is not None else None,
        "chromium_median_ms": (median_seconds(chrome_times) * 1000.0) if chrome_times else None,
    }
    with open(os.path.join(REPO_ROOT, "target", "bench-results.json"), "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())