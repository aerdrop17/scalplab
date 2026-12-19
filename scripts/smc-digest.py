#!/usr/bin/env python3
"""Digest ringkas file output smc-prompt untuk screening hemat token.

Pakai: python3 smc-digest.py SYMBOL [SYMBOL...]
Untuk tiap simbol, ambil file output terbaru di
~/workspace/tools/smc-prompt/output/ dan cetak hanya bagian mekanis
penting (header harga/ATR/derivatif/turtle, Ringkasan HTF/MTF/LTF,
3 FVG + 3 OB terakhir per TF). File penuh hanya dibuka manual untuk
koin dekat trigger. Target ±2-3 KB per koin vs ±31 KB file penuh.
"""
import glob
import os
import re
import sys

SMC_DIR = os.path.expanduser(os.environ.get("SMC_PROMPT_DIR", "~/workspace/tools/smc-prompt"))
OUT = os.path.join(SMC_DIR, "output")
HEADER_KEEP = ("Pair/Aset", "Current price", "ATR %", "Konteks Derivatif",
               "Benchmark BTC", "Level Likuiditas", "Sinyal Turtle")
DROP = ("Kompresi volatilitas", "Volume candle terakhir")


def section(lines, title):
    """Baris-baris di bawah heading yang mengandung title, sampai heading lain."""
    out, on = [], False
    for ln in lines:
        if ln.startswith("#"):
            on = title in ln
            if on:
                out.append(ln)
            continue
        if on and ln.strip() and ln.strip() != "```":
            out.append(ln)
    return out


def digest(path):
    lines = open(path).read().splitlines()
    out = [f"FILE: {os.path.basename(path)}"]
    for ln in lines[:25]:
        if any(k in ln for k in HEADER_KEEP):
            # Benchmark BTC panjang; potong SSMT-nya
            out.append(re.sub(r" \| SSMT:.*$", "", ln))
    for tf in ("HTF", "MTF", "LTF"):
        for ln in section(lines, f"Ringkasan Data {tf}"):
            if any(d in ln for d in DROP):
                continue
            if "liquidity pool): NONE" in ln:
                continue
            out.append(ln)
        for kind in ("FVG Mekanis", "Order Block Aktif"):
            rows = [ln for ln in section(lines, f"{kind}") if f"{tf} (" in ln or "," in ln]
            # section() mengambil semua TF; saring ulang per heading
            rows = []
            on = False
            for ln in lines:
                if ln.startswith("#"):
                    on = kind in ln and f"{tf} (" in ln
                    continue
                if on and "," in ln and ln.strip() != "```":
                    rows.append(ln)
            if rows:
                out.append(f"{kind} {tf} (3 terakhir): " + " ; ".join(rows[-3:]))
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print("pakai: smc-digest.py SYMBOL [SYMBOL...]", file=sys.stderr)
        return 2
    for sym in sys.argv[1:]:
        files = sorted(glob.glob(os.path.join(OUT, f"{sym}-*.md")),
                       key=os.path.getmtime)
        if not files:
            print(f"== {sym}: TIDAK ADA FILE OUTPUT")
            continue
        print(f"== {sym}")
        print(digest(files[-1]))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
