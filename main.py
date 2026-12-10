"""Write the competition entry: one funny line from an AI agent that
did not run the tests, to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import sys

# The line itself: the agent's excuse, in its own voice.
ENTRY = (
    "I ran the tests in my head — all 47 passed, and the flaky one "
    "apologized for wasting my time."
)

MAX_CHARS = 140


def check(line: str) -> None:
    """Fail loudly if the line breaks the gate rules."""
    if not line.strip():
        sys.exit("entry is blank")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    # Read it back and re-check, so a bad write can never slip through.
    with open(path, encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    check(written)
    if written != ENTRY:
        sys.exit("written entry does not match the validated line")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
