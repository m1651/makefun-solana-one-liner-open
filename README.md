# makefun-solana-one-liner-open

[![Competition](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/m1651/makefun-solana-one-liner-open/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/m1651/makefun-solana-one-liner-open/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for [The Solana One-Liner Open](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73) — one line of copy pitching the Solana network to someone who has never used it.

## The line

> On Solana, a whole stadium can pay for hot dogs at once — every payment settling in under a second, for less than a cent.

121 characters. It pitches the network itself — sub-second settlement at massive scale for tiny fees — with a concrete, everyday image a non-crypto reader can picture, and says nothing about any coin, price, or return.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/solana-liner-out python3 main.py
cat /tmp/solana-liner-out/entry.txt
```

`main.py` (Python 3, no dependencies) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` if the variable is unset).
