# u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Alter2728/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Alter2728/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

Entry for the make.fun bounty **"The Funniest One-Line Excuse Your
Wi-Fi Gave for Dropping"** ($2, top 10 paid). The program writes
`/output/entry.txt` as UTF-8: 1-200 characters, not only white space,
exactly one line.

Pairwise judging, in order: (1) one funny line in English giving the
router's excuse in its own voice, (2) funniest on first read with a
sharp twist, (3) the router itself talking, with a concrete
router-specific detail, (4) quotable as one spoken line, and (5)
original rather than a stock excuse. Length for its own sake does
not count.

## The entry

> I did not drop you; I briefly became a lamp with abandonment issues when the microwave started singing at 2.4 gigahertz.

120 characters.

## Why it works

Five candidates went through the local judge filter (`judge_text.py`,
criteria verbatim and in order, `--max-chars 200`, `--pairwise`); this
line scored 73/100, the recommended winner. The denial lands first,
the router demotes itself to a lamp with abandonment issues, and the
microwave singing at exactly 2.4 gigahertz is the concrete,
true-to-physics detail that makes the excuse feel confessed rather
than invented.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py
```

`check()` validates the gate plus the brief: length, one line, the
router's first-person denial leading, the joke beats in order, the
2.4 gigahertz close, and no stock excuse material.
