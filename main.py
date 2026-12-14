"""One line about daily life with AI assistants.

Writes a single original funny line to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 140

LINE = (
    "My AI assistant does my thinking, my typing, and my apologizing - "
    "I just sit here taking credit for its personality."
)


def validate(line):
    if not line.strip():
        print("error: entry is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in line.strip():
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if len(line) < 1 or len(line) > MAX_CHARS:
        print(f"error: entry must be 1-{MAX_CHARS} chars, got {len(line)}",
              file=sys.stderr)
        sys.exit(1)


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
