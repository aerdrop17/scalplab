# Preset FASE KETAT — scalp cepat top gainers MEXC

Disimpan atas permintaan user 2026-12-19 08:22 WIB ("fase ketat tetap
disimpan di memori, sewaktu nanti mau kepake"). Ini aturan asli
eksperimen sebelum dilonggarkan 2026-12-19 08:21 WIB. Dipakai lagi
hanya kalau user minta; jangan diterapkan sendiri.

## Konteks pemakaian
- Jalan 2026-12-18 13:50 s.d. 2026-12-19 07:50 WIB (run tiap 1 jam
  menit :50), hasil: 0 PENDING, 0 ACTIVE, 0 bayangan — semua
  NO VALID SETUP karena koin top gainers hampir selalu premium /
  middle chop saat dicek. Dilonggarkan supaya WR terbaca, bukan
  karena aturan ini terbukti jelek; kualitasnya belum teruji.

## Semesta & screening
- 10 top gainers MEXC dipilih ulang tiap run (ranking riseFallRate
  hari UTC+8, volume 24 jam >= $1 juta, di luar koin FUTURE
  BTC/ETH/BNB/XRP/SOL/TRX/ZEC/HYPE/DOGE/ADA dan saham/ETF/indeks/
  komoditas/tradfi; script hidden_files/mexc-top-gainers.py, host
  api.mexc.com). Koin OPEN/PENDING/bayangan tetap dilacak walau
  keluar daftar.
- Screening MEXC 15m/5m/1m, swing-lookback 3, digest ringkas
  (hidden_files/smc-digest.py), file penuh hanya dekat trigger.
- Laporan lengkap tiap 3 jam (00:50/03:50/06:50/09:50/12:50/15:50/
  18:50/21:50 WIB), jam lain hanya kalau ada kejadian.

## Aturan ketat
- Simulasi $100, risiko tetap $2/trade (1R=$2), x5 isolated,
  notional=$2/(|entry-SL|/entry), margin=notional/5, maks 2 OPEN,
  stop harian realized net -3R (-$6), stop mingguan -6R (-$12),
  biaya estimasi fee+slippage 0,10% notional dikurangkan.
- TP1 full close 100%, tidak ada TP2. SL kena hanya setelah
  2 close 5m berturut-turut di luar SL.
- Filter: RR bersih setelah biaya >=1,5 DAN jarak SL 0,5%-2,5%.
  Gagal filter = ditolak filter, dilacak bayangan, tidak dibuka.
- PENDING kedaluwarsa 1 jam sejak pertama dicatat. Missed/ambigu
  (harga melewati TP1/SL/invalidasi sebelum ACTIVE terdeteksi atau
  urutan antar-run tidak pasti) = tidak dianggap fill, tanpa P&L.
- OPEN >4 jam = TIME STOP di harga run. Koin baru kena SL tidak
  dibuka lagi hari kalender WIB yang sama.
- Prioritas slot: ACTIVE di run sama melebihi slot, isi RR bersih
  tertinggi; OPEN lama tidak digeser; kalah ranking PENDING dihapus,
  dicatat dilewati slot penuh + RR, tanpa P&L.
- Arah/zona: long pullback menu utama; short hanya sweep high segar
  + MSS/CISD bearish jelas. Harga premium/di atas range tanpa
  pullback-sweep segar = NO VALID SETUP. Middle Chop Zone 25%-75%
  dilarang entry fresh. Sweep segar MTF 5m <=5c, LTF 1m <=8c.
  HTF 15m trending + MTF range: hanya searah HTF.
- Entri jurnal bertag [TG-MEXC].
