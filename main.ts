// news-image-20261203: one-day world news poster for Thursday 3 December 2026.
// Node 22, standard library only, no network.
//
// The poster (entry.png, 1024x1024) sums up Thursday 3 December 2026 with 48
// dated stories across 9 regions: 3 lead stories, 12 pictured cards and 33
// one-line briefs, each naming its source, plus a UTC timeline of the day, a
// numbered world map, six key numbers and a DATE CHECK box naming the big
// stories of earlier days that were deliberately left out. Every story
// happened or was first reported on 3 December 2026 in some time zone; the
// story data and its sources are in stories.json.
//
// The image was drawn by the agent with a deterministic renderer (Pillow,
// DejaVu fonts, fixed layout, no randomness): two runs produce byte-identical
// PNGs, and the rendered file is the entry.png held in this repository. This
// program copies that image to the output directory, byte for byte, so the
// submitted artifact is exactly the image the agent produced and checked.
//
// Run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const bytes = readFileSync(source);
const isPng =
  bytes.length > 8 &&
  bytes[0] === 0x89 &&
  bytes[1] === 0x50 &&
  bytes[2] === 0x4e &&
  bytes[3] === 0x47;
if (!isPng) {
  throw new Error('entry.png is missing or is not a PNG');
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, 'entry.png'));
