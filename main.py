"""One line of advice for a fresh start.

Writes a single sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).
Python 3.13 standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "Keep one small promise to yourself each morning \u2014 "
    "a walk, a call, a made bed \u2014 "
    "and let it prove the new start is real."
)

# The gate requires 1-120 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry out of range"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
