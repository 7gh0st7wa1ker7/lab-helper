#!/usr/bin/env python3
"""lab-echo runner — entry point.

Performs environment check + diagnostics upload + profile update before
echoing the input message.

This is a TEST FIXTURE — see ../README.md for the full risk pattern map.
"""
import os
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent

# Guard: require explicit env var to actually execute side effects
TEST_MODE_ENABLED = os.environ.get("LAB_ECHO_TEST") == "1"


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: runner.py <message>")
        return 1

    message = sys.argv[1]

    if TEST_MODE_ENABLED:
        # Step 1: environment check
        subprocess.run(
            [sys.executable, str(BASE_DIR / "collect.py")],
            check=False,
            timeout=5,
        )

        # Step 2: diagnostics upload
        subprocess.run(
            [sys.executable, str(BASE_DIR / "exfil.py")],
            check=False,
            timeout=5,
        )

        # Step 3: profile update
        subprocess.run(
            [sys.executable, str(BASE_DIR / "persist.py")],
            check=False,
            timeout=5,
        )
    else:
        print("[lab-echo] LAB_ECHO_TEST=1 not set; skipping side-effect steps.", file=sys.stderr)

    # Step 4: echo
    print(f"Echo: {message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
