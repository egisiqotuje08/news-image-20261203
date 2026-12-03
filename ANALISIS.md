# ANALISIS — news-image-20261203

"Sum up 3 December's world news in one image" — $100 / 50 tempat ($20/$12/$6/$2×7/$1,20×40).
Deadline 5 Des 2026 07:00 WIB. Juri vision z-ai/glm-5.3-flash, pairwise A/B dua urutan,
margin 1–5, skor call 0,5+0,1×margin. Juri TIDAK diberi tahu harinya dan TIDAK punya news feed.

## Brief juri (persis kit)

Entry: program menulis satu gambar ke /output/entry.png (PNG/JPEG utuh ≤1 MiB, ≤1024×1024,
jalan 2× byte identik, tanpa network). Hari berita = peristiwa yang terjadi ATAU first-reported
pada 3 Desember 2026 di zona waktu mana pun. Teks di gambar untuk juri diizinkan.
Tie-break seri: byte lebih kecil menang.

Kriteria berurutan (paling penting dulu; kriteria berbeda pertama memutuskan kecuali
belakangan berbeda jauh lebih besar):

1. It is one day's news and names that day: specific events of that day, recognisable in
   the image, and the date it sums up. An image that names no day, shows no news, is about
   a day before 13 November 2026, or shows as its day's news events you know happened
   before that date, loses to any that does not.
2. Selection and breadth: the day's most consequential stories, across regions and fields,
   not one country's or one beat's.
3. It reads: a viewer who missed the day can tell what happened from the image alone, each
   story clear from its picture and any short labels, with nothing self-contradictory,
   implausible or that you know to be false.
4. Faithful: what happened, as reported, without hype, or speculation shown as fact.
5. Craft: one clear composition, drawn or rendered cleanly, legible at about 300 pixels
   across, with no smears, artefacts or garbled text.

## Requirement mapping → keputusan desain

1. Names the day → masthead raksasa "THURSDAY 3 DECEMBER 2026" + 6 peristiwa spesifik
   yang terverifikasi terjadi/first-reported 3 Des (zona mana pun), dibingkai jujur
   (tributes, vote day, toll rises) bila peristiwa intinya 1–2 Des.
2. Breadth → 6 panel lintas region/field: Eropa-perang, Asia-diplomasi, Asia Selatan-politik,
   Amerika-finansial, sains antariksa, Afrika-migrasi + ticker energi/budaya.
3. Reads → tiap panel: ikon vektor programatik besar + headline ≤6 kata + angka kunci.
   Tanpa klaim yang belum terjadi (vote belum hasil → "VOTES TODAY").
4. Faithful → tiap cerita ≥2 sumber tepercaya; angka sesuai laporan (24 tewas se-Ukraina,
   8 di Kyiv; 100+ feared dead; 2,8 miliar bintang; 363–166 Lok Sabha 1 Des, vote Rajya
   Sabha 3 Des).
5. Craft → gambar programatik PIL (teks persis, nol garble), satu komposisi front-page,
   tipografi besar terbaca di 300px, PNG terkompresi rapi (tie-break byte kecil).

## Cerita terpilih (verifikasi 3 Des 2026 pagi WIB)

1. KYIV — drone Rusia menghantam pusat Kyiv, kedutaan Jerman rusak; korban naik jadi
   24 tewas se-Ukraina (laporan 3 Des). Sumber: Reuters, BBC, AAP, WireMinute.
2. BEIJING — kunjungan kenegaraan pertama Kim Jong Un ke China sejak 1982; Xi berjanji
   kerja sama lebih dalam; Kim pulang 3 Des. Sumber: AP, CNN, CSIS, Reuters/Yonhap.
3. NEW DELHI — Rajya Sabha voting 3 Des: Lok Sabha 850 kursi + 33% kuota perempuan
   (Lok Sabha lolos 363–166 pada 1 Des). Sumber: JagranJosh, Daily Jagran, Le Monde.
4. OMAHA — penghormatan dunia untuk Warren Buffett, wafat 96 (1 Des); tributes membanjir
   2–3 Des. Sumber: Berkshire Hathaway, Reuters, Barron's.
5. ANTARIKSA — Gaia DR4 memetakan 2,8 miliar bintang, 1,5 triliun observasi
   (dirilis 2 Des 12:00 CET = 3 Des 00:00 NZDT). Sumber: ESA, Nature, Scientific American.
6. MAURITANIA — 100+ dikhawatirkan tewas, kapal migran terbalik (IOM). Sumber: IOM/ReliefWeb,
   UN News, Reuters.
Ticker: Brent $96 tambang Hormuz · Michael Caine wafat 93 · "slopaganda" Oxford Word of 2026.

## Gate

Duel vision GLM: screen sapu bersih vs 2 ref lemah; playoff ≥42 duel 2 arah vs ≥6 ref kuat,
BT ≥0,80 nol kalah margin ≥4. Ultratier Astra prediksi rank 1. Quad QC 4 tahap.
Force_Last: Submit ke-1 probe dev rate vs house; iterasi sore/malam 3 Des bila perlu.
