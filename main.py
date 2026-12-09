#!/usr/bin/env python3
"""Best Excuse Wins — write one killer excuse for a missed deadline.

The program writes a single sentence (1-140 chars, the competition gate)
to entry.txt inside the harness output directory, and nowhere else.
Standard library only: no third-party imports, no writes into the repo.
"""

import os

EXCUSE = (
    "My smoke alarm mistook the deadline for a fire, evacuated the "
    "building, and now my laptop won't come back inside without a "
    "written apology."
)


def output_path():
    """Resolve the harness output directory, defaulting to /output.

    The grader mounts the repo read-only, so the entry must never be
    written next to this file — only into the harness output folder.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"excuse is {len(text)} chars, gate needs 1-140")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
