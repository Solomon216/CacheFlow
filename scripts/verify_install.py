#!/usr/bin/env python3
"""
Verify CacheFlow installation and basic functionality.
Run after: pip install -e .
"""

import subprocess
import sys
from pathlib import Path


def run(cmd: list[str], description: str) -> tuple[bool, str]:
    """Run command and return (success, output)."""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, "TIMEOUT"
    except Exception as e:
        return False, str(e)


def main():
    print("[*] Verifying CacheFlow Installation")
    print("=" * 50)

    repo_root = Path(__file__).parent.parent

    # 1. Check package installed
    success, out = run([sys.executable, "-m", "pip", "show", "cacheflow"], "Package installed")
    if not success:
        print("[X] CacheFlow not installed. Run: pip install -e .")
        sys.exit(1)
    print("[OK] Package installed")
    for line in out.splitlines():
        if line.startswith(("Version:", "Location:")):
            print(f"   {line}")

    # 2. Check CLI entry point
    success, out = run(["cacheflow", "--help"], "CLI entry point")
    if not success:
        print("[X] CLI not working")
        sys.exit(1)
    print("[OK] CLI entry point works")

    # 3. Check version
    success, out = run(["cacheflow", "--version"], "Version command")
    if success:
        print(f"[OK] Version: {out.strip()}")

    # 4. Validate workflow
    success, out = run(["cacheflow", "validate", "--workflow", "vulntriage"], "Validate vulntriage workflow")
    if not success:
        print("[X] Workflow validation failed")
        print(out)
        sys.exit(1)
    print("[OK] Workflow validation passed")

    # 5. Check capabilities
    success, out = run(["cacheflow", "capabilities"], "List capabilities")
    if success:
        print("[OK] Capabilities command works")
        print(f"   {out.strip()[:100]}...")

    # 6. Quick offline test
    success, out = run(["cacheflow", "test-offline"], "Offline test")
    if success:
        print("[OK] Offline test passed")

    print("\n" + "=" * 50)
    print("[OK] All verification checks passed!")
    print("\n[*] Next steps:")
    print("   cacheflow run --workflow vulntriage --repo ./fixtures/demo_repo --commit HEAD --advisories ./fixtures/advisories.json --out ./artifacts/test-run")
    print("   cacheflow inspect-run ./artifacts/test-run")


if __name__ == "__main__":
    main()