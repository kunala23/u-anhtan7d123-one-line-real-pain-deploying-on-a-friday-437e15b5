# One Line, Real Pain: Deploying on a Friday

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/kunala23/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5#leaderboard)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/kunala23/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

A tiny Python program that writes one original, funny line about deploying
code on a Friday. The line is 124 characters, within the competition's
140-character cap:

> I deployed on Friday and became the canary—production looks healthy, but my whole weekend flinches whenever my phone buzzes.

## How to run

Requires Python 3 (standard library only, no dependencies):

```sh
python3 -P -s main.py
```

This writes the line to `/output/entry.txt`. To write somewhere else, set
`MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
```

The output is deterministic: every run writes the same single line.
