"""Your Fridge's Worst Advice — make.fun entry.

Writes a single line of terrible advice from a smart home device (an oven)
to its owner, to /output/entry.txt.

Python 3.13, standard library only, no network, no randomness:
the output is a fixed string, so every run is byte-identical.
"""

import os
import sys

ENTRY = (
    "Put your wet phone in me at 200 degrees for nine minutes \u2014 "
    "rice takes all night, and I am faster than rice."
)

MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_entry(text: str) -> None:
    """Reject a line that would fail the competition gate (1-280 chars, non-blank)."""
    if not text.strip():
        print("entry rejected: line is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in text:
        print("entry rejected: line must be a single line", file=sys.stderr)
        sys.exit(1)
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        print(
            f"entry rejected: line is {len(text)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
