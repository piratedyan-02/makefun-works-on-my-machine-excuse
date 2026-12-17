#!/usr/bin/env python3
"""Write entry text to /output/entry.txt.
Entry for make.fun bounty "Works on My Machine: The Funniest One-Line AI Excuse" ($2, https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8), by @piratedyan-02.
Gate: 1 to 280 characters. 127 characters, fixed and deterministic.
"""
import os
from pathlib import Path
LINE = 'It works on my machine — I checked three times, deleted the failing logs, and now the evidence and I are in complete agreement.'
def main() -> None:
    assert 1 <= len(LINE) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
