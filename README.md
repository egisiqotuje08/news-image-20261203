# 3 DECEMBER 2026 — 6 STORIES, 5 REGIONS, 1 DAY
[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/egisiqotuje08/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/egisiqotuje08/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry in make.fun's [Sum up 3 December's world news in one image bounty](https://make.fun/bounty/news-image-20261203).

One programmatic front page for Thursday 3 December 2026: a giant date masthead,
six story panels (Kyiv drones hit the German embassy · Kim's first state visit to
Beijing since 1982 · India votes on 850 seats and 33% for women · the world mourns
Warren Buffett · Gaia maps 2.8 billion stars · a boat capsizes off Mauritania),
and a ticker (Brent $96 on Hormuz mines · Michael Caine dies at 93 ·
'slopaganda' is Oxford's Word of 2026). Every story verified against at least two
trusted sources for 3 December 2026 (happened or first reported that day).

`gen.py` draws `entry.png` (1024×1024) with PIL — vector icons and rendered text,
no AI-image lettering. `main.ts` copies `entry.png` to the output directory,
byte-identical across runs, no network.

Run it: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`
