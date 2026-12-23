# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/cryptokom-tech/makefun-washing-machine-sock/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/cryptokom-tech/makefun-washing-machine-sock/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the [make.fun bounty "The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock"](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf) — one line, 160 characters max: the washing machine's own first-person excuse for eating one sock.

## The line

> I kept the left sock as rent. You cram me past MAX every Sunday, run me on hot, and never once cleaned my filter — one sock is cheap.

133 characters. The joke turns on a petty machine settling a score: the sock it kept (the left one), the cycle it blames (the Sunday hot wash), and the owner habit it resents (cramming it past MAX, never cleaning the filter) — with the punchline, "one sock is cheap", landing in the final clause. No stock "it got lost" filler.

## How it works

`main.py` (Python 3.13, stdlib only) writes the line to `/output/entry.txt`, validates it (1–160 chars, single line, no leading/trailing whitespace), and round-trip self-checks the written bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
