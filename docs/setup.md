# Setup

Syarat: Python 3.10+, git. Inti ScalpLab tanpa dependensi eksternal.

```bash
git clone https://github.com/aerdrop17-bot/scalplab.git
cd scalplab
python3 -m pip install -r requirements.txt   # kosong/opsional, aman dilewati
make test                                     # semua tes
python3 scalplab.py --help
```

Screening butuh alat baca SMC lokal `smc-prompt` (repo terpisah); arahkan
`SMC_PROMPT_DIR` di `.env` (salin dari `.env.example`). Kalkulator RR,
top-gainers, gerbang autotrade, dan adapter signature jalan tanpa alat itu.

API key tidak dibutuhkan untuk screening/paper. Key hanya untuk autotrade
live nanti, sesudah gerbang 30 hari/30 trade + keputusan pemilik
(lihat `docs/autotrade.md`).
