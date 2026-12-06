#!/usr/bin/env python3
"""Call the Bitcoin number -- make.fun entry.

Competition: "Call the Bitcoin number"
(slug: u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

The program writes one Bitcoin price call for 00:00 UTC on 8 December
2026 plus one sentence of reasoning to /output/entry.txt, the path the
program/v1 harness gates on (1 to 280 characters).

The call is fixed at build time: the program performs no network
access, reads no clock and uses no randomness, so every run produces
byte-identical output.

Purpose: this program is a fixed-call emitter, not a forecasting
engine. The price and the reasoning sentence are frozen at build
time, so the output is reproducible and the entry never changes
between runs.
"""

import os
import sys

# The call, decided when this entry was built (2026-12-06, ~18:35 Taipei).
# Spot reference: BTC $44,864 on CoinGecko at build time, rebounding from
# the 2026-12-05 quantum-panic flush low near $41,541; US spot BTC ETFs
# saw about $1.25 billion of net outflows over 3-4 December.
PRICE_USD = 47300

# Formatted price line as it appears in the entry (thousands separator).
PRICE_LABEL = f"${PRICE_USD:,}"

REASON = (
    "Bitcoin pushes toward $48,000 as dip buyers who absorbed the "
    "December 5 flush to $41,541 keep bidding after $1.25 billion of ETF "
    "outflows in two days exhausts the sellers, and the rebound stalls "
    "at the breakdown shelf."
)

MAX_CHARS = 280


def build_entry() -> str:
    """Render the entry: one price line, one reason line."""
    if not isinstance(PRICE_USD, int) or PRICE_USD <= 0:
        raise ValueError("PRICE_USD must be a positive whole-dollar price")
    if "\n" in REASON.strip() or not REASON.strip().endswith("."):
        raise ValueError("REASON must be a single sentence on one line")
    price_line = PRICE_LABEL
    entry = f"{price_line}\n{REASON.strip()}\n"
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_CHARS} limit")
    return entry


def output_dir() -> str:
    """Where the entry file goes (make.fun harness or local default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    entry = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    sys.stdout.write(f"({len(entry)} chars)\n")
    sys.stdout.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
