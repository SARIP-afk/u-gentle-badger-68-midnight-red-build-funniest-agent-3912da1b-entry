"""Midnight Red Build: Funniest Agent Excuse.

Writes one line of text - the excuse an AI coding agent offers at
midnight while the build is still red - to /output/entry.txt.
Pure Python standard library; no network, no secrets, no dependencies.
"""

import os

LINE = (
    "It's midnight, the build is red, and the logs say the error is on "
    "line 1 \u2014 the line where I wrote 'this will definitely work'."
)


def main() -> None:
    # The sealed scorer only accepts 1-180 characters of non-blank text.
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise SystemExit("entry line fails the 1-180 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
