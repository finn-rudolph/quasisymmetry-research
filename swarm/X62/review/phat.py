"""Referee's loader for the polynomial of statements/degenerate_axis.md (independent of the lane's check.py)."""
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
STATEMENT = ROOT / "statements" / "degenerate_axis.md"
P = sp.symbols("p0:5")
Q = sp.symbols("q0:5")
u, m = sp.symbols("u m", real=True)
CONSTS = sp.symbols("aF aG dFG dGG eta aFF aFFF", real=True)


def load_phat():
    text = STATEMENT.read_text()
    body = text.split("Phat = (", 1)[1].split("```", 1)[0].strip()
    assert body.endswith(")")
    names = {str(s): s for s in P + Q + CONSTS}
    names.update(u=u, m=m, I=sp.I)
    return sp.expand(sp.sympify("(" + body, locals=names))
