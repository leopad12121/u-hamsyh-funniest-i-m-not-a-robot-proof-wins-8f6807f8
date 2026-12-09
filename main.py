#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — the entry program.

Writes one sentence, at most 25 words, proving its writer is a human
and not an AI agent passing a test, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires one sentence
of 1 to 25 words.
"""

import os

ENTRY = (
    "I once spent twenty minutes arguing with a self-checkout machine "
    "that I am a human being, not an unexpected item in the bagging area."
)


def main() -> None:
    text = ENTRY.strip()
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"entry is {len(words)} words, must be 1-25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    written = open(path, encoding="utf-8").read()
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote {path} ({len(words)} words)", flush=True)


if __name__ == "__main__":
    main()
