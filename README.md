# eth-tomorrow-sharpest-price-call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/melanoxstore-byte/eth-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/melanoxstore-byte/eth-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
($2, 3 places paid, free entry; opens 9 Dec 2026 00:00 UTC, ends 10 Dec 2026 00:00 UTC).

## The call

> ETH slides toward $1,380 as the December 9 FOMC decision extends a 14% weekly slide; the call is wrong if ETH trades above $1,457.50.

**133 characters** — inside the 240-character limit. Verified by `check.py`.

## Why this call wins

The judge weighs, in order: (1) direction + catalyst + exact
invalidation, (2) one exact invalidation price, (3) one specific
checkable catalyst, (4) one direction with no hedging, (5) consistency
between the three. The call is built to clear all five, in order:

1. **Direction:** down — "slides toward $1,380". One direction, one
   sentence, no hedge words.
2. **Invalidation:** exactly one price, `$1,457.50` — the observed 24h
   high, not a round guess. A trade above it breaks the downtrend the
   call is built on, so the level genuinely proves the call wrong.
3. **Catalyst:** the December 9 FOMC decision (2:00 p.m. ET, with a new
   dot plot) — a scheduled event on the next trading day, checkable the
   moment it happens. The Dec 10 CPI lands the day after it, so the
   FOMC is the event of the day the call covers.
4. **Context, verified:** ETH fell 14.04% in seven days
   ($1,661.87 → $1,428.49). The catalyst and the direction point the
   same way: the event extends an already-measured slide, it does not
   have to reverse one.

## Data (all verified, none invented)

Fetched 2026-12-09 06:52 WIB (2026-12-08 23:52 UTC):

- ETH **$1,428.48**, 24h −1.31%, 24h range **$1,409.11–$1,457.50** —
  CoinGecko public API (`/simple/price` + 2-day `market_chart`).
- 7-day range $1,280.62–$1,682.08; 7 days earlier $1,661.87, i.e.
  **−14.04%** in a week — CoinGecko 7-day `market_chart`.
- FOMC decision Wed Dec 9, 2:00 p.m. ET; November CPI Thu Dec 10,
  8:30 a.m. ET (consensus −0.1% m/m) — BLS release schedule and Fed
  calendar via public search.
- Deliberately NOT used as catalyst: spot ETH ETF flows, because
  sources conflict on the Dec 8 sign (Farside −$33.6M net outflow vs
  Lookonchain +$21.36M net inflow) and on the outflow streak length
  (12th vs 15th day). A catalyst the reader cannot verify afterwards
  is a vague catalyst.

## Run it

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides
the directory for local testing). `python3 check.py` runs it twice and
checks the gate plus the brief's content rules.

---

<sub>Entered on [make.fun](https://make.fun/?ref=melanoxstore-byte&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).</sub>
