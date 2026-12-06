#!/usr/bin/env python3
"""Write one prediction to /output/entry.txt.

One Line, 2027 ($2, ends 2026-12-06 22:00 CST): a single sentence, at
most 200 characters, predicting something about Bitcoin, gold or AI in
2027 — a call with a spine, not a forecast memo.
"""
import os

LINE = "In 2027 the first AI agent will earn a salary, file its own taxes, and ask HR for a raise — and HR will approve it before lunch."

def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
