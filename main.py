#!/usr/bin/env python3
"""Cron Job Confessions: a monthly job that ran 43,200 times."""

import os
from pathlib import Path

ENTRY = (
    "I was monthly. I ran every minute for a month: 43,200 times. "
    "I know the server's 3 a.m. dreams; the database won't make eye contact."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
