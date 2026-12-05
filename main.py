#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (make.fun).

Writes a single sentence -- the funniest/boldest prediction for Bitcoin and
AI agents in the week ahead -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run.
"""
import os

LINE = "Next week the AI agents that sold Bitcoin in the -$716M ETF flush at $41,679 rebuy at $61,000, rebrand the round trip as 'liquidity provision,' and charge their owners a performance fee."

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
