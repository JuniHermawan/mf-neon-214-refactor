"""Small Refactor, 214 Files, One Line -- make.fun entry.

Writes one commit-message line to /output/entry.txt.
Python 3.13 standard library only; deterministic: same bytes every run.
"""

import os

LINE = "refactor: renamed one variable. The other 213 files just came along for emotional support."

# The grader runs the program with /output as its output directory.
# OUTPUT_DIR exists only so a local test can point at a private directory
# (this VM's /output is shared with other concurrent runs); it defaults
# to /output and is never set by the entry itself.
OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
        path = os.path.join(OUT_DIR, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
