#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD closing-price call for tomorrow
(11 December 2026) to /output/entry.txt.

Price anchor (10 December 2026, ~01:29 UTC, CoinGecko): BTC ~$49,598.
The call: BTC reclaims $50,240. The mechanism is spot ETF inflows --
fresh money into US spot Bitcoin ETFs absorbs the available supply and
carries price through the $50,000 round level, the first clean reclaim
of that psychological barrier after the slide below it.
"""

import os

CALL = (
    "BTC closes at $50,240 tomorrow as fresh spot ETF inflows lift it "
    "back through the $50,000 psychological level."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def validate_call(text: str) -> str:
    """Return the call if it is one valid sentence, else fail loudly."""
    if not (1 <= len(text) <= 160):
        raise SystemExit(
            f"error: call is {len(text)} chars, outside the 1-160 gate")
    sentence_ends = sum(
        1 for i, ch in enumerate(text)
        if ch == "." and not (
            i > 0 and text[i - 1].isdigit()
            and i + 1 < len(text) and text[i + 1].isdigit()))
    if sentence_ends != 1 or not text.endswith("."):
        raise SystemExit(
            "error: call must be exactly one sentence ending in a period")
    for anchor in ("$50,240", "tomorrow", "ETF"):
        if anchor not in text:
            raise SystemExit(f"error: call is missing anchor {anchor!r}")
    return text


def main() -> int:
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    text = validate_call(CALL.strip())
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {output_path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
