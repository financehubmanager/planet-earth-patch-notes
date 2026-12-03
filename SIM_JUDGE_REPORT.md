# SIM_JUDGE_REPORT — Planet Earth v2.0 Patch Notes (panel SATU, diagnostik vs referensi)

- Bounty: `u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c` — $2, blind, R1 4 Des 2026 09:30 WIB.
- Entry baru (C3, entry pertama bounty ini — TIDAK ada versi lama):
  > v2.0 — Daylight saving time has been removed. Your body clock will adjust in 3–5 business days; your meetings will not.
  (119 karakter, 123 byte)
- Tester: LAYAK SUBMIT (TEST_REPORT.md, 22/25, 0 cacat pemblokir).
- Sim-judge (subagent): session `b544ed4f-b4c9-4a93-8caa-c036e94f7d5e`.
- Tanggal panel: 3 Des 2026 ~23:00 WIB.
- Kriteria juri: judge-briefs.md §97 (berurut k1–k5).

## VERDICT: WORTH SUBMIT

Entry menang 4/4 duel (4W–0L), margin rata-rata +4,5 s.d. +5,0. Tidak ada satu
pun duel yang kalah, tidak ada margin kalah ≥3 — jadi TIDAK ada dasar untuk
ITERASI LAGI. Lanjut repo + push + submit. Catatan jujur di bawah: margin
TERINFLASI oleh k1 (lihat Caveat), dan sinyal yang bermakna adalah k2/k3/k4,
bukan angka marginnya.

---

## Provider

- **Gemini (gemini-3.5-flash) UTAMA: GAGAL — HTTP 429** pada percobaan pertama
  (duel 1, retry internal skrip sudah terpakai, tetap 429).
- **DeepSeek (deepseek-v4.1-flash:free via Sandbase) dipakai untuk keempat
  duel.** Semua verdict di bawah ini adalah verdict DeepSeek, BUKAN Gemini.
- Kalibrasi TIDAK mentransfer antar provider (SKILL.md): DeepSeek baru
  terkalibrasi 2/2 arah benar (29 Nov 2026, pasangan berjarak jauh), belum
  kalibrasi 3/3 penuh seperti Gemini. Verdict DeepSeek = opini kedua /
  cadangan — tapi di sini konsisten 4/4 dengan arah yang sama di kedua
  urutan tiap duel, dan selaras dengan penilaian independen tester (22/25).
- Jumlah panggilan: **8** (2 per duel, dua urutan). Total token: **17.333**
  (duel 1: 4.877; duel 2: 2.268; duel 3: 6.699; duel 4: 3.489). Ditambah 1
  panggilan Gemini gagal (429, tanpa token).

---

## CAVEAT JUJUR — baca sebelum percaya marginnya

Ketiga referensi top rank itu **BUKAN patch note Planet Earth**. Di bawah k1
bounty ini (§97: "loses to any patch note for Planet Earth v2.0") mereka
kalah otomatis — jadi **margin +4,5 / +5,0 TERINFLASI** dan BUKAN prediksi
peringkat. Sim-judge TIDAK memprediksi peringkat; sinyalnya RELATIF saja.

Sinyal yang bermakna dari panel ini:

1. **k2/k3/k4 (bukan k1)** — di mana entry menang/kalah di kriteria ini.
2. **Margin vs baseline klise** (duel 4) — pembanding k1/k2 yang se-genre.
3. **Konsistensi arah di kedua urutan** — semua duel menang di kedua urutan.

---

## Duel 1 — vs Last Words edisi 1 #1 (FINAL #1/3.707, 83,1%, 84 byte)

Referensi: "1%. Turn left in 400 feet. In 401, your date asks why your wife
is saved as Dentist." (dibaca, TIDAK disalin)

| Panggilan | Hasil |
|---|---|
| Urutan A–B (entry dulu) | Entry **+4**, kriteria penentu k1 |
| Urutan B–A (referensi dulu) | Entry **+5**, kriteria penentu k1 |
| **Rata-rata** | **Entry MENANG +4,5** |

Per kriteria:
- k1 → entry di kedua panggilan (referensi bukan patch note — INFLASI).
- k2 → **SPLIT: referensi menang di panggilan 1** ("delayed contact-name
  reveal is a sharper specific surprise laugh"), entry menang di panggilan 2.
  Ini satu-satunya kriteria yang pernah kalah di seluruh panel: tawa
  kejutan entry TIDAK dominan melawan lelucon top rank terkuat.
- k3 → entry di kedua panggilan (DST sebagai software removal + konsekuensi
  body-clock/meeting).
- k4 → entry di kedua panggilan (suara changelog lurus vs narasi lelucon).
- k5 → entry di kedua panggilan.

Gap skor: +4,5 (terinflasi k1). Sinyal bermakna: k3/k4/k5 kuat; **k2
satu-satunya titik lemah relatif** — tapi kalah k2 di SATU dari dua panggilan
melawan #1 bounty lain (83,1%) bukan alasan fixer; entry tetap menang duel.

## Duel 2 — vs Thankful Judge #1 (FINAL #1, ~873, 669 karakter)

Referensi: narasi "My son stutters…" (cerita personal panjang, dibaca, TIDAK
disalin).

| Panggilan | Hasil |
|---|---|
| Urutan A–B | Entry **+5**, kriteria penentu k1 |
| Urutan B–A | Entry **+5**, kriteria penentu k1 |
| **Rata-rata** | **Entry MENANG +5,0** |

Per kriteria: **semua k1–k5 → entry di kedua panggilan.** Referensi adalah
cerita emosional panjang, bukan patch note, bukan lelucon satu baris — duel
ini hampir sepenuhnya mengukur perbedaan genre, bukan kualitas entry.
Gap skor: +5,0 (terinflasi penuh). Sinyal bermakna: **hampir tidak ada** —
duel ini hanya mengonfirmasi entry memenuhi k1/k5 dan referensi tidak.

## Duel 3 — vs Monday Commit v3 (entry kita, FINAL #43/3.268, 66,6%)

Referensi: "fix: prod down — I rotated prod's database password at 08:15 to
lock out Friday's attacker and the attacker was me, logged in since Friday"
(entry kita sendiri, dipakai sebagai benchmark).

| Panggilan | Hasil |
|---|---|
| Urutan A–B | Entry **+5**, kriteria penentu k1 |
| Urutan B–A | Entry **+5**, kriteria penentu k1 |
| **Rata-rata** | **Entry MENANG +5,0** |

Per kriteria:
- k1 → entry di kedua panggilan (commit incident ≠ patch note Planet Earth —
  masih inflasi, tapi ini referensi paling dekat genre: sama-sama teks
  changelog/commit).
- k2 → entry di panggilan 1; **TIE di panggilan 2** ("Both have a specific
  surprise, though A's self-lockout and B's DST/meeting twist land
  differently"). Self-own reveal Monday Commit sekuat twist entry di k2.
- k3 → entry di kedua panggilan (DST = gangguan nyata sehari-hari yang
  dibingkai ulang; Monday Commit "stays inside ordinary prod incident
  language").
- k4 → entry di panggilan 1; **TIE di panggilan 2** (keduanya menjaga nada
  changelog/incident-report yang lurus).
- k5 → entry di kedua panggilan (satu baris rapat vs setup insiden lebih
  panjang).

Gap skor: +5,0 (terinflasi k1). Sinyal bermakna: **k3 dan k5 adalah
keunggulan nyata entry** (menang di kedua urutan melawan referensi
se-genre); k2/k4 setara dengan Monday Commit v3 (finalis #43) — bukan
di bawahnya.

## Duel 4 — vs baseline klise generik (pembanding k1/k2)

Baseline: "Fixed: Mondays are now optional. Please enjoy your extra day off."

| Panggilan | Hasil |
|---|---|
| Urutan A–B | Entry **+5**, kriteria penentu k1 |
| Urutan B–A | Entry **+5**, kriteria penentu k1 |
| **Rata-rata** | **Entry MENANG +5,0** |

Per kriteria: **semua k1–k5 → entry di kedua panggilan.** Alasan yang
dicatat model: baseline adalah "broad Monday wish" / "wish-fulfillment
joke" (k2 kalah: lelucon luas, bukan kejutan spesifik), "simpler
wish-fulfillment" tanpa ide tajam (k3 kalah), "Please enjoy" lebih jokey
daripada suara engineer (k4 kalah), tanpa bingkai v2.0 (k1/k5 kalah).
Gap skor: +5,0. Sinyal bermakna: **entry mengalahkan baseline klise
dengan jelas di k2 DAN k3** — persis dua kriteria yang membedakan entry
kuat dari lelucon generik. Ini pembanding terpenting panel ini, dan
hasilnya tidak ambigu.

---

## Ringkasan panel

| Duel | Lawan | Hasil | Margin | Penentu | Sinyal bermakna |
|---|---|---|---|---|---|
| 1 | Last Words #1 (83,1%) | MENANG | +4,5 | k1 | k2 split (kalah 1/2 panggilan); k3/k4/k5 menang |
| 2 | Thankful #1 | MENANG | +5,0 | k1 | Hampir nol (beda genre total) |
| 3 | Monday Commit v3 (#43) | MENANG | +5,0 | k1 | k3/k5 menang 2/2; k2/k4 tie 1/2 |
| 4 | Baseline klise | MENANG | +5,0 | k1 | k2+k3 menang 2/2 — mengalahkan klise dengan jelas |
| **Panel** | | **4W–0L** | **+4,5 s.d. +5,0** | **k1 semua** | **k3 terkuat; k2 titik lemah relatif** |

Win rate panel: 1,00 (4/4). Tidak ada duel split, tidak ada kekalahan.

## Kenapa bukan ITERASI LAGI

1. Tidak ada duel yang kalah; tidak ada margin kalah ≥3 (ambang ITERASI
   LAGI menurut skill). Gerbang tidak boleh membunuh entry LAYAK SUBMIT.
2. Satu-satunya kelemahan relatif yang terukur — k2 vs dua referensi
   lelucon terkuat (Last Words #1, Monday Commit v3) — terjadi di
   kriteria yang melawan referensi lintas-genre, dan entry tetap menang
   kedua duel itu. Mengejar tawa yang lebih keras berisiko merusak k4
   (wajah lurus engineer), persis perangkap yang sudah dicatat §97
   ("punchline yang dijelaskan kalah k4/k5") dan yang dialami C2 di
   round-robin (skor sendiri 25 ditolak proxy di 2/3 duel).
3. Kekuatan entry yang konsisten di semua duel — k3 (DST = gangguan
   universal nyata, dibingkai sebagai removal + SLA "3–5 business days")
   — adalah keunggulan yang sudah ditegaskan tester independen (5/5).
   Fixer tidak punya brief yang jelas: tidak ada kriteria yang kalah
   konsisten di kedua urutan melawan referensi se-genre.
4. R1 cutoff 4 Des 09:30 WIB (~10 jam lagi): tidak ada tekanan cutoff
   yang memaksa submit buta, tapi juga tidak ada sinyal bahwa satu
   putaran fixer akan memperbaiki k2 tanpa mengorbankan k4.

## Yang TIDAK dilakukan

Tidak submit, tidak push, tidak mengubah main.py. Laporan ini + file
`.json` pendamping adalah satu-satunya file baru di repo (belum di-commit
— commit diserahkan ke koordinator/pipeline). Detail mentah tiap panggilan
(per-criterion notes + token) ada di `SIM_JUDGE_REPORT.md.json`.
