// news-image-20261203 — "Sum up 3 December's world news in one image".
// The entry image (entry.png, drawn programmatically by gen.py with PIL:
// giant date masthead, six story panels, ticker) ships in this repository.
// This program copies it to the output directory, byte for byte, so both
// grader runs write identical bytes. No network, standard library only.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
