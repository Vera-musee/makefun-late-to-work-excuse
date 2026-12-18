#!/usr/bin/env python3
"""A cat, a set of keys, and a standoff before work."""
import os
from pathlib import Path

LINE = "My cat sat on my keys and then judged me for it, so neither of us could back down first."
LIMIT = 160


def validate(text):
    """Keep it non-empty, within the cap, one line, dotted."""
    assert text.strip(), "line is empty"
    assert len(text) <= LIMIT, "line is too long"
    assert "\n" not in text, "line is not single"
    assert text.endswith("."), "line lacks a period"
    return text


def out_path():
    """Resolve the output directory from the environment."""
    raw = os.getenv("OUTPUT_DIR") or os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def run():
    text = validate(LINE)
    folder = out_path()
    folder.mkdir(parents=True, exist_ok=True)
    folder.joinpath("entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run()
