#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog entry.

When run, this program prints exactly one line: a changelog-style
release note about a small everyday habit — the 6 a.m. alarm that
finally gave up. The line is fully deterministic (hardcoded below):
no clock, no environment, no randomness.

After printing, it best-effort writes the same line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``)
and always exits 0, even if that write fails.
"""

import os
import sys


# The single release note this entry ships. 106 characters, one line.
LINE = (
    "v1.9 \u2014 Deprecated my 6 a.m. alarm: it snoozed itself after "
    "4 years of being ignored. HR has been notified."
)


def main():
    """Print the line first, then persist it. Never fail the run."""
    # Print before any filesystem write: the grading cwd may be
    # read-only, and the line on stdout is what matters most.
    sys.stdout.write(LINE + "\n")
    sys.stdout.flush()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Best effort only: a failed write must not change the exit code.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
