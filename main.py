#!/usr/bin/env python3
"""Write one line of text to /output/entry.txt.

Entry for the make.fun bounty "The Honest AI Benchmark One-Liner"
($2, https://make.fun/bounty/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It names the trick precisely — choosing the benchmark after the result, tuning the prompt, picking the day — in a triple that tightens with each beat.
"""

import os
from pathlib import Path

LINE = (
    'Our model beats GPT-4 on the one benchmark we wrote, on the one prompt we tuned, on the one day it worked.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
