"""Referee's own loader for the polynomial of statements/degenerate_axis.md (does not import the lane's check.py)."""
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
STATEMENT = ROOT / "statements" / "degenerate_axis.md"

P = sp.symbols("p0:5")
Q = sp.symbols("q0:5")
u = sp.symbols("u", positive=True)
m = sp.symbols("m", real=True)
aF, aG, dFG, dGG, eta, aFF, aFFF = CONSTS = sp.symbols("aF aG dFG dGG eta aFF aFFF", real=True)
X = sp.symbols("x0:5", real=True)
Y = sp.symbols("y0:5", real=True)


def load_phat():
    text = STATEMENT.read_text()
    body = text.split("Phat = (", 1)[1].split("```", 1)[0].strip()
    assert body.endswith(")")
    names = {str(s): s for s in P + Q + CONSTS}
    names.update(u=u, m=m, I=sp.I)
    phat = sp.sympify("(" + body, locals=names)
    phat = sp.expand(phat)
    assert len(phat.as_ordered_terms()) > 0
    return phat


def conj_pq(f):
    """Complex conjugate of a polynomial in p_j, q_j with u, m and the constants real."""
    sw = {**{P[j]: Q[j] for j in range(5)}, **{Q[j]: P[j] for j in range(5)}, sp.I: -sp.I}
    return f.xreplace(sw)


def re_im_xy(f):
    """Real and imaginary part of f(p_j = x_j + i y_j, q_j = x_j - i y_j), all symbols real."""
    sub = {**{P[j]: X[j] + sp.I * Y[j] for j in range(5)}, **{Q[j]: X[j] - sp.I * Y[j] for j in range(5)}}
    g = sp.expand(f.xreplace(sub))
    re = sp.expand((g + g.xreplace({sp.I: -sp.I})) / 2)
    im = sp.expand((g - g.xreplace({sp.I: -sp.I})) / (2 * sp.I))
    assert not re.has(sp.I) and not im.has(sp.I)
    return re, im
