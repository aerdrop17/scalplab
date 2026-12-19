#!/usr/bin/env python3
"""ScalpLab — CLI forward test scalp dua mesin (paper saja, tanpa eksekusi order).

Contoh:
  python3 scalplab.py screen BTCUSDT ETHUSDT --provider binance
  python3 scalplab.py screen WIFUSDT --provider bitunix --fast
  python3 scalplab.py screen SKYAIUSDT --provider mexc --fast --failover
  python3 scalplab.py top-gainers
  python3 scalplab.py rr --entry 0.2611 --sl 0.2588 --tp 0.2649

Provider data (semua read-only publik, tanpa API key):
  binance | bitunix | mexc | gate
Catatan: Binance kadang HTTP 451 dari sebagian jaringan; pakai --failover
untuk jatuh otomatis ke provider berikutnya (bitunix -> mexc -> gate).
Screening struktur SMC memakai alat lokal smc-prompt; atur lokasinya
dengan env SMC_PROMPT_DIR (default ~/workspace/tools/smc-prompt).
"""
import argparse
import os
import subprocess
import sys

PROVIDERS = ["binance", "bitunix", "mexc", "gate"]
SMC_DIR = os.path.expanduser(os.environ.get("SMC_PROMPT_DIR", "~/workspace/tools/smc-prompt"))
HERE = os.path.dirname(os.path.abspath(__file__))


def smc_bin():
    cand = os.path.join(SMC_DIR, ".venv/bin/smc-prompt")
    return cand if os.path.exists(cand) else "smc-prompt"


def screen_one(symbol, provider, fast):
    cmd = [smc_bin(), symbol, "--provider", provider]
    if fast:  # eksperimen top gainers: timeframe cepat
        cmd += ["--htf-interval", "15m", "--mtf-interval", "5m",
                "--ltf-interval", "1m", "--swing-lookback", "3"]
    else:     # FUTURE / meme 20: preset scalp 1h/15m/5m
        cmd += ["--preset", "scalp"]
    r = subprocess.run(cmd, cwd=SMC_DIR, capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    ok = r.returncode == 0 and "HTTP 451" not in out and "451 Unavailable" not in out
    return ok, (r.stdout + r.stderr).strip().splitlines()[-3:]


def cmd_screen(args):
    order = [args.provider] + [p for p in PROVIDERS if p != args.provider] if args.failover else [args.provider]
    for sym in args.symbols:
        done = False
        for prov in order:
            try:
                ok, tail = screen_one(sym, prov, args.fast)
            except Exception as e:  # timeout / binary hilang
                ok, tail = False, [str(e)]
            print(f"{sym} via {prov}: {'OK' if ok else 'GAGAL'}")
            if ok:
                done = True
                break
            for ln in tail:
                print(f"  {ln[:160]}")
        if not done:
            print(f"{sym}: semua provider gagal, dicatat gagal (tanpa koin pengganti)")
    # digest hemat token dari output terbaru
    digest = os.path.join(HERE, "scripts", "smc-digest.py")
    if os.path.exists(digest) and not args.no_digest:
        subprocess.run([sys.executable, digest, *args.symbols])


def cmd_top_gainers(args):
    script = os.path.join(HERE, "scripts", "mexc-top-gainers.py")
    cmd = [sys.executable, script]
    if args.write:
        cmd += ["--write", args.write]
    subprocess.run(cmd)


def cmd_rr(args):
    """RR bersih sesudah biaya estimasi, sesuai aturan ScalpLab."""
    if args.entry <= 0 or args.sl <= 0 or args.tp <= 0:
        raise SystemExit("error: entry/sl/tp harus > 0")
    if args.entry == args.sl:
        raise SystemExit("error: entry tidak boleh sama dengan SL")
    long_side = args.sl < args.entry
    if long_side and args.tp <= args.entry:
        raise SystemExit("error: LONG (SL di bawah entry) TP harus di atas entry")
    if not long_side and args.tp >= args.entry:
        raise SystemExit("error: SHORT (SL di atas entry) TP harus di bawah entry")
    risk_pct = abs(args.entry - args.sl) / args.entry
    notional = args.risk / risk_pct
    cost = notional * args.cost_pct / 100
    gross_tp = notional * abs(args.tp - args.entry) / args.entry
    net_tp, net_sl = gross_tp - cost, -(args.risk + cost)
    rr = net_tp / abs(net_sl)
    print(f"jarak SL {risk_pct*100:.2f}% | notional ${notional:,.1f} | margin x5 ${notional/5:,.1f} "
          f"| biaya est ${cost:.2f}")
    print(f"TP1 net {net_tp:+.2f} ({net_tp/args.risk:+.2f}R) | SL net {net_sl:+.2f} ({net_sl/args.risk:+.2f}R) "
          f"| RR bersih {rr:.2f}")


def main():
    ap = argparse.ArgumentParser(description="ScalpLab — forward test scalp (paper saja)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("screen", help="screening SMC per simbol")
    s.add_argument("symbols", nargs="+")
    s.add_argument("--provider", choices=PROVIDERS, default="binance")
    s.add_argument("--fast", action="store_true", help="timeframe cepat 15m/5m/1m")
    s.add_argument("--failover", action="store_true", help="jatuh ke provider lain bila gagal/451")
    s.add_argument("--no-digest", action="store_true")
    s.set_defaults(fn=cmd_screen)

    t = sub.add_parser("top-gainers", help="10 top gainers MEXC")
    t.add_argument("--write", help="tulis daftar ke file markdown")
    t.set_defaults(fn=cmd_top_gainers)

    r = sub.add_parser("rr", help="hitung RR bersih + notional")
    r.add_argument("--entry", type=float, required=True)
    r.add_argument("--sl", type=float, required=True)
    r.add_argument("--tp", type=float, required=True)
    r.add_argument("--risk", type=float, default=2.0, help="risiko $ per trade (default 2)")
    r.add_argument("--cost-pct", type=float, default=0.10, help="biaya %% notional (default 0,10)")
    r.set_defaults(fn=cmd_rr)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
