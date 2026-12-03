// news-image-20261203 — poster berita satu halaman, Kamis 3 Desember 2026.
//
// Poster memuat 29 cerita dari stories.json: 3 lead, 11 kartu bergambar,
// 15 brief. Setiap cerita terjadi atau pertama dilaporkan Kamis 3 Des 2026
// (suatu zona waktu), kecuali tag tanggal menyebut lain (Mon/Tue/Wed);
// sumber tiap cerita tercantum di poster. Lead Kamis: klaim 918 drone,
// Nepal 3.915 dinyatakan meninggal, November pertama di atas 2C.
//
// entry.png dirender deterministik dengan Pillow dari stories.json:
// input sama selalu menghasilkan gambar sama, piksel demi piksel.
// stories.json adalah sumber kebenaran teks poster; program ini tidak
// pernah mengubahnya dan tidak pernah me-render ulang gambar.
//
// Tugas program ini: memvalidasi entry.png adalah PNG lalu menyalinnya
// byte-per-byte ke MAKEFUN_OUTPUT_DIR (default /output).
//
// Jalankan: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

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
