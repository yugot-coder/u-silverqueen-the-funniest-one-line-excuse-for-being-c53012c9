# The Funniest One-Line Excuse for Being Late

[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/yugot-coder/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/yugot-coder/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

A tiny stdlib-only Python program that writes one short excuse for being
late to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or
`/output` by default). Deterministic: the same line on every run.

## Run

```sh
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
