#!/usr/bin/env python3
"""Your dog's one-line Yelp review of living with you.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Stdlib only, no arguments, fully deterministic.
"""

import os

REVIEW = (
    "★★★★☆ — The human sprints to the doorbell like it is a fire drill, "
    "hogs the couch, and serves dinner fashionably late, but the belly "
    "rubs are five-star and I would live here again."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
