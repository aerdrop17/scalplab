import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scalplab_pkg.autotrade import AutoTrader, OrderIntent, check_paper_gate

def test_gate_blocks_young_paper():
    g = check_paper_gate(dt.date.today() - dt.timedelta(days=5), 6)
    assert not g.ok and len(g.reasons) == 2

def test_gate_passes_after_30d_30trades():
    g = check_paper_gate(dt.date.today() - dt.timedelta(days=31), 32)
    assert g.ok

def test_dry_run_sends_nothing_and_caps_slots():
    t = AutoTrader(dt.date.today(), 0, dry_run=True)
    i = OrderIntent("WIFUSDT", "LONG", 1.0, 0.99, 1.02)
    assert t.place(i)["status"] == "dry_run"
    assert t.place(i)["status"] == "dry_run"
    assert t.place(i)["status"] == "rejected"

def test_live_blocked_now():
    os.environ.pop("SCALPLAB_AUTOTRADE_LIVE", None)
    t = AutoTrader(dt.date.today() - dt.timedelta(days=5), 6, dry_run=False)
    r = t.place(OrderIntent("WIFUSDT", "LONG", 1.0, 0.99, 1.02))
    assert r["status"] == "blocked" and r["reasons"]

if __name__ == "__main__":
    test_gate_blocks_young_paper(); test_gate_passes_after_30d_30trades()
    test_dry_run_sends_nothing_and_caps_slots(); test_live_blocked_now()
    print("OK 4 tes gerbang autotrade lulus")
