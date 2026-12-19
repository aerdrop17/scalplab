#!/usr/bin/env python3
"""Pilih 10 top gainers futures MEXC untuk eksperimen MEME FUTURE.

Definisi (keputusan user 2026-12-18): top gainers dari MEXC saja.
- Ranking: riseFallRate MEXC (kenaikan hari berjalan zona UTC+8, seperti
  daftar top gainers di aplikasi MEXC), bukan rolling 24 jam.
- Filter: kontrak *_USDT aktif, volume 24 jam (amount24) >= $1 juta,
  bukan koin FUTURE (BTC/ETH/BNB/XRP/SOL/TRX/ZEC/HYPE/DOGE/ADA, biar tidak
  dobel dengan chat FUTURE), bukan saham/ETF/indeks/komoditas/tradfi
  (conceptPlate MEXC mengandung stock/tradfi/index/commodity/forex/metal/
  oil/gold), bukan pre-market/hidden.
- Output: markdown daftar 10 koin + simbol smc-prompt (BASEUSDT).
Pakai: python3 mexc-top-gainers.py [--write <file>]
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone, timedelta

FUTURE = {"BTC", "ETH", "BNB", "XRP", "SOL", "TRX", "ZEC", "HYPE", "DOGE", "ADA"}
BAD = ("stock", "tradfi", "index", "commodity", "forex", "metal", "oil", "gold")
MIN_VOL = 1_000_000
TOP_N = 10


HOSTS = ("https://api.mexc.com", "https://contract.mexc.com")


def get(path):
    # contract.mexc.com mulai membalas 403 pada 2026-12-18 malam;
    # api.mexc.com melayani path yang sama (host yang dipakai smc-prompt).
    last = None
    for host in HOSTS:
        try:
            req = urllib.request.Request(host + path,
                                         headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)["data"]
        except Exception as e:  # coba host berikutnya
            last = e
    raise last


def main():
    tick = {x["symbol"]: x for x in get("/api/v1/contract/ticker")}
    det = {x["symbol"]: x for x in get("/api/v1/contract/detail")}
    cand = []
    for sym, x in tick.items():
        if not sym.endswith("_USDT"):
            continue
        base = sym[:-5]
        d = det.get(sym, {})
        plates = [p.lower() for p in d.get("conceptPlate") or []]
        if base in FUTURE:
            continue
        if any(any(w in p for w in BAD) for p in plates):
            continue
        if d.get("state") != 0 or d.get("isHidden") or d.get("preMarket"):
            continue
        vol = float(x.get("amount24") or 0)
        if vol < MIN_VOL:
            continue
        cand.append((float(x["riseFallRate"]) * 100, vol, base, float(x["lastPrice"])))
    cand.sort(reverse=True)
    top = cand[:TOP_N]
    wib = datetime.now(timezone(timedelta(hours=7)))
    lines = [
        f"# Top gainers MEXC — dipilih {wib:%Y-%m-%d %H:%M} WIB",
        "",
        "Ranking riseFallRate MEXC (hari UTC+8), volume 24 jam >= $1 juta,",
        "di luar koin FUTURE dan saham/ETF/indeks/komoditas/tradfi.",
        "",
    ]
    for i, (ch, vol, base, price) in enumerate(top, 1):
        lines.append(
            f"{i}. {base} ({base}USDT) {ch:+.2f}% | vol24 ${vol/1e6:.2f}jt | harga {price}"
        )
    out = "\n".join(lines) + "\n"
    print(out, end="")
    if "--write" in sys.argv:
        path = sys.argv[sys.argv.index("--write") + 1]
        with open(path, "w") as f:
            f.write(out)
        print(f"[ditulis ke {path}]", file=sys.stderr)


if __name__ == "__main__":
    main()
