---
name: forward-test-scalp
description: |
  Forward test (paper trade) futures scalp dua mesin milik Bayu: FUTURE koin besar dan
  MEME FUTURE (20 meme / eksperimen top gainers MEXC). Screening SMC pakai alat smc-prompt
  lokal + digest hemat token, aturan risiko/RR/SL/TP1 hasil keputusan user, jurnal trade
  sebagai sumber kebenaran. Analisis saja, jangan pernah eksekusi order.
  Use for: "cek scalp", "run MEME FUTURE", "laporan mingguan trading", "evaluasi eksperimen
  top gainers", mengubah aturan/cron scalp, atau pertanyaan hasil forward test.
metadata:
  author: bayu-h
  version: "1.0"
---

# Forward Test Scalp — skill sendiri

Pengganti ramping ketergantungan ke repo Trawangan yang besar: yang dipakai hanya
alat baca SMC `smc-prompt` (KaleksananBarqi) di `~/workspace/tools/smc-prompt/`,
selebihnya aturan kita sendiri di file ini. Jangan baca repo Trawangan untuk tugas scalp.

## Batas keras

- Paper/analisis saja. Jangan eksekusi order, jangan janji cuan, jangan ajak beli/jual.
- Autotrade: belum waktunya. Syarat user (19–20 Des 2026): data paper minimal 30 hari
  dan ±30 trade selesai per mesin, lalu keputusan user sendiri. Jangan tawarkan sebelum itu.
- Dua mesin jangan dicampur laporan/jurnalnya: FUTURE (chat FUTURE) vs MEME FUTURE (chat ini).
- Bahasa laporan: Indonesia informal singkat. Winrate 0 trade selesai = "belum ada data".

## Alat dan file

- Screening: di `~/workspace/tools/smc-prompt/` jalankan
  `.venv/bin/smc-prompt <SYMBOL> --provider mexc --htf-interval 15m --mtf-interval 5m --ltf-interval 1m --swing-lookback 3`
  (eksperimen top gainers) atau `--preset scalp` 1h/15m/5m (FUTURE & meme 20).
  Log dialihkan ke file, jangan tampilkan log panjang.
- Digest hemat token (wajib): `python3 ~/workspace/goals/meme-future-futures-scalp-analysis/hidden_files/smc-digest.py <simbol...>`.
  File output penuh hanya untuk ACTIVE/PENDING dekat trigger/ditolak filter.
- Jurnal = sumber kebenaran posisi/P&L:
  MEME `~/workspace/goals/meme-future-futures-scalp-analysis/hidden_files/trade-journal.md`
  (+ `shadow-journal.md`), FUTURE `~/workspace/goals/future-futures-scalp-analysis/hidden_files/trade-journal.md`.
  Baca ringkasan + 15 baris terakhir saja, jangan jurnal penuh tiap run.
- Selector top gainers: `hidden_files/mexc-top-gainers.py` (riseFallRate hari UTC+8,
  volume 24 jam ≥ $1 jt, di luar koin FUTURE dan tradfi; host api.mexc.com duluan).
- Preset fase ketat tersimpan: `hidden_files/preset-fase-ketat.md` — pakai lagi hanya bila user minta.
- Detail riwayat/aturan: `~/memory/topics/trading-sinyal-future-meme.md` — buka sebelum
  mengubah aturan/cron.

## Aturan inti (keputusan user, jangan ubah tanpa izin)

- TP1 full close 100%, tidak ada TP2.
- SL kena HANYA setelah 2 close 5m berturut-turut di luar level SL. Wick/1 close lalu
  reclaim tidak dihitung.
- PENDING kedaluwarsa, harga melewati TP1/SL/invalidasi sebelum ACTIVE terdeteksi atau
  urutan antar-run tidak pasti = missed/ambigu, tanpa fill, tanpa P&L.
- Prioritas slot: setup ACTIVE melebihi slot, isi RR bersih tertinggi; OPEN lama tidak
  digeser; seri: PENDING lebih dulu, lalu SL lebih kecil. Kalah = dilewati slot penuh, tanpa P&L.
- Bayangan: setup struktural valid yang ditolak filter saja dilacak di shadow-journal,
  aturan resolusi sama, tidak mempengaruhi saldo/slot/stop. Evaluasi filter setelah
  20 bayangan selesai; filter tidak diubah tanpa keputusan user.
- Koin baru kena SL tidak dibuka lagi hari kalender WIB yang sama.
- NO VALID SETUP jawaban sah, jangan paksa setup.

## Mesin MEME FUTURE

- Simulasi $100, risiko tetap $2/trade (1R = $2 khusus jurnal ini), x5 isolated,
  notional = $2/(|entry−SL|/entry), maks 2 OPEN, stop harian −3R, mingguan −6R,
  biaya estimasi 0,10% notional dikurangkan. Catat gross/biaya/net/net R/saldo.
- Meme 20 (mode normal): filter RR bersih ≥1,8, SL 0,7%–4%, PENDING 6 jam,
  TIME STOP 24 jam, middle chop 25%–75% tanpa entry fresh.
- Eksperimen top gainers MEXC (18 Des 13:50–25 Des 12:50 WIB, tiap 1 jam :50,
  10 koin dipilih ulang tiap run, timeframe 15m/5m/1m, tag [TG-MEXC]):
  fase ketat 18–19 Des pagi (RR ≥1,5, SL 0,5%–2,5%, PENDING 1 jam, TIME STOP 4 jam,
  hasil 0 sinyal) → fase longgar mulai 19 Des 08:50 (tag [LONGGAR]): RR bersih ≥1,3,
  SL 0,5%–3,0%, PENDING 2 jam, middle chop boleh terbatas (long MTF ≤60%, short ≥40%
  dengan sweep segar + MSS/CISD; long >75% dan short <25% tetap dilarang), sweep segar
  MTF ≤8c/LTF ≤15c, PENDING dicatat walau kurang satu konfirmasi, TIME STOP 4 jam.
  Short hanya sweep high segar + MSS/CISD bearish; jangan short pump tanpa konfirmasi.
  Jangan perpanjang eksperimen tanpa keputusan user (pengingat keputusan 24 Des 09:00 WIB).
- Laporan: jam ringkasan 00:50/03:50/06:50/09:50/12:50/15:50/18:50/21:50 laporan lengkap
  10/20 koin satu baris per koin; jam lain hanya kejadian, tanpa kejadian diam.
  Mingguan Senin 09:00, perbandingan FUTURE vs MEME Senin ±09:40 (pisahkan fase
  ketat vs longgar, label eksperimen jangan diklaim performa meme 20).

## Mesin FUTURE

- 10 koin besar: BTC ETH BNB XRP SOL TRX ZEC HYPE DOGE ADA. Preset scalp 1h/15m/5m,
  cek 3 jam-an :20. 1R = 1% modal, tanpa P&L $.
- Filter RR gross ≥1,2, SL 0,5%–4%, PENDING 6 jam, TIME STOP 24 jam.

## Hemat token

Digest saja, jurnal ekor saja, run kosong diam/satu baris, laporan ringkas.
Quote biaya token sebelum menaikkan frekuensi cek apa pun.
