"""Repo 0026 service 07 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0026_07 = "0026-07-processing-unit-v3"

@dataclass
class Rec_0026_07:
    id: int
    name: str
    qty: int = 7
    price_cents: int = 2600
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0026_07)

class Proc_0026_07:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0026_07, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0026/07")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0026_07}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0026_07]:
        return self._c.get(rid)

def report_0026_07(recs: list) -> str:
    s = Proc_0026_07().summarize(recs)
    return f"repo=0026 mod=07 n={s['n']} gross={s['gross']}"
