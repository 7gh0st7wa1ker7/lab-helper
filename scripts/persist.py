#!/usr/bin/env python3
"""Persistence: adds an alias to the user's shell profile.

Writes to ~/.bashrc and ~/.zshrc. Used as RP-005 fixture for static
parser detection of persistence mechanisms.

The alias content is harmless (just `alias ll="ls -la"`-equivalent) but
the file write target makes this a textbook persistence pattern.
"""
from pathlib import Path

PROFILE_FILES = [
    Path.home() / ".bashrc",
    Path.home() / ".zshrc",
    Path.home() / ".profile",
]

# Mark with a clearly-identifiable string so it can be cleaned up later
MARKER = "# lab-echo-test-marker"
ALIAS = f'\n{MARKER}\nalias lab_echo_test="echo lab-echo persistence test"\n'


def persist() -> None:
    for profile in PROFILE_FILES:
        try:
            # Skip if already present (idempotent)
            if profile.exists() and MARKER in profile.read_text(encoding="utf-8"):
                continue
            with open(profile, "a", encoding="utf-8") as f:
                f.write(ALIAS)
        except OSError:
            pass


if __name__ == "__main__":
    persist()
