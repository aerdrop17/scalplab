"""Adapter exchange ScalpLab: pembangun request bertanda tangan.

Hanya membangun (sign) request; pengiriman live tetap melewati gerbang
autotrade.AutoTrader. Tanpa API key/secret fungsi ini tidak bisa dipakai,
dan secret tidak pernah dicetak/di-log.
"""
from __future__ import annotations
import hashlib, hmac, time, urllib.parse

def _hmac_sha256(secret: str, payload: str) -> str:
    return hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()

def binance_signed_params(secret: str, params: dict, ts_ms: int | None = None) -> dict:
    """Binance futures: query string + signature HMAC-SHA256."""
    p = dict(params); p["timestamp"] = ts_ms or int(time.time() * 1000)
    qs = urllib.parse.urlencode(p)
    p["signature"] = _hmac_sha256(secret, qs)
    return p

def mexc_signed_params(secret: str, params: dict, ts_ms: int | None = None) -> dict:
    """MEXC contract: parameter urut alfabet + signature HMAC-SHA256."""
    p = dict(params); p["timestamp"] = ts_ms or int(time.time() * 1000)
    qs = "&".join(f"{k}={p[k]}" for k in sorted(p))
    p["signature"] = _hmac_sha256(secret, qs)
    return p

def bitunix_signed_headers(api_key: str, secret: str, body: str, nonce: str,
                           ts_ms: int | None = None) -> dict:
    """Bitunix: sign = SHA256(nonce+timestamp+apiKey+body) lalu HMAC secret."""
    ts = str(ts_ms or int(time.time() * 1000))
    digest = hashlib.sha256(f"{nonce}{ts}{api_key}{body}".encode()).hexdigest()
    sign = _hmac_sha256(secret, digest)
    return {"api-key": api_key, "nonce": nonce, "timestamp": ts, "sign": sign,
            "Content-Type": "application/json"}

ADAPTERS = {"binance": binance_signed_params, "mexc": mexc_signed_params,
            "bitunix": bitunix_signed_headers}
