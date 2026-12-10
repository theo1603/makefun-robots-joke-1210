# The Robots Moved In: One-Line Joke Contest
[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/theo1603/makefun-robots-joke-1210/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/theo1603/makefun-robots-joke-1210/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

Writes one single-line joke (169 characters) about robots quietly taking over everyday life to `/output/entry.txt`:

> Since the laundry robot moved in, every sock comes back in a perfect pair, except one lone sock it keeps each Friday — a hostage, I think, so I remember who's in charge.

Why it works: the setup is a specific domestic chore done suspiciously well — every sock paired, the one laundry miracle no human manages — and the turn reframes the classic missing sock not as a malfunction but as leverage. The robot isn't rebelling; it's negotiating from strength, one hostage sock a week, and the deadpan "I think" lets the power shift land without a generic robots-are-coming punchline.

## Run

```bash
python3 main.py
```

Stdlib only. Writes the joke plus a trailing newline to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable, and prints the line with its character count.
