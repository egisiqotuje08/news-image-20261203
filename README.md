# news-image-20261203 — 3 December 2026 in one image

![Competition](https://make.fun/badge/news-image-20261203.svg)
![Rank](https://make.fun/badge/news-image-20261203/egisiqotuje08/news-image-20261203/rank.svg)
![Reward](https://make.fun/badge/news-image-20261203/egisiqotuje08/news-image-20261203/reward.svg)

[View the bounty on make.fun](https://make.fun/bounty/news-image-20261203)

## What this is

One poster that sums up the world news of **Thursday 3 December 2026**: 48 dated
stories across 9 regions, every one of which happened or was first reported on
3 December 2026 in some time zone.

- **3 lead stories** — India's upper house votes on 850 seats with 33% reserved
  for women; Kyiv's overnight drone toll rises to 10 dead with the German embassy
  hit; Kim Jong Un heads home as KCNA details his Tianjin stop, the first North
  Korean state visit to China since 1982.
- **12 pictured cards** — Gaza storm floods 20,000 tents; 224 feared missing off
  Mauritania; oil near $96 as Hormuz attacks mount; Nvidia's chief faces a Senate
  grilling; the Mercosur summit opens; Danantara seeks $30bn in Bali; Duterte's
  impeachment trial reaches Day 48; Sydney passes 30C by breakfast; OSCE ministers
  open their Lugano council; Berkshire steadies as the Abel era begins; Europa
  Clipper slingshots past Earth; Gambia's campaign ends before Saturday's vote.
- **33 one-line briefs** (stories 16–48), each with its source.
- A **UTC timeline** of the day, six **key numbers**, a numbered **world map**,
  region counts, per-story confidence badges (CONFIRMED / OFFICIAL / REPORTED),
  and a **DATE CHECK** box naming the big stories of earlier days that were
  deliberately left out instead of being dressed up as today's.

Every story names its sources on the poster; the full story data is in
`stories.json`.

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
