#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun program/v1 entry.

Writes a single-sentence restaurant review of the Moon, as if just
eaten there, to /output/entry.txt.

The sentence is a dry critic's verdict built around one comic idea:
the bill itemises the oxygen. Around it, concrete detail that only
fits the Moon as a restaurant — the grey domed dining room lit only
by Earth's blue glow through the porthole, a waiter gliding in
magnetic boots, a flawless duck confit — and a stated rating, three
stars rather than four, docked for the oxygen charge.

Standard library only. No network access. Fully deterministic: the
entry text is a fixed string, so every run writes identical bytes.
"""

import os
import sys

ENTRY = (
    "The grey domed dining room, its only decoration Earth's blue glow "
    "through the porthole, served a flawless duck confit, the waiter "
    "gliding in magnetic boots, but three stars, not four: the bill "
    "itemised the oxygen."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry length {len(text)} outside 1-240 chars")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence "
                         "(one terminal period)")

    # Prefer the grader's /output; fall back to a local ./output when
    # /output is not writable (e.g. a local test run).
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
            print(f"wrote {path} ({len(text)} chars)")
            return 0
        except OSError:
            continue
    print("error: could not write entry.txt to any output dir",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
