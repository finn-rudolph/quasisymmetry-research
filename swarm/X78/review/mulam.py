"""Referee's own (mu, lambda) expansion for X78 irregular_position.md (bounded x, 0<p<1), from own Frenet rows.
mu=1/Dy, lam=t Dy, E=mu D, A=Es, B=-E log mu; D^j s = mu^-j Z_j(A), D^j y = mu^-j Z_j(1), Z_{j+1}=(E+jB)Z_j.
Solve mu C = 0, mu^2 W = 0 for A, B by total degree; then mu^3 P, mu^3 M with P = W31 - DC + 2(s+x)C,
M = W30 - 35 W/4. Own code throughout (rows from compare_jets.own, checked equal to the lane's)."""
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from flint import fmpq, fmpq_mpoly_ctx
import compare_jets as CJ

MM, LL = int(sys.argv[1]) if len(sys.argv) > 1 else 4, int(sys.argv[2]) if len(sys.argv) > 2 else 4
LR, names = CJ.LR, CJ.names
rows = {nm: CJ.to_t(CJ.own(cb))[0] for nm, cb in CJ.combos.items()}
LG = CJ.LG
lfield = {"t": 2*LG["t"]*(LG["s"] - LG["x"]), "x": LG["hF"] - LG["x"]**2 + 2*LG["b"]*LG["t"]*LG["y"] - LG["b"]**2*LG["t"]**2}
for k in ("s", "y"):
    lfield[k] = LG[k+"1"]
    for j in range(1, CJ.IJ.MAXJET):
        lfield[f"{k}{j}"] = LG[f"{k}{j+1}"]


def LD(f):
    out = LR.constant(0)
    for k, v in lfield.items():
        df = f.derivative(names.index(k))
        if df != 0:
            out += df*v
    return out


C, W, W30, W31 = rows["C3"], rows["L4_W11"], rows["W30"], rows["W31"]
P = W31 - LD(C) + 2*(LG["s"] + LG["x"])*C
M = W30 - fmpq(35, 4)*W
# coefficient ring: x,s,y,b,profiles
cn = ["x", "s", "y", "b"] + sorted(CJ.PARAMS)
K = fmpq_mpoly_ctx.get(tuple(cn))
KG = dict(zip(cn, K.gens()))
x, s, y, b = (KG[k] for k in ("x", "s", "y", "b"))
h = KG["hF"]
kz, ko = K.constant(0), K.constant(1)
MUMAX, LAMAX = MM + 8, LL   # extra mu room for the mu^-J prefactors


def ok(i, j):
    return 0 <= j <= LAMAX and i <= MUMAX


def mul(f, g):
    out = defaultdict(lambda: kz)
    for (i, j), a in f.items():
        for (k, l), c in g.items():
            if ok(i+k, j+l):
                out[i+k, j+l] += a*c
    return {p: v for p, v in out.items() if v != 0}


def add(*fs):
    out = defaultdict(lambda: kz)
    for f in fs:
        for p, v in f.items():
            out[p] += v
    return {p: v for p, v in out.items() if v != 0}


def scal(f, c):
    return {p: v*c for p, v in f.items() if v*c != 0}


def E(f, A, B):
    """E on series in mu, lam with coefficients in K: E mu=-B mu, E lam=lam(B+2mu(s-x)), Ex=mu(h-x^2+2b mu lam y
    - b^2 mu^2 lam^2), Es=A, Ey=1."""
    out = []
    for (i, j), v in f.items():
        # mu and lam exponents: E(mu^i lam^j) = mu^i lam^j ((j-i) B + 2 j mu (s-x))
        out.append(scal(B, v*(j-i)) if j != i else {})
        out[-1] = {(p[0]+i, p[1]+j): c for p, c in out[-1].items() if ok(p[0]+i, p[1]+j)}
        extra = {}
        if j and ok(i+1, j):
            extra[(i+1, j)] = 2*j*(s-x)*v
        dx = v.derivative(0)
        if dx != 0:
            for (di, dj), c in (((1, 0), h - x**2), ((2, 1), 2*b*y), ((3, 2), -b**2)):
                if ok(i+di, j+dj):
                    extra[(i+di, j+dj)] = extra.get((i+di, j+dj), kz) + c*dx
        ds = v.derivative(1)
        if ds != 0:
            out.append({(p[0]+i, p[1]+j): c*ds for p, c in A.items() if ok(p[0]+i, p[1]+j)})
        dy = v.derivative(2)
        if dy != 0:
            extra[(i, j)] = extra.get((i, j), kz) + dy
        out.append(extra)
    return add(*out)


def to_K(c):
    """lane-ring coefficient (no jets, no t) -> K"""
    d = {}
    for e, co in c.to_dict().items():
        ee = [0]*len(cn)
        for nm, p in zip(names, e):
            if p:
                ee[cn.index(nm)] = p
        d[tuple(ee)] = co
    return K.from_dict(d)


def evaluate(f, shift, A, B):
    """mu^shift * f with t=mu lam, s_j = mu^-j Z_j(A), y_j = mu^-j Z_j(1)"""
    Zs, Zy = {}, {}
    zs, zy = A, {(0, 0): ko}
    for j in range(1, 8):
        Zs[j], Zy[j] = zs, zy
        zs = add(E(zs, A, B), scal(mul(B, zs), K.constant(j)))
        zy = add(E(zy, A, B), scal(mul(B, zy), K.constant(j)))
    groups = defaultdict(lambda: LR.constant(0))
    for e, co in f.to_dict().items():
        key = tuple(e[names.index(k)] for k in names if k[0] in "sy" and k[1:].isdigit())
        tpow = e[names.index("t")]
        rest = [0 if (nm == "t" or (nm[0] in "sy" and nm[1:].isdigit())) else p for nm, p in zip(names, e)]
        groups[(tpow, key)] += LR.from_dict({tuple(rest): co})
    jetnames = [k for k in names if k[0] in "sy" and k[1:].isdigit()]
    out = defaultdict(lambda: kz)
    cache = {}
    for (tpow, key), co in groups.items():
        J = sum(int(nm[1:])*p for nm, p in zip(jetnames, key))
        prod = {(0, 0): ko}
        for nm, p in zip(jetnames, key):
            for _ in range(p):
                prod = mul(prod, (Zs if nm[0] == "s" else Zy)[int(nm[1:])])
        c = to_K(co)
        for (i, j), v in prod.items():
            ii, jj = i + tpow + shift - J, j + tpow
            if 0 <= jj <= LAMAX and ii <= MM:
                out[ii, jj] += c*v
    return {p: v for p, v in out.items() if v != 0}


A, B = {}, {}
for n in range(0, MM + LL + 1):
    c1, w1 = evaluate(C, 1, A, B), evaluate(W, 2, A, B)
    assert all(i >= 0 for i, j in [*c1, *w1]), "negative mu power"
    assert all(i+j >= n for i, j in [*c1, *w1]), n
    A = add(A, {p: v for p, v in c1.items() if sum(p) == n})
    B = add(B, {p: v*fmpq(1, 2) for p, v in w1.items() if sum(p) == n})
print("A low:", {p: str(v) for p, v in A.items() if sum(p) <= 2})
print("B low:", {p: str(v) for p, v in B.items() if sum(p) <= 1})
pp, mmm = evaluate(P, 3, A, B), evaluate(M, 3, A, B)
print("P orders with i<2:", sorted(p for p in pp if p[0] < 2 and p[0] + p[1] <= MM))
print("M orders with i<2:", sorted(p for p in mmm if p[0] < 2 and p[0] + p[1] <= MM))
for key in ((2, 0), (2, 1), (2, 2), (3, 0)):
    print("P", key, pp.get(key, 0), "| M", key, mmm.get(key, 0))

# post-processing: the two residue identities on 0<p<=1/2 (own derivation, REVIEW.md verdict 6)
import sympy as sp
sx = {k: sp.Symbol(k) for k in cn}
X_, S_, Y_, r_ = sx["x"], sx["s"], sx["y"], sp.Symbol("r")
o_, h_, g_, f_ = sx["omF"], sx["hF"], sx["omG"], sx["hFF"]


def tosym(v):
    return sp.sympify(str(v).replace("^", "**"), locals=sx)


def diag(data, n):
    return sp.expand(sum(tosym(co)*r_**j for (i, j), co in data.items() if i + j == n))


P0, P1, M0, M1 = diag(pp, 3), diag(pp, 4), diag(mmm, 3), diag(mmm, 4)
F_ = (4 - o_)*X_**2 - 3*X_*S_ - 2*h_*g_*X_ + 5*h_ - f_
print("P0 is free of y:", sp.diff(P0, Y_) == 0, "; dM0/dy =", sp.factor(sp.diff(M0, Y_)))
at = sp.expand(M1.subs(X_, 3*S_))
print("M1(3s,s,y,r): y-degree", sp.degree(at, Y_), "[y^2] =", sp.factor(at.coeff(Y_, 2)))
Rs = sp.cancel(P0.subs({X_: 3*S_, r_: 0})/(20*S_))
assert sp.expand(P0.subs(X_, 3*S_) - (P0.subs({X_: 3*S_, r_: 0}) - 20*S_*r_)) == 0
first = sp.expand((h_ - X_**2 - 3*(F_ - 4*r_) + 12*r_).subs(X_, 3*S_).subs(r_, Rs))
second = sp.expand(((h_ - X_**2)*sp.diff(P0, X_) + (F_ - 4*r_)*sp.diff(P0, S_) - 2*S_*r_*sp.diff(P0, r_)
                    + sp.diff(P1, Y_)).subs(X_, 3*S_).subs(r_, Rs))
c1 = sp.factor(first.coeff(S_, 2)); c2 = sp.factor(second.coeff(S_, 4))
print("first identity [s^2]:", c1, "; second identity [s^4]:", c2, "; second at the root of the first:",
      [sp.factor(c2.subs(o_, rt)) for rt in sp.solve(c1, o_)])
