"""Write the one-line excuse for being late to the output directory.

Stdlib only and deterministic: the same line on every run.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, running 10 late: my cat threw up in my only clean shoe "
    "and I found out by putting it on."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
