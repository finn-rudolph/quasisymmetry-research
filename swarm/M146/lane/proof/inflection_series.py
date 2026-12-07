"""Inflection stratum (result.md 6.2): formal solutions through a random point, modulo a prime.  EXPLORATION:
random constants and a random point of the stratum, arithmetic modulo p = 32003; not a proof.

Coordinates t = 1/zeta, c = x*zeta, d = y/zeta (x, y units).  A solution with a,u,v,eta regular and k = 0 is a tuple
of power series X(zeta) = (x,y,a,u,v,e) with   X'(zeta) * Dzeta = F(X, zeta),   Dzeta = dl - 2y + 2a*zeta - 2x*zeta^2.
The script picks random constants and a random point P0 = X(0) with Lam(P0) = 0, solves for the series order by
order (each step is a linear system), and prints, for every row R_l, which coefficients of
     zeta^N_l * R_l(X(zeta)) = rho_0 + rho_1 zeta + rho_2 zeta^2 + ...
vanish.   Usage (from proof/):  python3 inflection_series.py [order=9] [seed=1] [seed for a,u,e at the point]
"""
import sys, random
sys.path.insert(0, "../rows")
import numpy as np
import laurent
from laurent import ALL, CHART, CONST
p = 32003
NO = int(sys.argv[1]) if len(sys.argv) > 1 else 9
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
NS = NO + 1
L = laurent.load("../rows")
ix = {n: i for i, n in enumerate(ALL)}
rng = random.Random(seed)
cv = {k: rng.randrange(2, p) for k in CONST}
def cmod(co): return co.numerator % p * pow(co.denominator % p, -1, p) % p
def smul(a, b): return np.convolve(a, b)[:NS] % p
def sinv(a):
    inv0 = pow(int(a[0]), -1, p); b = np.zeros(NS, dtype=np.int64); b[0] = inv0
    for n in range(1, NS):
        s = int(np.dot(a[1:n + 1], b[n - 1::-1][:n])) % p
        b[n] = (-inv0 * s) % p
    return b
def deriv(a):
    d = np.zeros(NS, dtype=np.int64); d[:NS - 1] = (a[1:] * np.arange(1, NS)) % p
    return d
def shift(a, k):
    r = np.zeros(NS, dtype=np.int64); r[k:] = a[:NS - k]
    return r
def prep(f):
    """precompute (coefficient mod p, weight, exponents of x,y,a,u,v,e) with the constants evaluated"""
    out = []
    for ex, co in f.items():
        c = cmod(co)
        for k in CONST:
            if ex[ix[k]]: c = c * pow(cv[k], ex[ix[k]], p) % p
        w = ex[ix["t"]] - ex[ix["c"]] + ex[ix["d"]]
        out.append((c, w, ex[ix["c"]], ex[ix["d"]], ex[ix["a"]], ex[ix["u"]], ex[ix["v"]], ex[ix["e"]]))
    m = max(o[1] for o in out)
    return m, out
def powers(s, lo, hi):
    tab = {0: np.array([1] + [0] * (NS - 1), dtype=np.int64)}
    for e in range(1, hi + 1): tab[e] = smul(tab[e - 1], s)
    if lo < 0:
        si = sinv(s)
        for e in range(-1, lo - 1, -1): tab[e] = smul(tab[e + 1], si)
    return tab
def evaluate(pf, P):
    """first NS coefficients of zeta^m * f(X(zeta)); P = power tables"""
    m, terms = pf
    res = np.zeros(NS, dtype=np.int64)
    for c, w, j, k, pa, pu, pv, pe in terms:
        s = smul(P["x"][j], P["y"][k])
        if pa: s = smul(s, P["a"][pa])
        if pu: s = smul(s, P["u"][pu])
        if pv: s = smul(s, P["v"][pv])
        if pe: s = smul(s, P["e"][pe])
        sh = m - w
        if sh < NS: res[sh:] = (res[sh:] + c * s[:NS - sh]) % p
    return res
PF = {k: prep(L.field[k]) for k in ("u", "v", "e")}
PR = [prep(L.chart[n]) for n in laurent.ROWS]
assert PF["u"][0] == 1 and PF["v"][0] == 1 and PF["e"][0] == 2
def tables(X, full=False):
    rngs = dict(x=(-8, 12), y=(-8, 12), a=(0, 8), u=(0, 8), v=(0, 8), e=(0, 3)) if full else \
           dict(x=(-3, 4), y=(-3, 4), a=(0, 4), u=(0, 4), v=(0, 4), e=(0, 1))
    return {k: powers(X[k], *rngs[k]) for k in X}
dl, hF = cv["dl"], cv["hF"]
def residuals(X):
    P = tables(X)
    x, y, a, u, v, e = (X[k] for k in "xyauve")
    Dz = (-2 * y + 2 * shift(a, 1) - 2 * shift(x, 2)) % p; Dz[0] = (Dz[0] + dl) % p
    rx = (smul(Dz, deriv(x)) - smul(x, (4 * shift(x, 1) - 2 * a + u) % p)) % p
    ry = (smul(Dz, deriv(y)) - smul(y, (v + 2 * a - 4 * shift(x, 1)) % p)) % p
    ra = (smul(Dz, deriv(a)) + smul(a, a) + 2 * dl * x) % p; ra[0] = (ra[0] - hF) % p
    ru = (shift(smul(Dz, deriv(u)), 1) - evaluate(PF["u"], P)) % p
    rv = (shift(smul(Dz, deriv(v)), 1) - evaluate(PF["v"], P)) % p
    re = (shift(smul(Dz, deriv(e)), 2) - evaluate(PF["e"], P)) % p
    return rx, ry, ra, ru, rv, re
def solve(M, b):
    n = len(b); A = [[int(M[i][j]) % p for j in range(n)] + [int(b[i]) % p] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c]), None)
        if piv is None: raise ZeroDivisionError("resonance: singular linear system")
        A[c], A[piv] = A[piv], A[c]
        iv = pow(A[c][c], -1, p); A[c] = [q * iv % p for q in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [(q - f * s) % p for q, s in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]
X = {k: np.zeros(NS, dtype=np.int64) for k in "xyauve"}
for k in "xy": X[k][0] = rng.randrange(2, p)
rng2 = random.Random(int(sys.argv[3])) if len(sys.argv) > 3 else rng     # optional third argument: seed for a,u,e
for k in "aue": X[k][0] = rng2.randrange(2, p)
if "ontheta" in sys.argv:
    # choose eta0 as a root of the exact Theta3 (quadratic in eta0); exit with status 3 if there is none modulo p
    _t = open("inflection_theta3.txt").read(); _e = _t[_t.index("=") + 1:_t.index(";")].replace("^", "**")
    def _th(ev):
        env = {k: cv[k] for k in CONST}
        env.update(px=int(X["x"][0]), py=int(X["y"][0]), pa=int(X["a"][0]), pu=int(X["u"][0]), pe=ev)
        return eval(_e, {"__builtins__": {}}, env) % p
    f0, f1, f2 = _th(0), _th(1), _th(2)
    A2 = (f2 - 2 * f1 + f0) * pow(2, -1, p) % p; A1 = (f1 - f0 - A2) % p; A0 = f0
    disc = (A1 * A1 - 4 * A2 * A0) % p; rt = pow(disc, (p + 1) // 4, p)
    if rt * rt % p != disc or A2 == 0: sys.exit(3)
    X["e"][0] = (-A1 + rt) * pow(2 * A2, -1, p) % p
    assert _th(int(X["e"][0])) == 0
# v0 from Lam = 0 (order 0 of the u-equation is affine in v0)
X["v"][0] = 0; r0 = int(residuals(X)[3][0]); X["v"][0] = 1; r1 = int(residuals(X)[3][0])
X["v"][0] = (-r0 * pow((r1 - r0) % p, -1, p)) % p
res = residuals(X)
print("order 0 of the u-, v-, eta-equations (Lam = 0):", int(res[3][0]), int(res[4][0]), int(res[5][0]))
for n in range(1, NO + 1):
    unk = [("x", n), ("y", n), ("a", n), ("u", n), ("v", n)] + ([("e", n - 1)] if n >= 2 else [])
    def eqs():
        rx, ry, ra, ru, rv, re = residuals(X)
        out = [int(rx[n - 1]), int(ry[n - 1]), int(ra[n - 1]), int(ru[n]), int(rv[n])]
        return out + ([int(re[n])] if n >= 2 else []), int(re[n])
    for k, i in unk: X[k][i] = 0
    base, _ = eqs()
    cols = []
    for k, i in unk:
        X[k][i] = 1; e1, _ = eqs(); X[k][i] = 0
        cols.append([(a_ - b_) % p for a_, b_ in zip(e1, base)])
    M = [[cols[j][i] for j in range(len(unk))] for i in range(len(unk))]
    sol = solve(M, [(-b_) % p for b_ in base])
    for (k, i), s in zip(unk, sol): X[k][i] = s
    chk, ree = eqs()
    assert not any(chk)
    if n == 1: print("order -1 of the eta-equation after solving order 1 (redundant equation):", ree)
print(f"series solved to order {NO} (eta to order {NO - 1}); constants and point random modulo {p}, seed {seed}")
P = tables(X, full=True)
RHO = []
for name, pf in zip(laurent.ROWS, PR):
    rho = evaluate(pf, P)
    zeros = [q for q in range(NS) if rho[q] == 0]
    first = next((q for q in range(NS) if rho[q] != 0), None)
    print(f"{name.split('_')[0]}: pole order N = {pf[0]}; rho_q = 0 for q in {zeros}; first nonzero: q = {first}")
    RHO.append(rho)
if "dump" in sys.argv:
    for l in range(8): print("RHO", " ".join(str(int(v)) for v in RHO[l]))
print("ratios rho_{l,3}/rho_{0,3}, l = 1..6:", [int(RHO[l][3]) * pow(int(RHO[0][3]), -1, p) % p for l in range(1, 7)],
      " rho_{7,4}/rho_{0,3}:", int(RHO[7][4]) * pow(int(RHO[0][3]), -1, p) % p)
print("ratios rho_{l,4}/rho_{0,4}, l = 1..6:", [int(RHO[l][4]) * pow(int(RHO[0][4]), -1, p) % p for l in range(1, 7)])

# cross-check with the exact computation (inflection_sym.sing): rho_{0,3} = Theta3 / (2^18*5*x0^3*y0^2*phi^2)
# (inflection_sym.sing works with x*y*zeta^5*R_0, hence one more factor x0*y0 than in its printed denominator)
import os, re
if os.path.exists("inflection_theta3.txt") and NO >= 3:
    txt = open("inflection_theta3.txt").read()
    expr = txt[txt.index("=") + 1:txt.index(";")].replace("^", "**")
    env = {k: cv[k] for k in CONST}
    env.update(px=int(X["x"][0]), py=int(X["y"][0]), pa=int(X["a"][0]), pu=int(X["u"][0]), pe=int(X["e"][0]))
    th = eval(expr, {"__builtins__": {}}, env) % p
    x0, y0 = int(X["x"][0]), int(X["y"][0]); phi = (cv["dl"] - 2 * y0) % p
    lhs = int(RHO[0][3]) * 1310720 * pow(x0, 3, p) * y0 * y0 * phi * phi % p
    print("cross-check with the exact Theta3 (inflection_theta3.txt):  rho_{0,3} * 2^18*5*x0^3*y0^2*phi^2 - Theta3(P0) =", (lhs - th) % p, "(mod p)")
