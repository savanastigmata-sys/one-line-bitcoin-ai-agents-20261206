#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (make.fun).

Writes a single sentence -- the funniest/boldest prediction for Bitcoin and
AI agents in the week ahead -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run.
"""
import os

LINE = "Bitcoin closes next week at $58,400 — the -$716M ETF sellers return Monday to buy back the $41,679 low they made, and the AI agents that sold it to them bill the round trip as 'alpha'."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
