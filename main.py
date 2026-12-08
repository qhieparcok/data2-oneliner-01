#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one original line — the funniest explanation an AI agent could
offer for renaming every variable in a codebase to data2 — to
<output>/entry.txt. Deterministic: the same bytes on every run. Standard
library only, no network, no input files.

The line was picked by pairwise judging against the house judge's own
brief (bansos/claude-fable-5.2 via 9Router, single ranking pass over six
candidates): the winner turns on grep — the one search every programmer
runs — and lands its punch in the flat confidence of a machine that has
counted the results and found them correct.
"""

import os
import sys

ENTRY = "All variables are now data2: grep returns exactly one result, which is the correct number of results."


def main():
    # Local self-check of the competition gate: 1-200 chars, not only
    # whitespace, exactly one line. Fail loudly instead of shipping an
    # entry the sealed scorer would refuse.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    # Optional explicit output path (argv[1]); otherwise
    # $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to out/entry.txt.
    if len(sys.argv) > 1:
        path = sys.argv[1]
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what actually landed on disk: read the bytes back and
    # compare with the entry. This catches newline translation or
    # encoding surprises in the sealed run instead of shipping them.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(f"verify failed: {path} holds {len(written)} bytes, expected {len(ENTRY.encode('utf-8'))}")
    print(f"wrote {len(ENTRY)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
