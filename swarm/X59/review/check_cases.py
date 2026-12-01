"""Referee checks of X59's reflection identity, the geodesic formula and the constant-speed case.

All three by own routes (no use of the lane's check.py):
- reflection: the parity map on p_j, q_j directly on the printed polynomial;
- geodesic: the explicit curve m = c + r tanh t, u = r sech t with t'' = -sinh t/(2r), as rational functions of
  e = exp(t) and t1 = t'; Phat evaluated on it directly (this does not use the flux identity (5));
- constant speed: p = q e^{i theta}, theta' = 2 beta u, rationally parametrised by T = tan(theta/2); Phat evaluated
  directly as a rational function of T.
"""
import sys
import time

import sympy as sp

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import CONSTS, P, Q, aF, aFF, aFFF, aG, conj_pq, dFG, dGG, eta, load_phat, m, u  # noqa: E402

t0 = time.time()
phat = load_phat()
jets = P + Q
P0 = phat.xreplace({c: 0 for c in CONSTS})
jetfree = phat.xreplace({j: 0 for j in jets})
Pc = sp.expand(phat - P0 - jetfree)


def im(f):
    return sp.expand((f - conj_pq(f)) / (2 * sp.I))


def re(f):
    return sp.expand((f + conj_pq(f)) / 2)


# ---------------- reflection (kappa even, tau odd: p odd, j-th jet has parity (-1)^(j+1); u, m even) -------------
sig = {**{P[j]: (-1) ** (j + 1) * P[j] for j in range(5)}, **{Q[j]: (-1) ** (j + 1) * Q[j] for j in range(5)}}
assert sp.expand(P0.xreplace(sig) - P0) == 0
assert sp.expand(im(Pc).xreplace(sig) + im(Pc)) == 0
re_c_even = sp.expand((re(Pc) + re(Pc).xreplace(sig)) / 2)
pos = sp.expand(im(jetfree) / u)
expect = 4 * aG * (aFF - 2 * aF * eta + aF * (3 * m**2 - u**2) + 2 * aG * m * (m**2 + u**2))
assert sp.expand(pos - expect) == 0
print("reflection: P0 entirely even; Im of the constant-dependent jet terms odd; w Im(jet-free) = 4aG[...]: OK")
print("   (even part of Re of the constant-dependent jet terms:",
      "zero" if re_c_even == 0 else re_c_even, ")")

# ---------------- stellarator symmetry (kappa even, tau even: p(-s) = -conj p(s)); m = m0 + odd -------------------
sst = {**{P[j]: (-1) ** (j + 1) * Q[j] for j in range(5)}, **{Q[j]: (-1) ** (j + 1) * P[j] for j in range(5)}}
P0s = P0.xreplace(sst)
assert sp.expand(P0s - conj_pq(P0)) == 0
print("stellarator symmetry: P0(-s) = conj P0(s), so Re P0 is even and Im P0 odd in s: OK")

# ---------------- geodesic -----------------------------------------------------------------------------------------
e = sp.symbols("e", positive=True)
t1 = sp.symbols("t1", real=True)
r, c = sp.symbols("r", positive=True), sp.symbols("c", real=True)
sinh, cosh = (e - 1 / e) / 2, (e + 1 / e) / 2
tanh, sech = (e**2 - 1) / (e**2 + 1), 2 * e / (e**2 + 1)


def Dg(f):
    """d/ds along t'' = -sinh t/(2r): de/ds = e t1, dt1/ds = -sinh/(2r)."""
    return sp.together(f.diff(e) * e * t1 + f.diff(t1) * (-sinh / (2 * r)))


mg = c + r * tanh
ug = r * sech
mu1 = Dg(mg) + sp.I * Dg(ug)
pg = sp.together(sp.I * mu1 / (2 * ug))
# check m' = 2u Im p and u' = -2u Re p
pr, pi = sp.together((pg + pg.subs(sp.I, -sp.I)) / 2), sp.together((pg - pg.subs(sp.I, -sp.I)) / (2 * sp.I))
assert sp.simplify(Dg(mg) - 2 * ug * pi) == 0 and sp.simplify(Dg(ug) + 2 * ug * pr) == 0
Eg = sp.together(pr**2 + pi**2 + 1 / (4 * ug))
assert sp.simplify(Eg - (t1**2 + cosh / r) / 4) == 0
assert sp.simplify(Dg(Eg)) == 0
pj = [pg]
for _ in range(4):
    pj.append(sp.together(Dg(pj[-1])))
qj = [sp.together(f.subs(sp.I, -sp.I)) for f in pj]
sub = {**{P[j]: pj[j] for j in range(5)}, **{Q[j]: qj[j] for j in range(5)}, u: ug, m: mg}


def on_geodesic(f):
    return sp.together(sp.expand(f).xreplace(sub))


wImP0 = on_geodesic(im(P0) / u)
assert sp.simplify(wImP0 - sinh / (4 * r**2)) == 0
print("geodesic: w Im P0 = sinh t/(4 r^2) on t'' = -sinh t/(2r) (direct evaluation, not via (5)): OK")
# full polynomial with aF = -aG c: the part of w Im Phat even in t1 is sinh t/(4r^2) + 8 aG^2 r^3 tanh t + const
full = im(phat) / u
full = full.xreplace({aF: -aG * c})
F = on_geodesic(full)
F_even = sp.together((F + F.subs(t1, -t1)) / 2 - sinh / (4 * r**2) - 8 * aG**2 * r**3 * tanh)
F_even = sp.simplify(F_even)
assert not F_even.has(e) and not F_even.has(t1), F_even
print("geodesic: even-in-t' part of w Im Phat (aF = -aG c) = sinh t/(4r^2) + 8 aG^2 r^3 tanh t + (", F_even, "): OK")

# ---------------- constant hyperbolic speed --------------------------------------------------------------------------
T = sp.symbols("T", real=True)
q, beta, cc, m0 = sp.symbols("q beta cc m0", real=True)
Xc = q * (1 - T**2) / (1 + T**2)
Yc = q * 2 * T / (1 + T**2)
uc = (cc - Yc) / beta
mc = m0 - Xc / beta


def Dc(f):
    """d/ds: dT/ds = (1 + T^2) beta u = (1 + T^2)(cc - Y)."""
    return sp.together(f.diff(T) * (1 + T**2) * (cc - Yc))


pc = Xc + sp.I * Yc
assert sp.simplify(Dc(mc) - 2 * uc * Yc) == 0 and sp.simplify(Dc(uc) + 2 * uc * Xc) == 0
assert sp.simplify(Dc(pc) - 2 * sp.I * beta * uc * pc) == 0
pjc = [pc]
for _ in range(4):
    pjc.append(sp.together(Dc(pjc[-1])))
qjc = [sp.together(f.subs(sp.I, -sp.I)) for f in pjc]
subc = {**{P[j]: pjc[j] for j in range(5)}, **{Q[j]: qjc[j] for j in range(5)}, u: uc, m: mc}
# the first equation holds identically with aG = 0, aF = -beta/2: I = beta m0/2
Ic = (uc * Dc(Xc**2 + Yc**2) + Xc / 2 - (-beta / 2) * mc)
assert sp.simplify(Ic - beta * m0 / 2) == 0
base = {aG: 0, aF: -beta / 2}


def numer_T(f):
    num, den = sp.fraction(sp.together(sp.expand(f).xreplace(subc).xreplace(base)))
    return sp.Poly(sp.expand(num), T)


imnum = numer_T(im(phat))
sol = sp.solve(imnum.coeffs(), [dFG, dGG], dict=True)
print("constant speed: Im Phat = 0 identically iff", sol)
assert len(sol) == 1
dsol = sol[0]
assert sp.simplify(dsol[dGG] - beta**2 * (2 * cc**2 + q**2 / 4) / cc) == 0
assert sp.simplify(dsol[dFG] + m0 * dsol[dGG]) == 0
# the real part is examined in check_speed.py
print(f"done in {time.time() - t0:.1f} s")
