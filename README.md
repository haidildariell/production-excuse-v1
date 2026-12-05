# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/haidildariell/production-excuse-v1/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/haidildariell/production-excuse-v1/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for the make.fun bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae

## What it does

`main.py` (Python standard library only) writes a single excuse line to
`/output/entry.txt` — the exact words a developer blurts out in the first
second after wiping the production database.

> DROP TABLE only removed the 214 tables we weren't using — my reflection in the monitor is sweating in crisp 4K.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output. No network access,
no files read.
