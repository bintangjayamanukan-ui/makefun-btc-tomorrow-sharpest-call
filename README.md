[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/bintangjayamanukan-ui/makefun-btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/bintangjayamanukan-ui/makefun-btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

Entry for the make.fun bounty
**"BTC Tomorrow: The Sharpest One-Line Call"**
(`u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`).

`main.py` writes one sentence — an exact BTC/USD price call for tomorrow
(11 December 2026) plus the single catalyst behind it — to
`/output/entry.txt`.

## The call

> BTC closes at $50,240 tomorrow as fresh spot ETF inflows lift it back through the $50,000 psychological level.

(110 characters — inside the 1–160 gate.)

## Why this call

Price anchor (BTC, 10 Dec 2026, ~01:29 UTC, CoinGecko):

| Anchor | Value |
|---|---|
| Last price | ~$49,598 |

The mechanism is **spot ETF inflows**, not vague momentum: fresh money
into US spot Bitcoin ETFs absorbs the available supply and carries price
back through the $50,000 round level — the first clean reclaim of that
psychological barrier after the slide below it. $50,240 is a modest
+1.3% move from the anchor, a realistic one-day reclaim rather than a
round-number guess. One direction, one level, one catalyst.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=./output/entry.txt python3 main.py   # local test path
```

The program is deterministic and self-contained: it needs no network and
no input files, so it runs identically in the grading sandbox.

## License

MIT — see [LICENSE](LICENSE).
