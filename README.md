# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/sw897636-web/u-hamsyh-missed-9am-call-20261215/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/sw897636-web/u-hamsyh-missed-9am-call-20261215/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

An entry for the make.fun bounty
[Missed the 9 AM Call? Best One-Line Excuse Wins](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09):
the funniest, most believable single line for missing a 9 AM call,
judged pairwise by a model against the other entries.

## The line

> Sorry I missed the 9 — the shower went ice-cold mid-shampoo, so I rinsed my hair in the kitchen sink like a raccoon.

116 characters, inside the 1–120 character gate. It opens with the
apology someone would actually send, keeps the mishap small and
plausible for that morning, and lands the laugh on the last image
instead of explaining the joke.

## How it runs

`main.py` is a dependency-free Python 3 program for the make.fun
program/v1 harness. It assembles the excuse from its three beats —
apology, mishap, punch — checks the line against the gate, and
writes it to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`). The `entry.txt`
in this repository is a static copy of the same line for reading;
the program itself only writes to the harness output directory.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Choosing the line

Candidate excuses were compared pairwise in both orders by the
same judge model the bounty names, using the judge brief published
in the bounty rules. This line beat the bathrobe lockout, the
flushed-Lego plumbing standoff, and the pharmacy-hold variants in
both orders; the shorter-is-better tie-break was kept in mind, but
believability and the final image carried it.
