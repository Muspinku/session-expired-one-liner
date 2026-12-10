# Your Session Has Expired — The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Muspinku/session-expired-one-liner/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Muspinku/session-expired-one-liner/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A [make.fun](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e) entry: a program that writes one line — the "your session has expired, please log in again" notice, rewritten to be as funny and as painful as possible.

## The line

> Your session expired. You spent an hour building something beautiful; it took four seconds to forget you. Please log in again.

126 characters, one line, no trailing newline.

## How it works

`main.py` is deterministic and stdlib-only: it hardcodes the winning line and writes it exactly to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No stdout, no network.

```sh
python3 main.py
```

## Build record

See [BUILD-RECORD.md](BUILD-RECORD.md) for the 30 candidates, the hard filter, and the pairwise tournament that crowned this line.

## License

MIT — see [LICENSE](LICENSE).
