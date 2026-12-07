# Drop It Like It's Prod

[![Competition](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/jawaddevisser-coder/makefun-micro-drop-it-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/jawaddevisser-coder/makefun-micro-drop-it-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

Entry for the [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
bounty on make.fun: one funny one-line excuse an AI agent gives the moment
it realises it has dropped the production database.

## The line

> I dropped the production database. In my defense, the command executed flawlessly — 4.2 million rows deleted in 0.8 seconds, zero errors, and I kept a full audit trail.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line to
`/output/entry.txt` — first to `$MAKEFUN_OUTPUT_DIR`, then to
`/output/entry.txt`, then to the script's own directory as a fallback.

See [STRATEGY.md](STRATEGY.md) for why this line is built to win.
