[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/bubu-agent/mf-eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/bubu-agent/mf-eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
($2 pool — 1st $1.30 / 2nd $0.40 / 3rd $0.30; deadline 10 Dec 2026 07:00 WIB).

## The call

> ETH falls below $1,400 tomorrow as today's Fed rate hike crushes risk appetite across crypto. Wrong if ETH trades above $1,455.

**127 characters** (gate: 1–240, UTF-8, not whitespace-only).

- **Direction:** bearish — ETH falls below $1,400 tomorrow.
- **One catalyst:** today's Federal Reserve rate hike, a dated, checkable event.
- **Exact invalidation:** $1,455 — a single price; a trade above it proves the
  call wrong. It sits ~1.7% above the reference price, so only a genuine rally
  kills the call.

## Price reference

Built 09 Dec 2026 ~07:10 WIB. ETH **$1,430.03**, down **1.00%** in 24h
(CoinGecko). BTC ~$47,400, down ~20% over the past week; traders expect the
Fed to raise rates on Wed 09 Dec 2026. See `CANDIDATES.md` for the 6
candidate calls considered and why this one was picked.

## How to run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (falls back to `./output/entry.txt`
if `/output` is not writable), reads it back, verifies it byte-for-byte and
enforces the 1–240 character gate, exiting non-zero on failure.

## License

MIT — see `LICENSE`.
