"""M299 referee. Proposition M (proof.md §6.2) and the leading balances of §6.2 with symbolic exponent m, on X87's
general rows (review/x87_general.pkl), own code.

Leading data: K = kap0 l^m, x = xi / l   (or x regular, x = x0 + x1 l + ..., with 'xreg': D^j x = j! x_j + O(l)).  Each monomial of a row contributes
c * (leading coefficients) * l^(e0 + e1 m); we group by (e0, e1), sum, and list the groups (all, including those
whose sum vanishes identically, which matter for sub-leading corrections).
usage: mixed_m.py [xreg]
"""
import sys, pickle
import sympy as sp
from math import factorial

m, xi, kap0, n, x0 = sp.symbols("m xi kap0 n x0")
XREG = "xreg" in sys.argv[1:]
d = pickle.load(open("swarm/M299/review/x87_general.pkl", "rb"))


def ff(a, j):  # a (a-1) ... (a-j+1)
    out = sp.Integer(1)
    for t in range(j):
        out *= (a - t)
    return out


def groups(nm):
    rnames, dct = d[nm]
    G = {}
    for mon, cf in dct.items():
        md = {v: int(e) for v, e in zip(rnames, mon) if int(e)}
        kp = md.pop("k", 0) - md.pop("L", 0)
        a = kp // 2
        coef = sp.Rational(int(cf.p), int(cf.q)) * kap0**a
        e0, e1 = 0, a
        for v, e in md.items():
            if v[0] == "X" and v[1:].isdigit():
                j = int(v[1:])
                if XREG:
                    coef *= (factorial(j) * sp.Symbol(f"x{j}")) ** e  # regular x: D^j x = j! x_j + O(l)
                else:
                    coef *= (xi * (-1) ** j * factorial(j)) ** e
                    e0 += (-1 - j) * e
            elif v[0] == "h" and v[1:].isdigit():
                j = int(v[1:])
                coef *= (ff(-m, j) / kap0) ** e
                e0 += -j * e
                e1 += -e
            elif v == "nu":
                coef *= n**e
            elif v == "ni":
                coef *= n ** (-e)
            else:
                coef *= sp.Symbol(v) ** e
        if coef == 0:
            continue
        G[(e0, e1)] = G.get((e0, e1), 0) + coef
    return {k_: sp.factor(sp.expand(v)) for k_, v in G.items()}


for nm in ("Q2", "C32", "Q3"):
    G = groups(nm)
    print(f"=== {nm}: {len(G)} groups (e0 + e1 m)")
    # order the groups at m = -1/2 (inside m < 1, used only for display) and at m -> -infinity
    for key in sorted(G, key=lambda t: (t[0] + t[1] * sp.Rational(-1, 2))):
        val = G[key]
        s = str(val)
        print(f"  l^({key[0]} + {key[1]} m): {'0 (identically)' if val == 0 else (s if len(s) < 400 else s[:400] + ' ...')}")
