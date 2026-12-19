import hashlib, hmac, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scalplab_pkg.adapters import binance_signed_params, mexc_signed_headers, bitunix_signed_headers

def test_mexc_official_scheme():
    h = mexc_signed_headers("AK", "SK", params={"symbol": "BTC_USDT"}, ts_ms=1700000000000)
    expect = hmac.new(b"SK", b"AK1700000000000symbol=BTC_USDT", hashlib.sha256).hexdigest()
    assert h["Signature"] == expect and h["ApiKey"] == "AK" and h["Request-Time"] == "1700000000000"
    h2 = mexc_signed_headers("AK", "SK", body='{"symbol":"BTC_USDT"}', ts_ms=1700000000000)
    expect2 = hmac.new(b"SK", b'AK1700000000000{"symbol":"BTC_USDT"}', hashlib.sha256).hexdigest()
    assert h2["Signature"] == expect2

def test_bitunix_official_scheme():
    h = bitunix_signed_headers("AK", "SK", body='{"a":1}', nonce="n1",
                               query_params={"symbol": "BTCUSDT"}, ts_ms=1700000000000)
    digest = hashlib.sha256(b"n11700000000000AKsymbolBTCUSDT{\"a\":1}").hexdigest()
    expect = hashlib.sha256((digest + "SK").encode()).hexdigest()
    assert h["sign"] == expect

def test_binance_scheme():
    a = binance_signed_params("SK", {"symbol": "BTCUSDT"}, ts_ms=1700000000000)
    expect = hmac.new(b"SK", b"symbol=BTCUSDT&timestamp=1700000000000", hashlib.sha256).hexdigest()
    assert a["signature"] == expect

if __name__ == "__main__":
    test_mexc_official_scheme(); test_bitunix_official_scheme(); test_binance_scheme()
    print("OK tes adapter (skema resmi) lulus")
