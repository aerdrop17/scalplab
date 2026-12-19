# ScalpLab

Laboratorium forward test (paper trade) futures scalp dua mesin:

- **FUTURE** — 10 koin besar, preset scalp 1h/15m/5m, 1R = 1% modal.
- **MEME FUTURE** — 20 meme coin / eksperimen top gainers MEXC, simulasi $100,
  risiko tetap $2/trade (1R = $2), x5 isolated.

Screening struktur SMC memakai alat lokal `smc-prompt` (KaleksananBarqi);
aturan risiko, filter, dan jurnal adalah aturan sendiri — lihat `skill/SKILL.md`.

> ⚠️ Ini alat **paper trade/analisis**. Tidak ada eksekusi order bawaan.
> Modul autotrade terkunci gerbang data paper 30 hari + 30 trade selesai
> (lihat `docs/autotrade.md`). Bukan saran keuangan.

## Install (5 menit)

Syarat: **Python 3.10+** dan **git**. Tidak ada dependensi wajib —
inti ScalpLab hanya memakai Python standard library.

```bash
# 1. Ambil repo
git clone https://github.com/aerdrop17-bot/scalplab.git
cd scalplab

# 2. (Opsional) dependensi pengembangan
python3 -m pip install -r requirements.txt

# 3. Cek semua jalan
make test
```

Kalau `make test` menampilkan semua tes lulus, install selesai.

## Pakai

### 1. Kalkulator RR bersih (langsung jalan, tanpa setup apa pun)

```bash
python3 scalplab.py rr --entry 0.2611 --sl 0.2588 --tp 0.2649
# RR bersih 1.38, notional $227.0, margin $45.4 (risiko $2, biaya 0,10%)
```

Opsi: `--risk 2` (dolar per trade), `--cost-pct 0.10` (biaya+slippage %).

### 2. Daftar top gainers MEXC (langsung jalan, tanpa API key)

```bash
python3 scalplab.py top-gainers
python3 scalplab.py top-gainers --write top-gainers-list.md
```

### 3. Screening SMC multi-provider

Butuh alat baca SMC lokal `smc-prompt` (repo terpisah). Arahkan lokasinya:

```bash
cp .env.example .env        # lalu edit SMC_PROMPT_DIR di .env
# atau: export SMC_PROMPT_DIR=~/workspace/tools/smc-prompt

python3 scalplab.py screen BTCUSDT ETHUSDT --provider binance --failover
python3 scalplab.py screen WIFUSDT --provider bitunix
python3 scalplab.py screen SKYAIUSDT --provider mexc --fast   # 15m/5m/1m
```

Provider: `binance`, `bitunix`, `mexc`, `gate` — semua data publik
read-only, **tanpa API key**. Binance kadang HTTP 451 dari sebagian
jaringan; `--failover` otomatis jatuh ke provider berikutnya.
Tanpa `--fast` dipakai preset scalp 1h/15m/5m.

### 4. Aturan dan jurnal

- Aturan lengkap dua mesin: `skill/SKILL.md` (ringkasan `docs/aturan.md`).
- Template jurnal trade: `templates/trade-journal-template.md`.
- Contoh laporan run: `examples/laporan-run.md`.
- Contoh konfigurasi risiko/filter: `config.example.toml`.

### 5. Autotrade (terkunci)

Modulnya ada (`scalplab_pkg/autotrade.py` + adapter Binance/MEXC/Bitunix),
tetapi live **ditolak kode** sampai gerbang paper lolos dan pemilik
memutuskan. Baca `docs/autotrade.md` sebelum menyentuhnya.
API key tidak dibutuhkan untuk semua fitur di atas; lihat `docs/api.md`.

## Prinsip

- Paper/analisis saja, tidak ada eksekusi order.
- Autotrade hanya dipertimbangkan sesudah data paper minimal 30 hari dan
  ±30 trade selesai per mesin, atas keputusan pemilik.
- TP1 full close, SL hanya setelah 2 close 5m berturut-turut di luar level.
- Jurnal trade adalah sumber kebenaran posisi/P&L (privat, tidak masuk repo).

## Isi repo

- `scalplab.py` — CLI: screen, top-gainers, rr.
- `scalplab_pkg/` — modul autotrade terkunci + adapter exchange.
- `skill/SKILL.md` — aturan lengkap dua mesin.
- `scripts/` — selector top gainers MEXC, digest hemat token.
- `docs/` — aturan, API/provider, autotrade, setup, preset fase ketat.
- `templates/`, `examples/`, `tests/` — template jurnal, contoh, tes.

Dibangun pelan-pelan sejak 20 Des 2026. Lisensi MIT.
