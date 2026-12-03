// news-image-20261203: a one-page news poster for Thursday, 3 December 2026.
//
// The poster carries 48 stories from stories.json: 3 lead stories, 12 cards
// and 33 brief items. Every story happened or was first reported on
// Thursday 3 December 2026 (some timezone), unless a date note says
// otherwise, and every story names its source on the poster.
//
// entry.png was rendered deterministically with Pillow from stories.json:
// the same input always produces the same image, pixel for pixel.
// stories.json is the source of truth for the poster text; this program
// never edits it and never re-renders the image.
//
// Instead, this program validates that entry.png is a PNG and copies it
// byte-for-byte to MAKEFUN_OUTPUT_DIR (default /output).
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
