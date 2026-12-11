"""Write the entry line to /output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt).

Deterministic, stdlib only. One line, a 3 a.m. refactor commit message.
"""

import os

LINE = (
    "refactor: replaced the abstraction layer with vibes at 3am, "
    "tests still pass and honestly the code prefers it this way"
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
