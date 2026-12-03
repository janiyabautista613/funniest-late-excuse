#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes one sentence — the funniest possible excuse for arriving late
to a meeting — to /output/entry.txt, then reads the file back and
verifies the bytes on disk are exactly the line, so a truncated
write, wrong encoding or stray byte can never reach the judge silently.

Candidate excuses drafted (pass 1):
  1. "Sorry I'm late — my GPS took a shortcut through a parade, a
     wedding, and a goose uprising."
  2. "My car wouldn't start because it heard about the meeting and,
     honestly, I respect its judgment."
  3. "I got stuck behind a funeral procession for a traffic cone,
     and it felt rude to overtake."
  4. "My alarm clock filed for emancipation and my cat hid my keys
     in protest."

Pass 1 pick: candidate 1 — absurd escalation (parade, wedding,
goose uprising), clean one-line joke, fresh image, no setup needed.

Pass 2 revision of the picked line: "took a shortcut" -> "rerouted
me" (tighter, more GPS-voice); added a second beat, "and I was too
polite to leave any of them" (self-deprecating punchline — the
absurdity is not just the detour but staying for all three).
Final: "Sorry I'm late — my GPS rerouted me through a parade, a
wedding, and a goose uprising, and I was too polite to leave any
of them." (138 chars, one sentence.)
"""

import os
import sys

LINE = "Sorry I'm late \u2014 my GPS rerouted me through a parade, a wedding, and a goose uprising, and I was too polite to leave any of them."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print(f"entry.txt mismatch: wrote {len(expected)} bytes, read {len(actual)}", file=sys.stderr)
        return 1
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry is {len(text)} chars, must be 1-199", file=sys.stderr)
        return 1
    if text.count(".") + text.count("!") + text.count("?") > 1:
        print("entry must be a single sentence", file=sys.stderr)
        return 1
    print(f"entry.txt OK ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
