#!/usr/bin/env python3
"""Worst Excuse for Missing the 9AM Standup - entry writer.

Writes the single-sentence Slack excuse to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
"""
import os

TEXT = "sorry I missed it \u2014 I joined the other team's Daily Sync at 9 and gave my whole update before I realised it wasn't ours."


def main() -> None:
    # Kit gate: UTF-8 text of 1-280 characters, not only white space;
    # the brief asks for a single sentence on one line.
    assert 1 <= len(TEXT) <= 280, "gate: 1-280 chars"
    assert TEXT.strip(), "gate: not blank"
    assert "\n" not in TEXT, "gate: single line"
    assert TEXT.endswith(".") and TEXT.count(".") == 1, "gate: one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
