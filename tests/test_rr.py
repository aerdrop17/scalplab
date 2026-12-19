import subprocess, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def rr(entry, sl, tp):
    out = subprocess.check_output([sys.executable, os.path.join(ROOT, "scalplab.py"),
        "rr", "--entry", str(entry), "--sl", str(sl), "--tp", str(tp)], text=True)
    return out

def test_wld_case():
    out = rr(0.2611, 0.2588, 0.2649)
    assert "RR bersih 1.38" in out and "notional $227.0" in out

def test_short_case():
    out = rr(0.6040, 0.6120, 0.5891)
    assert "RR bersih 1.66" in out

if __name__ == "__main__":
    test_wld_case(); test_short_case(); print("OK 2 tes lulus")
