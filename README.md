[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Fawulana/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Fawulana/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

A small deterministic program (`main.py`, Python 3 stdlib only, fully
offline) that writes tomorrow's BTC close call — one exact price, one
specific catalyst, one sentence, 130 characters — to `entry.txt`.

The call: BTC closes tomorrow at $46,850 as the break of the $47,182 daily
low triggers a stop-loss cascade through thin bids below $47,000. That is
the whole entry: one sentence, one exact price, one named technical
catalyst, no hedge.

Built from live Binance spot data at 2026-12-10 ~23:55 WIB: BTC $47,724.59,
down 6.03% on the day after topping at $51,100.24, with a lower-high /
lower-low 4h staircase and the heaviest volume on the candle that broke
$49,000. The target extends 8.5% of the day's $3,917.80 range past the
$47,182 low, rounded to the nearest $50.

## Run

```sh
python3 main.py
```

Writes `<MAKEFUN_OUTPUT_DIR or /output>/entry.txt`. The output is the same
byte-for-byte on every run. Exit code is 0 even if the output directory is
not writable.

## License

MIT — see [LICENSE](LICENSE).
