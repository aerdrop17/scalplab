"""Modul autotrade ScalpLab — TERKUNCI secara bawaan.

Aturan pemilik (2026-12-19/20): autotrade hanya dipertimbangkan sesudah
data paper minimal 30 hari DAN ±30 trade selesai per mesin, atas keputusan
pemilik. Modul ini menegakkan gerbang itu di kode:

- Mode bawaan: dry-run (tidak mengirim order apa pun).
- Live menolak jalan bila: gerbang paper belum lolos, env
  SCALPLAB_AUTOTRADE_LIVE != "1", API key belum ada, atau kill switch aktif.
- API key wajib TANPA izin withdraw (cek manual di exchange).
- Batas risiko keras: maks 2 posisi, stop harian -3R, risiko per trade tetap.
"""
from __future__ import annotations
import os, json, re, datetime as dt
from dataclasses import dataclass

MIN_PAPER_DAYS = 30
MIN_COMPLETED_TRADES = 30
MAX_OPEN = 2
DAILY_STOP_R = -3.0

@dataclass
class GateResult:
    ok: bool
    reasons: list

def check_paper_gate(paper_start: dt.date, completed_trades: int, today: dt.date | None = None) -> GateResult:
    today = today or dt.date.today()
    days = (today - paper_start).days
    reasons = []
    if days < MIN_PAPER_DAYS:
        reasons.append(f"data paper baru {days} hari, syarat minimal {MIN_PAPER_DAYS} hari")
    if completed_trades < MIN_COMPLETED_TRADES:
        reasons.append(f"trade selesai baru {completed_trades}, syarat minimal {MIN_COMPLETED_TRADES}")
    return GateResult(ok=not reasons, reasons=reasons)

def kill_switch_active(path: str = "KILL_SWITCH") -> bool:
    return os.path.exists(path) or os.environ.get("SCALPLAB_KILL") == "1"

@dataclass
class OrderIntent:
    symbol: str; side: str; entry: float; sl: float; tp: float; risk_usd: float = 2.0
    def notional(self) -> float:
        return self.risk_usd / (abs(self.entry - self.sl) / self.entry)

class AutoTrader:
    def __init__(self, paper_start: dt.date, completed_trades: int, dry_run: bool = True):
        self.paper_start = paper_start
        self.completed_trades = completed_trades
        self.dry_run = dry_run
        self.open_positions: list = []
        self.realized_r_today = 0.0

    def _live_blockers(self) -> list:
        blockers = []
        gate = check_paper_gate(self.paper_start, self.completed_trades)
        blockers += gate.reasons
        if os.environ.get("SCALPLAB_AUTOTRADE_LIVE") != "1":
            blockers.append("env SCALPLAB_AUTOTRADE_LIVE belum =1 (keputusan pemilik)")
        if not os.environ.get("EXCHANGE_API_KEY"):
            blockers.append("EXCHANGE_API_KEY belum diisi")
        if kill_switch_active():
            blockers.append("kill switch aktif")
        return blockers

    def record_close(self, symbol: str, realized_r: float) -> None:
        """Catat trade selesai: perbarui R harian (stop -3R) dan lepas slot."""
        self.realized_r_today += realized_r
        self.completed_trades += 1
        self.open_positions = [p for p in self.open_positions
                               if p.get("symbol") != symbol]

    def place(self, intent: OrderIntent) -> dict:
        if len(self.open_positions) >= MAX_OPEN:
            return {"status": "rejected", "reason": f"slot penuh (maks {MAX_OPEN} OPEN)"}
        if self.realized_r_today <= DAILY_STOP_R:
            return {"status": "rejected", "reason": "stop harian -3R tercapai"}
        if self.dry_run:
            rec = {"status": "dry_run", "symbol": intent.symbol, "side": intent.side,
                   "notional_usd": round(intent.notional(), 2),
                   "note": "order TIDAK dikirim (dry-run)"}
            self.open_positions.append(rec)
            return rec
        blockers = self._live_blockers()
        if blockers:
            return {"status": "blocked", "reasons": blockers}
        raise NotImplementedError(
            "Adapter live per exchange belum diaktifkan. Aktifkan hanya sesudah "
            "gerbang paper lolos + keputusan pemilik + key tanpa withdraw + modal kecil.")


def gate_from_journal(journal_path: str) -> GateResult:
    """Hitung gerbang dari jurnal trade, bukan dari klaim pemanggil.

    Jurnal format ScalpLab: baris berisi tanggal YYYY-MM-DD dan penanda
    CLOSE TP1 / CLOSE SL / TIME STOP untuk trade selesai.
    Tanggal paper mulai = tanggal pertama di jurnal.
    """
    try:
        text = open(journal_path, encoding="utf-8").read()
    except OSError:
        return GateResult(ok=False, reasons=[f"jurnal tidak ditemukan: {journal_path}"])
    dates = [dt.date.fromisoformat(d) for d in re.findall(r"\b(20\d\d-\d\d-\d\d)\b", text)]
    if not dates:
        return GateResult(ok=False, reasons=["jurnal tanpa tanggal, gerbang tidak bisa dihitung"])
    completed = len(re.findall(r"CLOSE (?:TP1|SL)|TIME STOP", text))
    return check_paper_gate(min(dates), completed)
