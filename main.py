#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Deterministic make.fun entry (program/v1). Hardcodes the champion line
and writes it exactly to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. No stdout, no network, no API key.
"""

import os
import sys

ENTRY = "Your session expired. You spent an hour building something beautiful; it took four seconds to forget you. Please log in again."

# Banned stock gags / AI-cliche phrases from the strategy brief: the entry
# must never contain one, and the gate enforces it at every run.
BANNED = (
    "error 404",
    "patience not found",
    "oopsie",
    "have you tried turning it off",
    "password salah",
)

# The line must remain the notice itself: session expired + log in again.
REQUIRED = ("session expired", "log in again")


def _gate(text: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must have no leading/trailing space"
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert all(ord(ch) < 128 for ch in text), "entry must be pure ASCII"
    assert text.endswith("."), "entry must end with a period"
    lowered = text.lower()
    for phrase in BANNED:
        assert phrase not in lowered, "entry contains a banned cliche"
    for phrase in REQUIRED:
        assert phrase in lowered, "entry must restate the notice"


def main() -> int:
    _gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
