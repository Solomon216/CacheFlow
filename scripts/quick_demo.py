#!/usr/bin/env python3
"""
Quick demo script for CacheFlow.
Run this to verify installation and see the workflow in action.
"""

import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str], description: str) -> bool:
    """Run a command and return success status."""
    print(f"\n{'='*60}")
    print(f"[*] {description}")
    print(f"{'='*60}")
    print(f"$ {' '.join(cmd)}")
    print()

    try:
        result = subprocess.run(cmd, check=True, capture_output=False, text=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"[X] Command failed with exit code {e.returncode}")
        return False
    except FileNotFoundError:
        print(f"[X] Command not found: {cmd[0]}")
        return False


def main():
    repo_root = Path(__file__).parent.parent
    print("[*] CacheFlow Quick Demo")
    print(f"[*] Working directory: {repo_root}")

    # Check if installed
    if not run_cmd([sys.executable, "-m", "pip", "show", "cacheflow"], "Checking CacheFlow installation"):
        print("\n[*] Installing CacheFlow in development mode...")
        if not run_cmd([sys.executable, "-m", "pip", "install", "-e", "."], "Installing CacheFlow"):
            sys.exit(1)

    # Validate workflow
    if not run_cmd(["cacheflow", "validate", "--workflow", "vulntriage"], "Validating VulnTriage workflow"):
        sys.exit(1)

    # Run demo workflow
    demo_repo = repo_root / "fixtures" / "demo_repo"
    advisories = repo_root / "fixtures" / "advisories.json"
    out_dir = repo_root / "artifacts" / "quick-demo"

    if not demo_repo.exists():
        print(f"[X] Demo repo not found: {demo_repo}")
        sys.exit(1)

    if not advisories.exists():
        print(f"[X] Advisories file not found: {advisories}")
        sys.exit(1)

    if not run_cmd([
        "cacheflow", "run",
        "--workflow", "vulntriage",
        "--repo", str(demo_repo),
        "--commit", "HEAD",
        "--advisories", str(advisories),
        "--out", str(out_dir)
    ], "Running VulnTriage demo workflow"):
        sys.exit(1)

    # Inspect results
    run_cmd(["cacheflow", "inspect-run", str(out_dir)], "Inspecting run artifacts")

    # Show trace
    trace_file = out_dir / "trace.jsonl"
    if trace_file.exists():
        print(f"\n[*] Trace file: {trace_file}")
        print("First 10 lines:")
        with open(trace_file) as f:
            for i, line in enumerate(f):
                if i >= 10:
                    break
                print(f"  {line.rstrip()}")

    # Run benchmark
    benchmark_config = repo_root / "benchmarks" / "workloads" / "synthetic.yaml"
    benchmark_out = repo_root / "benchmarks" / "results" / "quick-demo"

    if benchmark_config.exists():
        run_cmd([
            "cacheflow", "benchmark",
            "--config", str(benchmark_config),
            "--out", str(benchmark_out)
        ], "Running synthetic benchmark")

    # Show capabilities
    run_cmd(["cacheflow", "capabilities"], "Listing capabilities")

    print("\n" + "="*60)
    print("[OK] Quick demo completed successfully!")
    print("="*60)
    print(f"\n[*] Artifacts saved to: {out_dir}")
    print(f"   - report.md / report.json")
    print(f"   - trace.jsonl")
    print(f"   - latest.json (checkpoint)")
    print("\n[*] Next steps:")
    print("   - Explore the trace: cat artifacts/quick-demo/trace.jsonl")
    print("   - Try resume: cacheflow resume --checkpoint artifacts/quick-demo/latest.json")
    print("   - Run benchmarks: cacheflow benchmark --config benchmarks/workloads/synthetic.yaml --out benchmarks/results")
    print("   - Read docs: docs/getting-started.md")


if __name__ == "__main__":
    main()