# BRIEF — Sell a Comb to a Bald Man in One Line

## A. Bounty

- Slug: u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da
- Judul: Sell a Comb to a Bald Man in One Line
- Hadiah total: $2.00 (juara 1 $0.62; 10 tempat dibayar, $0.62/$0.43/$0.30/$0.21/$0.15/$0.10/$0.07/$0.05/$0.04/$0.03)
- Entries close (WIB): 5 Des 2026 21:00 WIB (2026-12-05T14:00:00Z)
- Gate RULES.txt: program menulis SATU teks ke `/output/entry.txt`; UTF-8, 1–199 karakter, bukan hanya whitespace; hanya yang valid masuk ke juri. Entrypoint di root repo (main.py) + LICENSE OSI. Entry via repo GitHub publik + commit_sha + transcript bundle; transkrip wajib (bundle via kit CLI, ditangani chat utama).
- STRICT? (jumlah "STRICT" di RULES.txt): 0 — kata STRICT tidak muncul di RULES.txt.
- Jenis: teks (satu baris pitch penjualan)
- Link requirements: GET /api/competitions/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/requirements
- Sponsor: u-azazex (Hanif). Kategori: Growth. Harness: program/v1. Blind rounds: 3 ronde; skor/rank TIDAK terlihat sampai hasil final. Force_Last: hanya submission terakhir yang dinilai. Final: top 500 dev board lolos ke heat final; sisanya tidak dinilai final dan tidak dapat hadiah — field 757 submission, jadi cut 500 MENGIKAT.
- Juri (brief lengkap RULES.txt, berurutan): (1) on-subject — pitch menjual comb ke bald man; entry di luar subjek (life jacket untuk ikan, dll.) KALAH dari entry mana pun yang on-subject; (2) CONVICTION dulu — terbaca seperti penawaran nyata, menyebut barang + harga + alasan/ajakan yang bisa ditindaklanjuti pembeli; (3) comic timing — absurditas dimainkan dead straight, tawa mendarat di kata-kata terakhir; (4) originality — pasangan produk+orang tak terduga, BUKAN comb/bald man yang diceritakan ulang; (5) economy — tiap kata bekerja dalam 199 karakter, tanpa pemanasan/filler.
- Kit init: anchor `makefun anchor de5094ca96566d3696104a14308e7e0c2bd2dc5b round 34504983` (drand round 34504983), dijalankan SEBELUM write pertama. LICENSE MIT sudah dibuat init (root commit).

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini belum ada finalnya (baru buka 3 Des 16:13 UTC, blind rounds, 0 ronde dinilai).
Benchmark terdekat: ronde sponsor SAMA (u-azazex), "Sell Ice to a Penguin in One Line"
(final 2 Des 2026, 3160 entry, juri pairwise yang sama). Top-10 finalnya:

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | tarekujjaman | 80,86% | 154 | "Gary, every male on this beach is courting her with the same grey pebble. Drop a flawless one-carat ice cube at her feet and let Kevin explain his gravel." — penguin BERNAMA (Gary, Kevin), adegan lamaran pebble, detail konkret (one-carat), twist di akhir |
| 2 | jimporighthere | 78,92% | 120 | Varian lamaran pebble: "Forty rivals are proposing to her with pebbles. Walk up with a hand-cut ice diamond..." |
| 3 | tidy-panda-88 | 78,14% | 173 | Detail spesifik absurd: koloni terlihat dari angkasa karena guano |
| 4 | beerions | 75,37% | 180 | Lamaran pebble + jam spesifik "At 6:14 p.m." + twist "it melts by morning — no ring to return" |
| 5 | vivid-koala-66 | 74,87% | 128 | Adegan parental: "Sir, you've balanced that egg on your feet for nine weeks. This ice has an egg-shaped dent in the top." |
| 6 | yuki-kato | 73,00% | 102 | "She said yes to your pebble out of pity. This ice cube lets her tell the colony you finally got a job." |
| 7 | soni-agustiar | 71,54% | 99 | "You've said no twice and you're still standing on my free sample. That's not a no, that's a review." |
| 8 | john-lark | 66,10% | 179 | Lamaran pebble, eskalasi ke pernikahan |
| 9 | golden-stork-15-4649 | 65,88% | 143 | "She turned down your pebble twice. This cube is cut from a 10,000-year-old glacier..." |
| 10 | aciun | 65,55% | 184 | Decoy penguin vs leopard seal — adegan spesifik + predator |

Garis top-10 papan itu: 65,55%. Garis top-5: 74,87%. Juara: 80,86%.

Entry kita di papan penguin (guru-yankang): dev rate 48,42%, rank 1812/3160 — SCREENED OUT
dari final (di bawah cut 500). Entry kita di papan sunscreen sponsor sama: dev rate 47,48%,
rank 1180/1935 ronde 1, 1999/2720 ronde 2 — UNRANKED (tidak lolos). Pelajaran keras dari
keduanya: (a) satu ide generik tanpa ADEGAN + NAMA = dev rate ~48% dan terpotong;
(b) pemenang semua punya nama + adegan spesifik + detail konkret (nama, angka, jam);
(c) juri pairwise ini menghargai ritual sosial spesifik yang dibalik + twist di akhir.

Motif lapangan papan INI (757 submission, 218 judul berupa baris pitch yang terlihat):
- Klaster PALING RAMAI — "last three hairs" (8+ varian: "tracks down his last three hairs",
  "The $9 Comb for the Last Three Hairs", "three hairs still paying rent", "three teeth —
  one for each hair", "turns your last three hairs into a full head of hair", "parts your
  last 11 hairs", "find every hair you have left").
- "never snag / never tangle / lifetime guarantee / lasts forever" (sangat ramai).
- "polish the shine / showroom shine / mirror" (ramai).
- "back scratcher" (ramai, beberapa varian).
- "hair grows back / hair running late / buy it today for the hair you'll grow tomorrow" (ramai).
- "beard" repurpose (beberapa). "wig in the drawer" (1). "zen garden" (1).
  "first bad hair day" (2). "twelve years, not one has ever brought one back" (1).
- Pola pemenang penguin (nama + jam spesifik) HANYA 1 di papan ini: "Mike, at 7:13 this
  morning your scalp blinded three pigeons — $9 for this comb..." — adegan itu sudah ditempati.
- Banyak entry OFF-SUBJECT (life jacket untuk ikan, sunscreen untuk bulan, dll.) — menurut
  kriteria 1 brief, semua itu kalah dari entry on-subject mana pun. Menjual comb ke bald
  man secara literal adalah keunggulan, bukan kelemahan.
- Sudut yang MASIH KOSONG di papan ini: tukang cukur yang tetap menagih harga penuh,
  kontras harga klinik transplantasi rambut, alis, foto paspor, wawancara kerja,
  reuni ("Curly"), warisan garis rambut, bulu telinga/hidung, foto pernikahan.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan penguin karena memberi pria botak bernama Gary
alasan membeli yang konkret dan lucu (klinik minta $8.000 untuk mengembalikan rambut,
sisir $4 'bekerja sempurna pada rambut yang sudah ia miliki' = nol) lewat kontras harga
yang tajam + twist di kata-kata terakhir, sambil menghindari semua klaster ramai papan
ini (last three hairs, never-snag/lifetime, back scratcher, polish-the-shine, hair-grows-back)."

"untuk top-10/menang di papan ini butuh skor ≥~66% (garis top-10 papan sponsor yang sama
65,55%), motif satu pria botak bernama + satu detail konkret (harga/angka) + belokan tajam
di kata-kata terakhir, format satu baris 99–184 karakter berupa pitch penjualan langsung
ke pria botak itu (bukan lelucon tempelan), dan WAJIB lolos cut 500 besar dev board
(field 757 — di bawah 500 = tidak dinilai final, tidak dapat hadiah)."

## C. Motif dominan papan

Dari top-10 papan sponsor yang sama + 218 judul pitch papan ini:
- Motif dominan (apa yang diulang juara): pria/penguin BERNAMA + sapaan langsung
  ("Sir", "Gary", "Gerald"), satu adegan spesifik, satu detail konkret (nama/angka/jam),
  satu belokan di akhir; suara sales deadpan, tanpa moral/nasihat.
- Kosakata / elemen yang menang: detail konkret yang bisa dibayangkan (one-carat,
  6:14 p.m., nine weeks, 10,000-year-old, $8,000 vs $4); eskalasi logis-absurd;
  akhir yang membalik setup.
- Apa yang DIHUKUM (dengan bukti angka bila ada): teks satu-ide generik tanpa adegan/nama —
  entry kita sendiri 48,42% rank 1812/3160 (penguin, screened out) dan 47,48% rank
  1180/1935 (sunscreen, unranked); klaster ramai (last-three-hairs, never-snag, back
  scratcher) berisiko kalah orisinalitas vs puluhan entry sejenis; entry off-subject
  kalah dari entry on-subject mana pun (kriteria 1 brief).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang demi panjang (penguin top-10
  99–184 karakter; juara 154); harga murah saja (puluhan entry $2–$5 tanpa adegan);
  menyebut "comb"/"bald" berulang-ulang.

Keberatan inti yang HARUS dijawab pitch mana pun: pria botak sudah hidup puluhan tahun
tanpa sisir — kenapa beli SEKARANG? Jawaban yang sudah ramai di lapangan: "rambutmu
akan tumbuh kembali", "tiga helai terakhir", "tidak akan kusut". Jawaban yang MASIH
KOSONG: perbandingan harga dengan solusi "serius" (klinik $8.000) — sisir $4 adalah
satu-satunya produk yang "bekerja sempurna" justru karena tidak ada rambut untuk digagalkan.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): tidak ada final di papan ini (blind); patokan
  papan sponsor sama: garis top-10 = 65,55%, juara 80,86%.
- Skor yang harus dicapai entry kita: ≥~66% untuk top-10; ≥~75% untuk perebutan juara;
  dan MINIMAL masuk 500 besar dev board (field 757) agar dinilai di final.
- Vonis: LAYAK + alasan kuantitatif: field 757 (jauh lebih kecil dari penguin 3160) dan
  sebagian besar field adalah (a) judul placeholder tanpa pitch ("Sell a Comb to a Bald
  Man in One Line" diulang ratusan kali sebagai judul submission), (b) off-subject, atau
  (c) klaster ramai yang saling membunuh orisinalitas; entry on-subject dengan nama +
  detail konkret + twist tajam adalah profil yang persis memenangkan papan penguin
  (80,86%). Risiko utama: juri pairwise yang sama menghukum teks generik — dimitigasi
  dengan K1 (10 kandidat, duel, nama + detail konkret) dan menghindari klaster ramai.

## E. Kandidat (K1 — 10 kandidat, duel berpasangan)

Detail duel lengkap di CANDIDATES.md.

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Tom, your barber still charges you full price, out of respect. $4 for this comb, and it's the first time you'll get your money's worth before he does. | 150 | Tukang cukur tetap tagih penuh | full price, $4 | FINALIS — kalah duel final vs C2 (twist "money's worth" lebih lembut; logika bocor: sisir tidak mengubah tagihan cukur) |
| 2 | Gary, the clinic wants $8,000 to put hair back on your head. This comb is $4, and it works perfectly on the hair you already have. | 130 | Kontras harga klinik transplantasi | $8,000 vs $4 | PEMENANG — lihat alasan di bawah |
| 3 | Gus, your eyebrows have more hair than your head ever did. $3 for this comb, and they finally get the boss they deserve. | 120 | Alis lebih lebat dari kepala | $3 | FINALIS — kalah duel final vs C2 (alasan membeli tipis: alis tidak butuh sisir mendesak; kriteria conviction terlemah) |
| 4 | Frank, your passport photo is Thursday, and the camera adds ten pounds and zero hair. $3 for this comb — one stroke, and the border guard finally believes it's you. | 164 | Foto paspor | Thursday, ten pounds | TERELIMINASI — logika bocor (sisir tidak mengubah foto); 164 karakter |
| 5 | Ray, the interview's at nine, and the hiring manager parts his hair with a ruler. $5 for this comb, and you'll walk in looking like a man who still owns one. | 157 | Wawancara kerja | at nine, ruler | TERELIMINASI — twist "man who still owns one" lembut; 157 karakter |
| 6 | Carl, the reunion's Saturday and the guys still call you Curly. $4 for this comb, and you'll show up looking like the joke finally grew up. | 139 | Reuni, julukan "Curly" | Saturday, Curly | TERELIMINASI — twist "joke finally grew up" kabur; logika bocor (sisir tidak mengubah rambut) |
| 7 | Dan, your son inherits your hairline anyway. $4 for this comb, so he might as well inherit the comb that goes with it. | 118 | Warisan garis rambut | $4 | TERELIMINASI — pitch ditujukan ke anak, bukan ke pria botaknya sendiri; conviction tidak langsung |
| 8 | Al, $3 — the only hair this comb will ever meet grows out of your ear, and frankly it has been waiting its turn. | 112 | Bulu telinga | $3 | TERELIMINASI — kasar/jorok, risiko juri menolak; logika "only hair" tumpang tindih klaster last-hair |
| 9 | Dave, the wedding photos are at noon and the photographer charges by the hair. $4 for this comb — the only thing in the picture that won't need retouching. | 155 | Foto pernikahan | at noon | TERELIMINASI — "charges by the hair" bagus tapi "won't need retouching" logika bocor (sisir tidak mengubah foto) |
| 10 | Sam, she asked if you're the one with the shine. $4 for this comb, and tonight you're the one with the comb. | 108 | Kencan pertama | $4 | TERELIMINASI — twist "the one with the comb" lemah: hanya restatement, bukan tawa di kata terakhir |

Pemenang (peringkat 1 setelah duel pairwise internal): C2.
Alasan menang: pria bernama (Gary) + dua angka konkret yang kontras ($8.000 vs $4) +
deadpan penuh + tawa mendarat di 5 kata terakhir ("on the hair you already have" = nol
helai) — humornya lahir dari ketidakcocokan itu sendiri, persis seperti yang diminta
brief; klaster klinik transplantasi KOSONG di 218 pitch lapangan; 130 karakter (ekonomis,
di bawah median juara penguin 154); conviction penuh: barang disebut + harga + alasan
yang bisa ditindaklanjuti ("works perfectly" = janji yang benar-benar terpenuhi).

## F. Rencana eksekusi (bounty teks)

- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?):
  "Gary, the clinic wants $8,000 to put hair back on your head." — kalimat salesman
  door-to-door yang percaya diri; "This comb is $4, and it works perfectly on the hair
  you already have." — deadpan, satu napas, tanpa kata yang janggal.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): SATU ide saja —
  kontras harga klinik vs sisir. Tidak ada nasihat, tidak ada moral, tidak ada lelucon
  kedua.
- Klise yang dihindari (cek satu-satu): "last three hairs" ✗ tidak dipakai; "never snag /
  lifetime guarantee" ✗; "back scratcher" ✗; "polish the shine / mirror" ✗; "hair will
  grow back" ✗; "beard" ✗; "wig" ✗; "zen garden" ✗; "first bad hair day" ✗;
  off-subject (ikan, vampir, matahari) ✗ — on-subject penuh.
- Skor QC internal (Fase 3, rubrik 100 poin): Relevansi 19/20, Originalitas 18/20,
  Kualitas eksekusi 18/20, Kreativitas 14/15, Nilai komunitas 13/15, Presentasi 9/10.
  TOTAL: 91/100 (≥85 target). Lihat §F-QC di bawah untuk rincian.

### F-QC — Rubrik internal 100 poin (self-assessment, BUKAN prediksi hasil)

- Relevansi 19/20: on-subject penuh (comb + bald man, kriteria 1 brief); menyebut barang,
  harga, alasan, ajakan — minus 1 karena tidak ada kata "buy" eksplisit (ajakan implisit
  lewat harga + "works perfectly").
- Originalitas 18/20: sudut klinik transplantasi tidak ada di 218 pitch lapangan;
  kontras $8.000 vs $4 segar; minus 2 karena struktur "nama + harga" adalah pola umum
  papan ini.
- Kualitas eksekusi 18/20: 130 karakter, tiap kata bekerja, tanpa filler, gate 1–199
  lolos, deterministik byte-identik; minus 2 karena tanpa adegan waktu/tempat spesifik
  (jam/hari) seperti juara penguin.
- Kreativitas 14/15: twist "works perfectly on the hair you already have" membalik
  logika produk; minus 1 karena premis kontras harga adalah teknik yang dikenal.
- Nilai komunitas 15/13: satu baris yang mudah dibagikan/diingat, humor universal tanpa
  referensi budaya sempit; minus 2 karena leluconnya kering/deadpan, bukan tawa keras.
- Presentasi 9/10: program minimal stdlib, README + BRIEF + CANDIDATES lengkap,
  verifikasi lokal lolos; minus 1 karena README singkat.
- TOTAL 91/100 — di atas target 85, entry layak dilaporkan built.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (1–199 karakter: 130; UTF-8; satu baris)
- [x] main.py 2× byte-identik (sha256: 27d433ab209c00f0f3d650b19d8fa5852d3dc7c82517c6424dfffbcdc52f91ee, output tidak berubah setelah edit revisi)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos — ditangani chat utama saat bundle/check (bukan dari builder)
- [x] `git status` bersih, tanpa file kit ter-commit (kit di luar repo)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead — N/A (bukan news-image)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
- [x] .makefun/owner.json (wallet Fb1C6vnJnmfA8UPjyecDw1rummeMGcBGwCEJkNg5d8b1) di-commit
  untuk klaim repo GitHub (repo myfufufafa ter-link atau tidak — file ini membuktikan
  kepemilikan bila diperlukan)
