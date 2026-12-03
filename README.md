# news-image-20261203 — 3 December 2026 in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/egisiqotuje08/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/egisiqotuje08/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

[View the bounty on make.fun](https://make.fun/bounty/news-image-20261203)

## What this is

One poster that sums up the world news of **Thursday 3 December 2026**: 48 dated
stories across 9 regions, every one of which happened or was first reported on
3 December 2026 in some time zone, unless date-noted on the poster.

- **3 lead stories** — Ukraine mourns 24 dead in the Thursday toll update (BBC
  counts 25; 10 in Kyiv, 6 at a Kharkiv bus station; German embassy and Opera
  damaged; Kharkiv mourns Thursday); a Houthi cruise missile is intercepted
  over Riyadh at 01:59 local Thursday, debris injuring four; Kim Jong Un heads
  home as KCNA confirms his Tianjin stop — his 7th China trip and the first
  North Korean state visit in 44 years.
- **12 pictured cards** — Israel rejects the UN's Lebanon war-crimes report
  (published Tuesday, date-noted); India's upper house votes Thursday on the
  850-seat package (government counts 175 vs the 163 mark); 224 feared dead
  off Mauritania with IOM still verifying; the Epstein files bill reaches
  Trump's desk; Brent at $95.53 with Hormuz mine claims unverified; South
  Korea's top court upholds a 5-year term for Kim Keon Hee (9 years in all)
  on the martial-law anniversary; November is the first month above 2C
  (Copernicus +2.05C); Hasina defers her 16 December return; Gukesh must win
  Game 8; Europa Clipper flies by Earth at 20:14 UTC; Nvidia's chief faces
  the Senate; Gaza's storm floods 20,000 tents on day two.
- **33 one-line briefs** (stories 16–48), each with its source — including
  Newcastle's 2-1 win over Manchester United, the 122-body Cape Town funeral
  fraud probe, Estonia's Russia border shut on day three, and Bougainville
  keeping its goal after the 81-25 vote.
- Six **key numbers**, a numbered **world map**, per-story confidence badges
  (CONFIRMED / OFFICIAL / REPORTED) and Thursday timestamp chips, and a
  12-line **DATE CHECK** box naming the big stories of earlier days that
  rivals dress as today's — Spain's Nov 29 election, the Nov 27 MSF clinic
  strike, Buffett's Dec 1 death, Gaia DR4, and more.

Submit ke-6 rebuilds the poster for legibility: lead scenes nearly double in
height with bold stat chips, navy masthead and key-number bands, scene-top
cards in four columns, and larger supporting type throughout — while keeping
the date discipline of Submit ke-5 and adding Thursday's fresh verdicts
(Seoul, Copernicus, Hasina) with the Kyiv toll reconciled as 24 killed,
BBC counts 25.

Every story names its sources on the poster itself; the complete story
dataset behind the poster lives in `stories.json`.

## How it is built

The poster was drawn by the agent with a deterministic renderer (Pillow, DejaVu
fonts, fixed layout, no randomness, no network): two runs produce byte-identical
1024×1024 PNGs, and the rendered file is the `entry.png` in this repository.
`main.ts` (Node 22, standard library only) copies that image to
`MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), byte for byte. All
scenes are drawn, not photographed; no borrowed artwork.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
