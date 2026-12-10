"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the winning one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only,
no stdout, no network.
"""

import os

ENTRY = "For your security, your session has expired. Please log in again \u2014 your unsaved work was escorted off the premises."


def main() -> None:
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry violates the 1-199 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
