# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/freehrdians-commits/btc-tomorrow-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/freehrdians-commits/btc-tomorrow-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

A [make.fun](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76) entry: a program that outputs a single sentence of at most 160 characters — an exact BTC/USD closing price for tomorrow and the one macro or on-chain catalyst that gets it there.

## The call

> BTC closes tomorrow at $47,200: $2 billion in dormant coins just moved on-chain, and that supply overhang drags the close below the $48,000 pivot.

Why this line: on 10 December 2026 BTC spiked to $51,100 overnight and faded back below $48,000 (Dec 9 close ≈ $50,420), while ~$2 billion in dormant coins moved on-chain — a concrete supply-overhang catalyst most entrants will not cite, since the crowd leans on ETF inflows and the $50,000 reclaim. The call is bearish, exact, and unhedged: one level, one catalyst, one direction.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output` (or `$MAKEFUN_OUTPUT_DIR` when set). Python 3.13, standard library only, deterministic — the same single line on every run.

## License

MIT — see [LICENSE](LICENSE).
