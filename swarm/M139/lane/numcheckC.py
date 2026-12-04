"""Independent numerical test of the building blocks of Theorem C with x-DEPENDENT test functions (finite differences,
numpy).  For arbitrary smooth p(y,z), c0(y,z), t(y,z), r(x,y,z) put m = e^{2r}, c = c0 + t e^{-p}/m.  The metric
dx^2/F + (m/F)(dx - F dy + F c dz)^2 + dz^2/m is not flat, but the polynomials of angleC.py must satisfy
   L1 = m F Ric11,                       L2 = P [ Ric23 - (t/2)(Ric33 - Ric22) ],          2 (Dv - Psi) = F (Ric33 - Ric22),
   E13g = -(P/R) Ric13,                  E12g = R F Ric12                                   (frame components, P = sqrt F, R = sqrt m)
   D(L1) = DL1 + dL1/dv (Dv - Psi),      D(L2) = DL2 + dL2/dv (Dv - Psi)                    (the differentiation rules)
where v = Dr, w = r_y, k = Nr, Dw, Dk are computed from r by finite differences.  This tests the terms that vanish
for a Killing u (which flatcheckC.py cannot see).
"""
import numpy as np
from numcheck import d1, ricci
import angleC as AC
from lp import *

pf = lambda X: 0.3*np.sin(X[1]) + 0.2*X[2] + 0.15*X[1]*X[2] + 0.1*np.cos(X[2])
c0f = lambda X: 0.2*np.sin(X[1] + 0.5*X[2]) + 0.3*X[1] + 0.1*X[2]**2
tf = lambda X: 0.7 + 0.2*np.cos(X[1]) * X[2]
rf = lambda X: 0.3*np.sin(X[0])*np.cos(X[1]) + 0.1*X[2]*np.cos(X[0]) + 0.2*X[1]*X[2] + 0.1
Ff = lambda X: np.exp(2*pf(X))
cf = lambda X: c0f(X) + tf(X) * np.exp(-pf(X)) * np.exp(-2*rf(X))
def gA(X):
    F = Ff(X); m = np.exp(2*rf(X)); c = cf(X)
    th = np.array([1.0, -F, F*c])
    return np.outer([1, 0, 0], [1, 0, 0]) / F + (m/F) * np.outer(th, th) + np.outer([0, 0, 1], [0, 0, 1]) / m
def dd(fun, X, ny, nz, h=2e-2):
    if ny: return d1(lambda Y: dd(fun, Y, ny - 1, nz, h), X, 1, h)
    if nz: return d1(lambda Y: dd(fun, Y, 0, nz - 1, h), X, 2, h)
    return fun(X)
Dop = lambda fun: (lambda Y: d1(fun, Y, 1) + Ff(Y) * d1(fun, Y, 0))
Nop = lambda fun: (lambda Y: d1(fun, Y, 2) + cf(Y) * d1(fun, Y, 1))
vF, wF, kF = Dop(rf), (lambda Y: d1(rf, Y, 1)), Nop(rf)
pols = {"L1": AC.L1, "L2": AC.L2, "DL1": AC.DL1, "DL2": AC.DL2, "E13g": AC.E13g, "E12g": AC.E12g, "Psi": AC.Psi,
        "dL1dv": AC.L1.diffvar(("v", ())), "dL2dv": AC.L2.diffvar(("v", ()))}
allv = set()
for pol in pols.values(): allv |= pol.vars()
def jets(X, full=True):
    val = {("m", ()): np.exp(2*rf(X)), ("E", ()): np.exp(-pf(X)), ("v", ()): vF(X), ("w", ()): wF(X), ("k", ()): kF(X)}
    if full:
        val[("Dw", ())] = Dop(wF)(X); val[("Dk", ())] = Dop(kF)(X)
    for vr in allv:
        name, idx = vr
        if name in ("p", "c0", "t"):
            val[vr] = dd({"p": pf, "c0": c0f, "t": tf}[name], X, idx[0], idx[1])
    return val
def ev(pol, val):
    tot = 0.0
    for mono, cfc in pol.d.items():
        term = float(cfc)
        for vr, e in mono: term *= val[vr] ** e
        tot += term
    return tot
X0 = np.array([0.37, -0.52, 0.81])
val = jets(X0)
Ric = ricci(gA, X0)
F = Ff(X0); P = np.sqrt(F); m = np.exp(2*rf(X0)); R = np.sqrt(m); c = cf(X0); t = tf(X0)
Efr = np.array([[P, 1/P, 0], [0, -1/(P*R), 0], [0, R*c, R]])
RF = Efr @ Ric @ Efr.T
Dv = Dop(vF)(X0)
Psi = ev(AC.Psi, val)
res = {"L1 - m F Ric11": ev(AC.L1, val) - m*F*RF[0, 0],
       "L2 - P[Ric23 - t/2 (Ric33-Ric22)]": ev(AC.L2, val) - P*(RF[1, 2] - 0.5*t*(RF[2, 2] - RF[1, 1])),
       "2(Dv-Psi) - F(Ric33-Ric22)": 2*(Dv - Psi) - F*(RF[2, 2] - RF[1, 1]),
       "E13g + (P/R) Ric13": ev(AC.E13g, val) + (P/R)*RF[0, 2],
       "E12g - R F Ric12": ev(AC.E12g, val) - R*F*RF[0, 1]}
L1f = lambda Y: ev(AC.L1, jets(Y, full=False)); L2f = lambda Y: ev(AC.L2, jets(Y, full=False))
res["D(L1) - DL1 - dL1/dv (Dv-Psi)"] = Dop(L1f)(X0) - ev(AC.DL1, val) - ev(pols["dL1dv"], val)*(Dv - Psi)
res["D(L2) - DL2 - dL2/dv (Dv-Psi)"] = Dop(L2f)(X0) - ev(AC.DL2, val) - ev(pols["dL2dv"], val)*(Dv - Psi)
sizes = {"L1": ev(AC.L1, val), "L2": ev(AC.L2, val), "E13g": ev(AC.E13g, val), "E12g": ev(AC.E12g, val), "DL1": ev(AC.DL1, val), "DL2": ev(AC.DL2, val), "v-w": val[("v", ())] - val[("w", ())]}
print("sizes:", {k: float("%.3g" % x) for k, x in sizes.items()})
for k, x in res.items(): print("   %-36s %.1e" % (k, abs(x)))
assert max(abs(x) for x in res.values()) < 2e-5
print("numerical check of the Theorem C building blocks (x-dependent m) passed")
