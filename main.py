#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD closing-price call for tomorrow
(11 December 2026) to entry.txt. Standard library only.
"""

import os
from pathlib import Path

CALL = (
    "BTC closes tomorrow at $47,200: $2 billion in dormant coins just "
    "moved on-chain, and that supply overhang drags the close below the "
    "$48,000 pivot."
)

# Research grounding, 10 Dec 2026 (UTC morning):
# - BTC ~$48,000 after spiking to $51,100 overnight and fading back
#   below $48,000; Dec 9 close ~$50,420; 24h range $46,830-$51,100.
# - Catalyst: ~$2B in dormant coins moved on-chain (reported 10 Dec),
#   a supply overhang most entrants will not cite (the crowd leans on
#   ETF inflows / the $50k reclaim / CPI). The call is bearish and
#   unambiguous: an exact level below the $48,000 pivot, no hedge.
# - Length check: the sentence is 146 characters, one line, <= 160.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "call must be a single line"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
