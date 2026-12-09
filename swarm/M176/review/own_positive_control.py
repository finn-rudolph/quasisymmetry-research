"""M176 referee: positive control (M174 REVIEW §3, §8: the zero-constant scaling orbit) for Lemmas A and I.

At all fourteen constants 0, M174's referee found the D-orbit (t, c, d, a, u, v, eta) = (-1/(4 lam^2), -lam/2, -lam/2,
0, lam, lam, 0) on which the four rows vanish.  With p = -1/lam (so D = d/dp): t = -p^2/4, c = d = 1/(2p),
u = v = -1/p, a = eta = 0.  This is the canonical type-(ii) chart of b400eeac_place.md Sec. 6 with V = 1, x = 0,
w = c - d = 0, and in arclength s = p the rescaled state U of Lemma A is exactly the balance
U0 = (-1/4, 1/2, 1/2, 0, -1, -1, 0).  Checked here with the referee's own parser (exact Laurent polynomials in p, sympy):
(1) D y = D_y(y) for the seven coordinates at constants 0; (2) the eight rows R0..R7 vanish; (3) a control: at a
generic constant point the field fails on the orbit; (4) Lemma I's chart formulas (u = Dc/c - sigma, v = Dd/d + sigma,
eta = Du + u^2 - A) reproduce u, v, eta.  Lemma I then reads v1 = 0 and 2 x0^2 = h_F as 0 = 0 (consistent, not a test
of the coefficients).
Run: SW_MEM_GB=1 swarm/sw run M176 swarm/M176/review/own_positive_control.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm/M146/attach/rows"
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]


def read_polys(path):
    out = {}
    for name, body in re.findall(r"poly\s+(\w+)\s*=\s*([^;]+);", path.read_text()):
        out[name] = body.replace("\n", "")
    return out


def ev(body, vals):
    tot = 0
    for sgn, mono in re.findall(r"([+-]?)([^+-]+)", body):
        term = sp.Integer(-1 if sgn == "-" else 1)
        for fac in mono.split("*"):
            fac = fac.strip()
            if re.fullmatch(r"\d+(/\d+)?", fac):
                term *= sp.Rational(fac)
                continue
            m = re.fullmatch(r"([A-Za-z]\w*)(\^(\d+))?", fac)
            term *= vals[m.group(1)] ** int(m.group(3) or 1)
            if term == 0:
                break
        tot += term
    return sp.expand(tot)


p = sp.Symbol("p")
orbit = {"t": -p**2 / 4, "c": 1 / (2 * p), "d": 1 / (2 * p), "a": sp.Integer(0), "u": -1 / p, "v": -1 / p,
         "e": sp.Integer(0)}
orbit.update({"ti": 1 / orbit["t"], "ci": 1 / orbit["c"], "di": 1 / orbit["d"]})
field = read_polys(ROWS / "field.txt")
rows = read_polys(ROWS / "rows_chart.txt")
ok = True
for label, cst in (("constants 0", {n: sp.Integer(0) for n in CONST}),
                   ("control: dl = 1, hF = 2, rest 0", {**{n: sp.Integer(0) for n in CONST}, "dl": 1, "hF": 2})):
    vals = {**orbit, **cst}
    res = {y: sp.simplify(sp.diff(orbit[y], p) - ev(field["D_" + y], vals)) for y in ["t", "c", "d", "a", "u", "v", "e"]}
    rv = {r: sp.simplify(ev(rows[r], vals)) for r in rows}
    print(f"[{label}] field residuals D y - D_y on the orbit: {res}")
    print(f"[{label}] rows on the orbit: {rv}")
    if label == "constants 0":
        ok &= all(v == 0 for v in res.values()) and all(v == 0 for v in rv.values())
    else:
        ok &= any(v != 0 for v in res.values())
# Lemma I's chart formulas at constants 0, V = 1, x = w = 0
vals0 = {**orbit, **{n: sp.Integer(0) for n in CONST}}
c, d = orbit["c"], orbit["d"]
sig = 2 * (c - d)
u = sp.simplify(sp.diff(c, p) / c - sig)
v = sp.simplify(sp.diff(d, p) / d + sig)
A = ev(field["A"], vals0)
eta = sp.simplify(sp.diff(u, p) + u**2 - A)
print("chart formulas: u =", u, " v =", v, " eta =", eta, " (orbit: -1/p, -1/p, 0)")
ok &= sp.simplify(u + 1 / p) == 0 and sp.simplify(v + 1 / p) == 0 and eta == 0
s = p
U = [sp.simplify(orbit["t"] / s**2), sp.simplify(s * c), sp.simplify(s * d), 0, sp.simplify(s * u), sp.simplify(s * v), 0]
print("rescaled state U (Lemma A, s = p):", U)
ok &= U == [sp.Rational(-1, 4), sp.Rational(1, 2), sp.Rational(1, 2), 0, -1, -1, 0]
print("positive control:", "PASSES" if ok else "FAILS")
sys.exit(0 if ok else 1)
