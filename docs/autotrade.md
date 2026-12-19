# Autotrade — terkunci sampai gerbang paper lolos

Keputusan pemilik 19–20 Des 2026: autotrade hanya dipertimbangkan sesudah
data paper **minimal 30 hari** dan **±30 trade selesai per mesin**.
Saat dokumen ini ditulis (20 Des 2026) MEME FUTURE baru 6 trade selesai,
jadi live **ditolak oleh kode**, bukan cuma janji.

## Yang sudah dibangun
- `scalplab_pkg/autotrade.py`: gerbang 30 hari/30 trade, dry-run bawaan,
  maks 2 OPEN, stop harian -3R, kill switch (file `KILL_SWITCH` atau env
  `SCALPLAB_KILL=1`), penolakan live dengan daftar alasan.
- `tests/test_autotrade_gate.py`: 4 tes, termasuk bukti live terblokir sekarang.

## Syarat mengaktifkan live nanti (semua wajib)
1. Gerbang paper lolos + keputusan eksplisit pemilik.
2. API key khusus trading **tanpa izin withdraw**, IP whitelist bila ada.
3. Modal kecil dulu, risiko per trade tetap, stop harian/mingguan aktif.
4. Env `SCALPLAB_AUTOTRADE_LIVE=1` dipasang sadar oleh pemilik.
5. Adapter exchange ditulis + diuji dry-run/testnet sebelum uang asli.

## Catatan audit 20 Des 2026 (diterima, sudah dipatch)
- Signature MEXC/Bitunix diperbaiki ke skema resmi + tes vektor, bukan cuma panjang.
- Gerbang bisa dihitung dari jurnal (`gate_from_journal`), bukan klaim pemanggil;
  stop harian diperbarui lewat `record_close`.
- Model SL 2-close: rugi paper dihitung 1R di level SL, padahal harga close
  konfirmasi kedua bisa lebih jauh — hasil paper cenderung optimistis.
  Sebelum live: hitung rugi di harga konfirmasi atau pakai hard SL di bursa.
- 30 trade = margin error winrate ±18 poin; itu syarat minimum mulai
  mempertimbangkan, bukan bukti. Target bukti lebih kuat: ±100 trade.
- Biaya 0,10% estimasi; cek fee tier + slippage meme tipis sebelum live.
