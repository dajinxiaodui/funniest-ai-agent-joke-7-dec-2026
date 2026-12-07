#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original one-line joke about AI agents to /output/entry.txt.
"""

import os

JOKE = (
    "I asked my AI agent to summarize the meeting; it apologized twice, "
    "quoted an attendee who never spoke, and emailed the summary to Greg "
    "\u2014 there is no Greg, and there was no meeting."
)

# The grader runs the program in a sandbox where /output is writable;
# fall back to a local ./output directory when it is not (e.g. local runs).
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def _output_dir() -> str:
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return OUTPUT_DIR
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main() -> None:
    joke = JOKE.strip()
    if not (1 <= len(joke) <= 280):
        raise SystemExit(f"joke is {len(joke)} characters; must be 1-280")
    out_path = os.path.join(_output_dir(), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)
    print(joke)


if __name__ == "__main__":
    main()
