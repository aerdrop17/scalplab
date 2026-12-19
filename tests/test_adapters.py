import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scalplab_pkg.adapters import binance_signed_params, mexc_signed_params, bitunix_signed_headers

def test_signatures_deterministic():
    a = binance_signed_params("s3cret", {"symbol": "BTCUSDT"}, ts_ms=1700000000000)
    b = binance_signed_params("s3cret", {"symbol": "BTCUSDT"}, ts_ms=1700000000000)
    assert a["signature"] == b["signature"] and len(a["signature"]) == 64
    m = mexc_signed_params("s3cret", {"symbol": "BTC_USDT"}, ts_ms=1700000000000)
    assert len(m["signature"]) == 64
    h = bitunix_signed_headers("key", "s3cret", "{}", "nonce1", ts_ms=1700000000000)
    assert len(h["sign"]) == 64 and h["api-key"] == "key"

if __name__ == "__main__":
    test_signatures_deterministic(); print("OK tes adapter lulus")
