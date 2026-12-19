# Aturan ScalpLab

Ringkasan; versi lengkap di `skill/SKILL.md`.

## Inti
- Paper saja, tanpa eksekusi order. Autotrade hanya sesudah data paper
  minimal 30 hari dan ±30 trade selesai per mesin, atas keputusan pemilik.
- TP1 full close 100%, tanpa TP2.
- SL hanya setelah 2 close 5m berturut-turut di luar level SL.
- Missed/ambigu (TP/SL/invalidasi lewat sebelum ACTIVE terdeteksi) tanpa fill/P&L.
- Slot penuh: RR bersih tertinggi menang, OPEN lama tidak digeser.
- Setup ditolak filter dilacak bayangan terpisah.
- Koin kena SL tidak dibuka lagi hari kalender yang sama.

## MEME FUTURE
- Simulasi $100, risiko $2/trade (1R=$2), x5, maks 2 OPEN, stop -3R harian/-6R mingguan,
  biaya 0,10% notional.
- Meme 20: RR bersih ≥1,8, SL 0,7%–4%, PENDING 6 jam, TIME STOP 24 jam.
- Eksperimen top gainers fase longgar: RR bersih ≥1,3, SL 0,5%–3,0%, PENDING 2 jam,
  TIME STOP 4 jam, middle chop terbatas (long MTF ≤60%, short ≥40%).

## FUTURE
- 10 koin besar, 1R = 1% modal, RR gross ≥1,2, SL 0,5%–4%, PENDING 6 jam, TIME STOP 24 jam.
