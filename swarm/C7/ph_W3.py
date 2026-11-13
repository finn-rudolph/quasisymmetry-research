"""Perfectly harmonic functions in R^3: test the candidate branch W3 = {F4 = 0, T = 0} of the compatibility variety,
  F4: 32 k^2 r^2 = (N + 4k^2)^2 + Y^2/2,     T: 24 k r Y = 3 N^2 + 3 Y^2 - 4 k^2 N - 64 k^4,
  N = b1^2 + b2^2, Y = 2 b1 b2   (X = b1^2 - b2^2 != 0).
Evaluates all 16 compatibility conditions of ph_full.py and the tangency conditions e_a(F4), e_a(T) at points of W3
with 50 digits.
Run: swarm/sw run C7 swarm/C7/ph_W3.py
"""
import pickle
import mpmath as mp
import sympy as sp
import ph_full as pf
from ph_full import k, b1, b2, r, Z, d

mp.mp.dps = 50
loc = dict(k=k, b1=b1, b2=b2, r=r)
full = pickle.load(open("swarm/C7/ph_full.pkl", "rb"))
Nn, Yy = b1**2 + b2**2, 2 * b1 * b2
F4 = 32 * k**2 * r**2 - (Nn + 4 * k**2) ** 2 - Yy**2 / 2
T = 24 * k * r * Yy - (3 * Nn**2 + 3 * Yy**2 - 4 * k**2 * Nn - 64 * k**4)

if __name__ == "__main__":
    conds = {}
    for name, fl in full.items():
        e = sp.Integer(1)
        for fs, m in fl:
            e *= sp.sympify(fs, locals=loc) ** m
        conds[name] = e
    for a in range(3):
        conds[f"e{a + 1}(F4)"] = sp.numer(sp.cancel(sp.together(d(F4, a))))
        conds[f"e{a + 1}(T)"] = sp.numer(sp.cancel(sp.together(d(T, a))))
    fn = {nm: sp.lambdify(Z, e, "mpmath") for nm, e in conds.items()}
    for Nv in (mp.mpf(4), mp.mpf(2), mp.mpf(7)):
        Yv = mp.sqrt((3 * Nv - 16) ** 2 * (Nv + 4) / 168)
        if Yv > Nv:
            print("N =", Nv, ": |Y| > N, no real point")
            continue
        for sgn in (1, -1):
            Yv2 = sgn * Yv
            sp_, sm_ = mp.sqrt(Nv + Yv2), mp.sqrt(Nv - Yv2)
            b1v, b2v = (sp_ + sm_) / 2, (sp_ - sm_) / 2
            rv = (3 * Nv**2 + 3 * Yv2**2 - 4 * Nv - 64) / (24 * Yv2)
            pt = (mp.mpf(1), b1v, b2v, rv)
            scale = lambda nm: max(abs(pt[1]), abs(pt[2]), abs(pt[3]), 1) ** sp.Poly(conds[nm], *Z).total_degree()
            vals = {nm: abs(f(*pt)) / scale(nm) for nm, f in fn.items()}
            print(f"N={mp.nstr(Nv, 3)} Y={mp.nstr(Yv2, 6)} b=({mp.nstr(b1v, 6)},{mp.nstr(b2v, 6)}) r={mp.nstr(rv, 6)}: "
                  f"F4={mp.nstr(F4.subs(dict(zip(Z, pt))), 3)} coefP={mp.nstr(Nv * rv + b1v * b2v, 4)}")
            print("   nonzero (>1e-30):", {nm: mp.nstr(v, 3) for nm, v in vals.items() if v > mp.mpf(10) ** -30})
            print("   max of the vanishing ones:", mp.nstr(max([v for v in vals.values() if v <= mp.mpf(10) ** -30] + [0]), 3))
