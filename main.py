"""Last Cookie Excuse: one funny line, at most 120 characters.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
using only the Python standard library.
"""

import os

# 73 characters: the excuse first, the witness punchline last.
LINE = "The last cookie saw me eat the other eleven, so I had to eat the witness."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 120, "entry must be 1 to 120 characters"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
