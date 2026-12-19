"""Adapter exchange ScalpLab: pembangun request bertanda tangan.

Hanya membangun (sign) request; pengiriman live tetap melewati gerbang
autotrade.AutoTrader. Secret tidak pernah dicetak/di-log.

Skema tanda tangan (docs resmi):
- Binance futures: HMAC-SHA256(secret, queryString) -> param signature.
- MEXC futures: HMAC-SHA256(secret, accessKey+timestamp+paramString),
  header ApiKey / Request-Time / Signature. GET: param urut kamus "k=v&..";
  POST: paramString = body JSON apa adanya.
- Bitunix: digest=SHA256(nonce+timestamp+apiKey+queryParams+body),
  sign=SHA256(digest+secretKey) (SHA256 biasa, BUKAN HMAC).
  queryParams: key urut ASCII, digabung "keyvalue" tanpa pemisah.
"""
from __future__ import annotations
import hashlib, hmac, json, time, urllib.parse

def _hmac_sha256(secret: str, payload: str) -> str:
    return hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()

def _sha256(payload: str) -> str:
    return hashlib.sha256(payload.encode()).hexdigest()

def binance_signed_params(secret: str, params: dict, ts_ms: int | None = None) -> dict:
    p = dict(params); p["timestamp"] = ts_ms or int(time.time() * 1000)
    p["signature"] = _hmac_sha256(secret, urllib.parse.urlencode(p))
    return p

def mexc_signed_headers(api_key: str, secret: str, params: dict | None = None,
                        body: str = "", ts_ms: int | None = None) -> dict:
    ts = str(ts_ms or int(time.time() * 1000))
    if body:
        param_string = body
    elif params:
        param_string = "&".join(f"{k}={params[k]}" for k in sorted(params))
    else:
        param_string = ""
    signature = _hmac_sha256(secret, api_key + ts + param_string)
    return {"ApiKey": api_key, "Request-Time": ts, "Signature": signature,
            "Content-Type": "application/json"}

def bitunix_signed_headers(api_key: str, secret: str, body: str = "", nonce: str = "",
                           query_params: dict | None = None,
                           ts_ms: int | None = None) -> dict:
    ts = str(ts_ms or int(time.time() * 1000))
    qp = "".join(f"{k}{query_params[k]}" for k in sorted(query_params)) if query_params else ""
    digest = _sha256(nonce + ts + api_key + qp + body)
    sign = _sha256(digest + secret)
    return {"api-key": api_key, "nonce": nonce, "timestamp": ts, "sign": sign,
            "Content-Type": "application/json"}

ADAPTERS = {"binance": binance_signed_params, "mexc": mexc_signed_headers,
            "bitunix": bitunix_signed_headers}
