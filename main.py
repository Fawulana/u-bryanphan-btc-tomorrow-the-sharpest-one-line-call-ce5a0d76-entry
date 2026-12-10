#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one decisive sentence -- an exact BTC/USD close call for tomorrow
plus the single catalyst behind it -- to ``<output_dir>/entry.txt``
(``MAKEFUN_OUTPUT_DIR`` if set, else ``/output``).

The call is computed deterministically from a market snapshot taken at
build time: same bytes on every run, no network, no clock, no randomness,
stdlib only.

Market snapshot -- Binance spot BTC/USDT, fetched at build time
2026-12-10 ~23:55 WIB (16:55 UTC) from data-api.binance.vision
(OKX spot agreed at $47,723.70):
    last $47,724.59, 24h open $50,785.44, high $51,100.24, low $47,182.44,
    24h change -6.03%, 24h volume 39,250 BTC.
The 4h candles form a straight lower-high / lower-low staircase off the
$51,100 top -- 50,434 -> 48,896 -> 48,477 -> 48,240 -> 47,240 -- with the
heaviest 4h volume (12,030 BTC) on the candle that broke $49,000. The last
4h candle bounced only ~$530 off the $47,182 low: no dip-buying conviction.

Derivation (all arithmetic on the snapshot above):
    day_range = high - low            = $3,917.80
    extension = 8.5% of day range    = $333.03 -> $333
    target    = low - extension       = $46,849.41 -> nearest $50 = $46,850
Thesis: breaking the day's low trips resting stops below $47,182 and the
cascade runs through thin bids under the $47,000 round number.
"""

import os

# Snapshot values (USD), as fetched at build time.
LAST = 47724.59
DAY_HIGH = 51100.24
DAY_LOW = 47182.44

# Extension past the day's low: 8.5% of the day's range.
EXTENSION_FRACTION = 0.085
ROUND_TO = 50


def _target_price():
    day_range = DAY_HIGH - DAY_LOW
    extension = round(EXTENSION_FRACTION * day_range)
    raw = DAY_LOW - extension
    return int(round(raw / ROUND_TO) * ROUND_TO)


def build_call():
    target = _target_price()
    low = int(DAY_LOW)
    return (
        "BTC closes tomorrow at ${:,d} as the break of the ${:,d} daily "
        "low triggers a stop-loss cascade through thin bids below "
        "$47,000.".format(target, low)
    )


CALL = build_call()

# The competition caps the text at 160 characters; fail loudly at build
# time rather than shipping an invalid entry.
assert 1 <= len(CALL) <= 160, "call is %d characters" % len(CALL)
assert CALL.count(".") == 1, "call must be a single sentence"
# Direction check: the call is a continuation lower, so the target must
# sit below both the last price at build time and the day's low.
assert _target_price() < DAY_LOW < LAST, "target must extend below the low"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(output_dir, "entry.txt"), "w",
                  encoding="utf-8") as f:
            f.write(CALL)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
