"""Late X78 referee: own checks of the p >= 1 parts of irregular_position.md (m = p and p > 1).

(1) C (own_frenet rows): t^0 part = F - s1 with F = (4 - o)x^2 - 3xs - 2 hF omG x + 5hF - hFF, and every t^k term
    (k >= 1) has x-degree + jet order <= 2 (so (4 - o) x^2 is the only term of order -2p when m = p > 0).
(2) Support inequalities (own code on the exported data): Bishop section K = 1, Kb = 1/t, g0 = a, gb0 = (a + delta t)/t,
    Q_j = t c rho_j, Qb_j = (d/t) sigma_j (rho_j, sigma_j formal of velocity degree j), J = Im(Qb Q'') = c d eta
    (degree 2), i^I J^k = i^(I-k) eta^k. For a monomial of velocity degree dv, t-exponent q and centre degree a0:
      at omF = 4:     q - q* >= dv - d*  (and a unique q* at the top degree d*);
      omF symbolic:   2(q - q* + d* - dv) + a0 >= 0.
    Rows: the flow exports Q2, Qb2, ImQQ3 of swarm/X64/lane/r4_exact.json and the raw L5_W12, L5_W21.
(3) m = p = 1: the face of Xi (r4_exact.json) at t-order q - dv minimal, with a = r/t, u = U a, v = V a, eta = B a^2,
    omF = 4: the lane's -2 r^3 (lFG + 2 omG).
(4) m = p > 1: the velocity faces of W12, W21 and their first derivatives (the X88 referee's own engine,
    swarm/X88/review/own_boundary_3.json; raw rows only, no X75/X78 code), chart a = 1, G = 0: the radical of their
    ideal (sympy Groebner over QQ).
"""
import json
import time
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

import sympy as sp
from own_frenet import build, TNAMES

ROOT = Path(__file__).resolve().parents[4]
t0 = time.time()

# (1)
Rt, rows = build(("C3",))
C = rows[0][1]
G = dict(zip(TNAMES, Rt.gens()))
x, s, h, o, g = G["x"], G["s"], G["hF"], G["omF"], G["omG"]
F = (4 - o)*x**2 - 3*x*s - 2*h*g*x + 5*h - G["hFF"]
c0 = Rt.from_dict({e: co for e, co in C.to_dict().items() if e[0] == 0})
print("(1) C t^0 part == F - s1:", c0 == F - G["s1"], flush=True)
worst = 0
for e, co in C.to_dict().items():
    e = [int(v) for v in e]
    if e[0] >= 1:
        jet = sum(int(nm[1:])*k for nm, k in zip(TNAMES, e) if nm[0] in "sy" and nm[1:].isdigit())
        worst = max(worst, e[1] + jet)
print("    max x-degree + jet order over t^k terms, k >= 1:", worst, flush=True)
assert c0 == F - G["s1"] and worst <= 2

# (2)
RAW = json.loads((ROOT/"swarm/X73/brief/res_L45.json").read_text())
FLOW = json.loads((ROOT/"swarm/X64/lane/r4_exact.json").read_text())


def support(terms, four):
    coll = defaultdict(Fraction)
    for n, dd, mon in terms:
        m = dict(mon)
        for inv, base in (("u0", "K0"), ("ub0", "Kb0"), ("q0", "Q0"), ("qb0", "Qb0")):
            if inv in m:
                m[base] = m.get(base, 0) - m.pop(inv)
        co = Fraction(n, dd)
        ii = m.pop("I", 0)
        jj = m.pop("J", 0)
        ipow = (ii - jj) % 4
        co *= (-1)**(ipow//2)
        ipar = ipow % 2
        if four:
            co *= 4**m.pop("omF", 0)
        m.pop("K0", None)
        kb = m.pop("Kb0", 0)
        ga = m.pop("g0", 0)
        gb = m.pop("gb0", 0)
        nq = nb = 0
        vdeg = 2*jj
        jets = []
        for k in list(m):
            if k.startswith("Q"):
                idx = int(k.lstrip("Qb"))
                ex = m.pop(k)
                if k.startswith("Qb"):
                    nb += ex
                else:
                    nq += ex
                vdeg += idx*ex
                if idx:
                    jets.append((k, ex))
        prof = tuple(sorted(m.items()))
        for hh in range(gb + 1):
            q = -kb - gb + hh + nq - nb            # J = c d eta has t^0
            dv = vdeg + ga + gb - hh
            a0 = ga + gb - hh
            key = (dv, q, a0, hh, nq + jj, nb + jj, jj, tuple(sorted(jets)), prof, ipar)
            coll[key] += co*comb(gb, hh)
    return {(k[0], k[1], k[2]) for k, v in coll.items() if v}


ok2 = True
for name, data in (("Q2", FLOW["Q2"]), ("Qb2", FLOW["Qb2"]), ("ImQQ3", FLOW["ImQQ3"]), ("L5_W12", RAW["L5_W12"]),
                   ("L5_W21", RAW["L5_W21"]), ("Xi", FLOW["Xi"]), ("L4_H03", RAW["L4_H03"])):
    S4 = support(data, True)
    dstar = max(dv for dv, q, a0 in S4)
    qtop = {q for dv, q, a0 in S4 if dv == dstar}
    qstar = min(qtop)
    viol4 = sorted({(dv - dstar, q - qstar) for dv, q, a0 in S4 if q - qstar < dv - dstar})
    Sg = support(data, False)
    violg = sorted({(dv, q, a0) for dv, q, a0 in Sg if 2*(q - qstar + dstar - dv) + a0 < 0})
    print(f"(2) {name}: top degree {dstar}, t-exponents at top {sorted(qtop)}; omF=4 violations (dv-d*, q-q*): "
          f"{viol4[:6]}; general omF violations: {violg[:4]}; general max degree {max(d for d, q, a in Sg)}",
          flush=True)
    if name not in ("Xi", "L4_H03"):
        ok2 &= len(qtop) == 1 and not viol4 and not violg and max(d for d, q, a in Sg) == dstar
print("    the five rows pass:", ok2, flush=True)
assert ok2

# (3)
r, U, V, B, dl = sp.symbols("r U V B delta")
cc, dd_ = sp.symbols("c d")


def face_tq(data, four=True):
    out = defaultdict(lambda: 0)
    for n, den, mon in data:
        m = dict(mon)
        for inv, base in (("u0", "K0"), ("ub0", "Kb0"), ("q0", "Q0"), ("qb0", "Qb0")):
            if inv in m:
                m[base] = m.get(base, 0) - m.pop(inv)
        co = sp.Rational(n, den)*4**m.pop("omF", 0)
        ii, jj = m.pop("I", 0), m.pop("J", 0)
        m.pop("K0", None)
        kb, ga, gb = m.pop("Kb0", 0), m.pop("g0", 0), m.pop("gb0", 0)
        nq, nb = m.pop("Q0", 0), m.pop("Qb0", 0)
        q1, b1 = m.pop("Q1", 0), m.pop("Qb1", 0)
        assert not any(k.startswith("Q") for k in m)
        for hh in range(gb + 1):
            tq = -kb - gb + hh + (nq + q1) - (nb + b1)
            dv = ga + gb - hh + q1 + b1 + 2*jj
            val = co*sp.I**(ii - jj)*comb(gb, hh)*dl**hh*cc**(nq + q1 + jj)*dd_**(nb + b1 + jj)*U**q1*V**b1*B**jj*r**dv
            for k, e in m.items():
                val *= sp.Symbol(k)**e
            out[tq - dv] += val
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}


fx = face_tq(FLOW["Xi"])
k0 = min(fx)
print("(3) Xi at m = p = 1, omF = 4: minimal t-order", k0, "; face:", sp.factor(fx[k0]), flush=True)
assert k0 == -3 and sp.expand(fx[k0] + 2*r**3*(sp.Symbol("lFG") + 2*sp.Symbol("omG"))) == 0

# (4)
X88 = json.loads((ROOT/"swarm/X88/review/own_boundary_3.json").read_text())
names = X88["names"]
polys = X88["polys"]
print("(4) X88 referee faces: keys", list(polys)[:30] if isinstance(polys, dict) else type(polys), flush=True)
print("time", round(time.time() - t0, 1), "s")

# (4) continued: entries are ROWS x (orders 0, 1, 2) with ROWS = (L4_H03, L5_W12, L5_W21, L5_H04, ...)
a_, u_, v_, e_, G_ = sp.symbols("a u v e G")


def poly_of(dct):
    expr = 0
    for ex, co in dct.items():
        ex = [int(k) for k in ex.split(",")]
        expr += sp.Rational(co)*a_**ex[0]*u_**ex[1]*v_**ex[2]*e_**ex[3]*G_**ex[4]
    return expr


sel = {"W12_0": 3, "W12_1": 4, "W21_0": 6, "W21_1": 7}
gens4 = [sp.expand(poly_of(polys[i]).subs({a_: 1, G_: 0})) for i in sel.values()]
GB = sp.groebner(gens4, u_, v_, e_, order="grevlex", domain="QQ")
print("    chart a = 1, G = 0, faces of W12, W21 at orders 0, 1: reduced basis", list(GB.exprs), flush=True)
print("    u^4, v^4, e^4 in the ideal:", [GB.reduce(m**4)[1] == 0 for m in (u_, v_, e_)],
      "; zero-dimensional:", GB.is_zero_dimensional, flush=True)
GB0 = sp.groebner(gens4[0::2], u_, v_, e_, order="grevlex", domain="QQ")
print("    orders 0 only:", list(GB0.exprs)[:4], "zero-dimensional:", GB0.is_zero_dimensional, flush=True)
assert all(GB.reduce(m**4)[1] == 0 for m in (u_, v_, e_))
print("time", round(time.time() - t0, 1), "s; EXIT 0")

# (5) p > 1, m < p: the two mixed rows on the plane a = 0 (lane: proportional to (U+3V) C1 C2, (3U+V) C1 C2 with
# C1 = -eta + U(U+V), C2 = eta + V(U+V)); X88 referee's e = (r2 - s2)/2 = eta.
for nm, i in (("W12", 3), ("W21", 6)):
    f = sp.factor(sp.expand(poly_of(polys[i]).subs(a_, 0)))
    print(f"(5) {nm} face at a = 0:", f, flush=True)
    for G0 in (0, sp.Rational(7, 3)):
        pass
C1 = -e_ + u_*(u_ + v_)
C2 = e_ + v_*(u_ + v_)
r12 = sp.cancel(poly_of(polys[3]).subs(a_, 0)/((u_ + 3*v_)*C1*C2))
r21 = sp.cancel(poly_of(polys[6]).subs(a_, 0)/((3*u_ + v_)*C1*C2))
print("    ratios to (u+3v) C1 C2 and (3u+v) C1 C2:", r12, r21, flush=True)
assert r12.free_symbols <= {G_} and r21.free_symbols <= {G_} and r12 != 0 and r21 != 0
print("EXIT 0 (5)")
