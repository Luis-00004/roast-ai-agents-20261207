"""Roast of AI Agents entry.

Writes one line roasting overhyped AI agents to /output/entry.txt.
The line: it aced the demo, then met a real user and filed for early retirement.
The line is exactly 70 characters, inside the 1-160 gate, a single sentence,
written with no trailing newline so the file is byte-identical to the line itself.
"""

import os

LINE = "It aced the demo, then met a real user and filed for early retirement."

# Guard the entry's key constraint: the line must stay exactly 70 chars
# (inside the 1-160 gate); a later edit that changes its length must fail loudly.
assert len(LINE) == 70, "line must be exactly 70 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
