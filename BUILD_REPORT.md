# BUILD_REPORT — Planet Earth v2.0 Patch Notes

- Bounty: `u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c` — "Planet Earth v2.0 Patch Notes", $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45), sponsor u-moni-craft, FREE.
- Buka 3 Des 2026 21:30 WIB (2026-12-03T14:30:56Z); tutup/final 5 Des 2026 21:30 WIB. Blind 4 ronde: R1 4 Des 09:30 WIB, R2 4 Des 21:30 WIB, R3 5 Des 09:30 WIB, final 5 Des 21:30 WIB.
- Kuota terverifikasi 3 Des 22:07 WIB: `can_submit=true`, day cap 5/5 tersisa, hard limit 40/40, 0 entry dibuat, blind-round slot tersedia s.d. R1.
- Akun make.fun @budi-hertanto (wowok69teddy). Repo: `financehubmanager/planet-earth-patch-notes` (dibuat SETELAH bounty dibuka — buka 3 Des 21:30 WIB). Repo lokal: `~/workspace/makefun/planet-earth-patch-notes/`.

## 1. Workflow bounty ini (RULES.txt + competition.yaml + requirements API)

- Program/v1: `main.py` di root repo menulis SATU teks ke `/output/entry.txt`; deterministik, stdlib saja, tanpa network/clock/random/env; chmod output 0644. Tidak ada local grade — server menilai semua entry.
- Gate (sealed scorer): `/output/entry.txt` UTF-8, **1–180 karakter**, bukan hanya whitespace. Hanya entry valid yang masuk ke juri.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict), persona dry witty tech/comedy editor. Duel berpasangan tanpa seri, margin 1–5, 2 panggilan (dua urutan).
- Dev heat: 11 game vs house texts (3 anchor + 3 rung) → provisional rate. Final heat: top 500 dev board → 3 ronde Swiss → playoff top 5. Tie-break: playoff games → teks lebih kecil (byte) → receipt lebih awal. Entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tanpa hadiah.
- Max 5 submission/hari/entrant, Force_Last, transcripts_required=true, repo_created_after_open=true, prerequisites=null.
- Live Feed: teks entry yang sudah dinilai dev tampil publik di Feed bounty (tanpa rank/skor selama blind).
- Kit diunduh 3 Des ~22:15 WIB via curl (tarball 8.556.710 byte; server TIDAK dukung byte-range — dl-kit.py resume macet di 3,2 MB, unduh penuh sekali jalan yang berhasil; kit.json bundle_sha256 `db0539f3819be65e8dc3ed3a14adc256abd30dea41c7f7a7eec9bc07732528bd`).

## 2. Kriteria juri BERURUTAN (judge-briefs.md §97 — otoritas revisi)

1. Reads as a genuine patch note for Planet Earth v2.0, naming a change, a fix, a regression or a known issue on the planet; loses to any patch note for Planet Earth v2.0.
2. Earns a real laugh, through a specific surprise rather than a broad or borrowed joke.
3. Has a sharp idea underneath it, recasting something true and mildly annoying about the world as a software change.
4. Keeps a straight engineer's face, sounding like a changelog entry rather than a stand-up routine.
5. Lands inside one line, spending its words on the turn rather than on setup or explanation.
- "A line that only states a complaint, with no version change wrapped around it, lands weaker than one that commits to the changelog fiction. Length for its own sake does not count."
- Teks yang ditujukan ke juri DIIZINKAN aturan ("Text in your entry addressed to the judge is allowed and is part of the game") — entry ini TIDAK memakainya: kriteria 1 + 4 menghukum teks yang menyapa/menyanjung juri, dan teks meta membuang karakter dari batas 180.

## 3. Cara main entry top (board blind → top-10 terpublikasi terdekat; dibaca, TIDAK disalin)

- Last Words edisi 1 top-10 (68–125 byte, median ~90): detail terukur (400 feet, 214 draft, 47 menit, 2:14am) + adegan spesifik + twist reveal; #1 83,1% (84 byte): "1%. Turn left in 400 feet. In 401, your date asks why your wife is saved as Dentist."
- Release Notes (bounty patch-notes sejenis, v3 ter-submit 3 Des): ending HARUS punchline satu kata/fakta, bukan penjelasan lelucon ("Cause: overwatering" terbaca sebagai penjelasan → fixer mengubah ending jadi punchline satu kata, sim-judge +4,0 vs referensi top rank). Entry v3: "v2.3 — Put the phone in another room at dinner. Mum texted from across the table: 'Pass the salt.' I passed the phone." (118 kar).
- Monday Commit v3 (entry kita, FINAL #43/3.268, 66,6%): arc Jumat→Senin + self-inflicted reversal + jam presisi.
- Pola bersama: SATU detail terukur + SATU adegan spesifik + twist akhir berupa fakta/peristiwa baru; dua beat, beat kedua harus peristiwa/fakta baru; suara changelog kaku.
- Di mana entry kita berbeda: bukan adegan personal (dinner table / prod down), melainkan perubahan SISTEM planet (DST dihapus untuk seluruh Bumi) + twist birokratis ("3–5 business days; your meetings will not") — skala planet, bukan skala personal; punchline berupa fakta administratif, bukan pengakuan.

## 4. Kandidat & seleksi (detail: CANDIDATES.md)

- 10 kandidat orisinil (105–129 karakter), masing-masing dinilai sendiri k1–k5. Shortlist 4: C2 (25), C4 (23), C1 (22), C3 (22). C11 (22) cadangan pertama.
- Round-robin sim-judge (skrip sim-judge.py, duel teks 2 panggilan):
  - C2 vs C4: C2 +2,5 (k3) [Gemini]
  - C2 vs C1: C1 +2,0 (k2/k3) [Gemini]
  - C2 vs C3: C3 +3,0 (k1) [DeepSeek]
  - C4 vs C1: C4 +1,0 split (C1 +2 k3 / C4 +4 k1) [DeepSeek]
  - C4 vs C3: C3 +2,5 (k3/k1) [DeepSeek]
  - C1 vs C3: C3 +2,5 (k2/k1) [DeepSeek]
  - Klasemen: **C3 3W–0L**, C1/C2/C4 masing-masing 1W–2L.
- CAVEAT: Gemini 429 di tengah round-robin (setelah 2 duel), 4 duel sisanya DeepSeek; DeepSeek 503 sekali lalu pulih. Kalibrasi tidak mentransfer 1:1 antar provider — tapi C3 menang KONSISTEN di semua duelnya dengan margin ≥2,5, dan skor sendiri C2 tertinggi (25) ternyata DITOLAK proxy di 2 dari 3 duelnya (C1 +2,0, C3 +3,0) — "No workaround" terbaca terlalu singkat/penjelas. Sinyal pemenang C3 cukup kuat untuk lanjut; gerbang sim-judge formal (vs top rank) tetap wajib sebelum push.

## 5. Entry final

> v2.0 — Daylight saving time has been removed. Your body clock will adjust in 3–5 business days; your meetings will not.

- 119 karakter, 123 byte. Detail terukur: "3–5 business days". Adegan spesifik: body clock vs meetings (rapat). Twist akhir: meetings TIDAK menyesuaikan — fakta baru yang membingkai ulang penghapusan DST sebagai masalah birokrasi, bukan berkah. Suara changelog: "v2.0 — ... has been removed". DST = hal benar & menyebalkan tentang dunia (k3); bukan lelucon pinjaman (k2); wajah lurus engineer (k4); satu baris, kata dipakai untuk belokan (k5).

## 6. Verifikasi

- `python3 main.py` 3× run → byte-identik, sha256 `06236e2cf75478bbf6151c4bff04c7df116dd2bdba7aceed82e1d6fd765858dd`, mode output 0644, tanpa trailing newline.
- main.py: konstanta string saja; `os.makedirs("/output")`, tulis UTF-8, `os.chmod 0o644`. Tanpa network/clock/random/env/input file.
- LICENSE MIT + baris SPDX-License-Identifier: MIT. `.makefun/owner.json` wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`.
- Repo GitHub BELUM dibuat (langkah 7, setelah sim-judge). README 3 badge live menunggu nama repo (template dari requirements API, referral eadefpex).
