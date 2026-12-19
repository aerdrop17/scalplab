# API & Provider

Semua screening memakai data publik read-only, **tanpa API key**:

| Provider | Kegunaan | Catatan |
|---|---|---|
| Binance | futures koin besar | kadang HTTP 451 dari sebagian jaringan |
| Bitunix | futures meme/koin besar | failover utama |
| MEXC | top gainers + futures | host api.mexc.com |
| Gate.io | futures cadangan | simbol tertentu |

`--failover` mencoba provider berikutnya bila utama gagal/451.

API key hanya relevan nanti bila autotrade dipertimbangkan (sesudah data paper
minimal 30 hari + keputusan pemilik). Saat itu: key khusus trading TANPA izin
withdraw, disimpan di Secure Vault/.env lokal, tidak pernah masuk repo/chat.
Lihat `.env.example`.
