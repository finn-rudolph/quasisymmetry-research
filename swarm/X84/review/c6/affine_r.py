"""Fork V5 extension, item (c): r-entry of x_Sigma - x_B, exact in L (unconstrained affine chart, free.Frozen
'affine2', P exact, F = L(P+V) - 16PV + n). On the W30/W31 graph the AT and T^2 coefficients of det^3 R
(R = H41 and H41 + H42); A = c V T x gives the T^2 coefficient a_R c V x + b_R, root x_R = -b_R/(a_R c V).
Base F = 0 at A = T = 0: P = L V/(16 V - L); homogeneity: L = 1, V = (1 + r)/(16 r). All profiles symbolic."""
import sys
import time
import sympy as sp
from free import Frozen
T0 = time.time()
ch = Frozen("affine2", 2, extra_params=("u",))
r = ch.r
g = r.g
H41, H42, W30, W31 = (ch.row(k) for k in ("H41", "H42", "W30", "W31"))
O = {v: r.zero for v in r.small}
d0 = lambda R, v: r.part(r.subs(R.derivative(v), O), 0)  # noqa: E731
an, az, bn, bz = d0(W30, "n"), d0(W30, "z"), d0(W31, "n"), d0(W31, "z")
det = r.red(an * bz - az * bn)
lin = lambda R: r.part(r.subs(R, {"n": r.zero, "z": r.zero}), 1)  # noqa: E731
N1 = r.red(-(bz * lin(W30) - az * lin(W31)))
Z1 = r.red(-(an * lin(W31) - bn * lin(W30)))
syms = {nm: sp.Symbol(nm) for nm in r.names}
for un in r.units:
    syms["i" + un] = 1 / syms[un]


def S(p):
    return sum(sp.Rational(int(cf.p), int(cf.q)) * sp.prod([syms[nm] ** e for nm, e in zip(r.names, ex) if e])
               for ex, cf in p.terms())


L, V, P, c, d, x, rr = sp.symbols("L V P c d x r")
roots = {}
for name, R in (("B", H41), ("Sigma", r.red(H41 + H42))):
    Rn, Rz = d0(R, "n"), d0(R, "z")
    Pi = r.red(det * R - (Rn * bz - Rz * bn) * W30 - (Rz * an - Rn * az) * W31)
    G = r.subs(Pi, {"n": r.red(N1 * g["u"]), "z": r.red(Z1 * g["u"])})
    G2 = r.red(sum((r.red(r.coeff(G, "u", e) * det ** (2 - e)) for e in range(3)), r.zero))
    q2 = r.part(G2, 2)
    aR = S(r.coeff(r.coeff(q2, "A", 1), "T", 1))
    bR = S(r.coeff(q2, "T", 2))
    sub = {P: L * V / (16 * V - L)}
    aR, bR = sp.cancel(aR.subs(sub)), sp.cancel(bR.subs(sub))
    roots[name] = sp.cancel(-bR / (aR * c * V))
    print(name, "root free symbols:", sorted(map(str, roots[name].free_symbols)), f"[{time.time()-T0:.0f}s]", flush=True)
diff = sp.cancel((roots["Sigma"] - roots["B"]).subs({L: 1, V: (1 + rr) / (16 * rr)}))
xb = sp.cancel(roots["B"].subs({L: 1, V: (1 + rr) / (16 * rr)}))
print("x_B at r -> 0:", sp.limit(xb, rr, 0), flush=True)
ser = sp.series(diff, rr, 0, 3).removeO()
print("x_Sigma - x_B = ", sp.factor(ser.coeff(rr, 0)), "+ (", sp.factor(ser.coeff(rr, 1)), ") r + (",
      sp.factor(ser.coeff(rr, 2)), ") r^2 + ...", flush=True)
print("lane (speed_roots.txt): first r coefficient 17920/243", flush=True)
print("time", round(time.time() - T0, 1), flush=True)
