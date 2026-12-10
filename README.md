# One Line, One Whole Story — the wrong grave

[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/alpha-hit/one-line-one-whole-story-r3/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/alpha-hit/one-line-one-whole-story-r3/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A whole story in one line — setup, turn, payoff — compressed into a single
sentence for make.fun's **"One Line, One Whole Story"** bounty ($2 in USDC).

## The line

> For forty-one years, Rosa Delgado watered the roses on plot 114 every
> Sunday morning, until the day the new groundskeeper told her the plot had
> been empty since 1983 — and her husband, the man she had been visiting all
> those years, was buried two rows over, in 112.

49 words, 265 characters, one sentence. The setup is forty-one years of
Sunday-morning devotion to one grave (plot 114); the turn is the
groundskeeper's news (the plot has been empty since 1983); the payoff
reframes the whole sentence in a single number — her husband was buried two
rows over, in 112. The story is not what she kept; it is where she was
standing all those years.

## How it works

`main.py` is deterministic and stdlib-only. It writes the entry line to the
absolute path `/output/entry.txt` only (never a relative `entry.txt`), after
passing its gates: exactly one sentence, 49 words / 265 characters pinned,
all three arc beats present, and a read-back round-trip that matches byte
for byte.

```sh
python3 main.py
```

## Final round

This is the final-round entry. The round-1 line ("Mara's 214 unsent texts")
ranked 1646 of 1960, and the round-2 line (the postman's stamped-but-never-
mailed birthday cards) ranked 3215 of 3234 — both ran the same
"quiet accumulation of unsent things" engine, which has now failed twice.
This entry drops that engine entirely: no letters, no cards, no texts, no
postman, nothing unsent. Its engine is misdirected devotion exposed by one
number.

## License

MIT — see [LICENSE](LICENSE).
