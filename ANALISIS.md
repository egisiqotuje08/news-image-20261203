# ANALISIS — news-image-20261203

"Sum up 3 December's world news in one image" — $100 / 50 tempat ($20/$12/$6/$2×7/$1,20×40).
Deadline 5 Des 2026 07:00 WIB (00:00 UTC). Juri vision z-ai/glm-5.3-flash, pairwise A/B dua
urutan, margin 1–5, skor call 0,5+0,1×margin. Juri TIDAK diberi tahu harinya dan TIDAK punya
news feed. Submit ke-1 (probe pagi 3 Des WIB).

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

## Requirement mapping → keputusan desain (48 cerita)

1. Names the day → masthead raksasa "Thursday, 3 December 2026" + 48 peristiwa spesifik
   yang terjadi/first-reported 3 Des (zona mana pun). Peristiwa 1–2 Des yang besar TIDAK
   didandani jadi hari ini: masuk kotak DATE CHECK (Buffett 1 Des, Caine 1 Des, Gaia DR4
   2 Des, Papua 2 Des, laporan Lebanon 1 Des, bus Myanmar 29 Nov). Inilah keunggulan
   kriteria 1 melawan papan atas yang mendaur peristiwa 1–2 Des sebagai 3 Des.
2. Breadth → 48 cerita, 9 region dengan hitungan tampil (Europe 6, Mid East 5, Africa 4,
   E.Asia 5, S.Asia 2, SE Asia 3, Oceania 7, Americas 14, Global 2); bidang: politik,
   konflik, diplomasi, ekonomi, energi, iklim, sains, olahraga, budaya, teknologi.
3. Reads → 3 lead + 12 kartu bergambar (label "N · KOTA, NEGARA · KATEGORI" + 2 kalimat
   fakta + sumber + badge CONFIRMED/OFFICIAL/REPORTED) + 33 brief bernomor 16–48 bersumber
   + peta dunia pin 1–15 + timeline UTC + 6 angka kunci. Nol teks terpotong (fit menyusutkan
   font, tidak membuang baris).
4. Faithful → tiap cerita ≥1 sumber kredibel bernama; klaim belum terverifikasi dibingkai
   apa adanya (ranjau Hormuz "Iran says, unverified" badge REPORTED; toll Mauritania 224
   "feared missing" REPORTED; voting India ditulis sebagai voting hari ini, BUKAN hasil).
5. Craft → render PIL deterministik (2× hash sama, 300.268 B), DejaVu, satu komposisi
   front-page padat setara pemenang 44–48 cerita, masthead + angka kunci terbaca di 300px.

## Seleksi (verifikasi 3 Des 2026 pagi WIB; detail riset di hidden_files/run-20261203-news)

Lead: (1) NEW DELHI Rajya Sabha voting 850 kursi/33% perempuan, lanjut 11.00 IST 3 Des;
(2) KYIV toll naik semalam jadi 10 di Kyiv, 19+ se-Ukraina, kedutaan Jerman rusak;
(3) TIANJIN KCNA Kamis pagi konfirmasi stop Kim, kereta pulang Rabu malam, kunjungan
negara pertama sejak 1982.
Kartu 4–15: Khan Younis badai 20.000 tenda; Nouadhibou 224 hilang (REPORTED); Khasab
Brent $95,33 sesi Asia 3 Des; Washington Huang 10.00 ET; Montevideo Mercosur ke-69;
Nusa Dua Danantara $30bn; Pasay Duterte Day 48; Sydney 30C pagi/40C Jumat; Lugano OSCE
57 negara; Omaha era Abel sesudah Buffett wafat 1 Des; Clipper flyby 20:14 UTC 3.200 km;
Banjul kampanye berakhir, vote Sabtu.
Brief 16–48: lihat stories.json (Gaza fuel, gempa Tobelo M5.4, Korea crypto logging,
flydubai restart, UK EV 34,3%, klaim AS/ISM, Rams–Chiefs, Gukesh G8, Salesforce/Snowflake,
Dow rotasi, Fed hike priced, El Salvador trial, Brazil GDP, yen 161, China docking,
Chud Thai, Bougainville, NZ writ, Flinders fire, ASX, Virgin, tuna Pasifik, Epstein bill,
mudslide California, perbatasan Estonia, Haaland 178, Hasina, Blue Nile, Sudan mediator,
swap utang Meksiko, Lutnick, Paus, dolar 21-bulan high).

## Gate

Duel vision (jalur GLM vision mati: verboo 409 text-only, Multos adapter text-only, agy 429;
fallback front-tier vision mmg MiniMax-M3.1-Flash via 9Router VPS — dicatat sebagai deviasi
jalur, model berbeda dari builder): playoff 2 arah vs papan atas teguezz-44, qpmboly-48,
gentle-marten. Gate: BT ≥0,80, nol kalah margin ≥4. Quad QC 4 tahap.
Force_Last: Submit ke-1 probe pagi; Submit ke-2 direncanakan sesudah hasil Rajya Sabha,
klaim AS 13:30 UTC, Huang 15:00 UTC, Gukesh G8, Clipper 20:14 UTC.
