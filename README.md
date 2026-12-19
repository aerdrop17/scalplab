# ScalpLab

Laboratorium forward test (paper trade) futures scalp dua mesin:

- **FUTURE** — 10 koin besar, preset scalp 1h/15m/5m, 1R = 1% modal.
- **MEME FUTURE** — 20 meme coin / eksperimen top gainers MEXC, simulasi $100,
  risiko tetap $2/trade (1R = $2), x5 isolated.

Screening struktur SMC memakai alat lokal `smc-prompt` (KaleksananBarqi);
aturan risiko, filter, dan jurnal adalah aturan sendiri — lihat `skill/SKILL.md`.

## Prinsip

- Paper/analisis saja, tidak ada eksekusi order.
- Autotrade hanya dipertimbangkan sesudah data paper minimal 30 hari dan
  ±30 trade selesai per mesin, atas keputusan pemilik.
- TP1 full close, SL hanya setelah 2 close 5m berturut-turut di luar level.
- Jurnal trade adalah sumber kebenaran posisi/P&L (privat, tidak masuk repo).

## Isi repo

- `skill/SKILL.md` — aturan lengkap dua mesin (sumber pegangan tiap run).
- `scripts/mexc-top-gainers.py` — selector 10 top gainers MEXC.
- `scripts/smc-digest.py` — digest hemat token dari output smc-prompt.
- `docs/preset-fase-ketat.md` — preset fase ketat eksperimen (arsip).
- `templates/` — template jurnal.

Dibangun pelan-pelan sejak 20 Des 2026.

## CLI

```bash
python3 scalplab.py screen BTCUSDT ETHUSDT --provider binance --failover
python3 scalplab.py screen WIFUSDT --provider bitunix
python3 scalplab.py screen SKYAIUSDT --provider mexc --fast
python3 scalplab.py top-gainers
python3 scalplab.py rr --entry 0.2611 --sl 0.2588 --tp 0.2649
```

Provider: binance, bitunix, mexc, gate (read-only publik, tanpa API key).
Binance kadang HTTP 451; `--failover` jatuh otomatis ke provider berikutnya.
