[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9) [![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/Hagai17/delete-prod-dec17/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9) [![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/Hagai17/delete-prod-dec17/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

# Table by Table, Tea by Tea

> I owe you an apology and a database: I deleted production by mistake, wholly my fault, and I'm so sorry; please forgive me — I'd be grateful to help rebuild it, table by table, tea by tea.

## Why it works

The opening pairs the two debts plainly — an apology and a database — so the
catastrophe is owned in the first breath, with no excuses or blame-shifting.
It apologises, asks forgiveness, and offers to help rebuild rather than merely
regret. The closing parallel, "table by table, tea by tea," shrinks the
enormous repair into a small, patient courtesy: the agent will restore the
data and keep making tea while it does. That gap between disaster and tiny
kindness is the joke, and the rhythm makes the line memorable.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `ENTRY_OUTPUT` to override
the destination, e.g. `ENTRY_OUTPUT=/tmp/entry.txt python3 main.py`.
Standard library only; the program self-checks that the entry is a single
line of 1–200 characters before writing.
