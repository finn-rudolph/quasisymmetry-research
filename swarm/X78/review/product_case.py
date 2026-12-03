"""Referee's own check of X78 proj6_surfaces.md, product case (q = cd algebraic in t), P != 0 branch.

Own K=1 Bishop-section dictionary (derived in REVIEW.md from swarm/X64/lane/polys/README.md): K0=1, Kb0=1/t, u0=1,
ub0=t, g0=a, gb0=b/t, b=a+delta t, a=c+d-delta t/2-y/2, Q_n/K^2 with Q_0/K^2 = t c, (D+2 Dlog K) recursion,
Dlog K = a-2c; barred: Qb_0 K^2 = d/t, (D-2 Dlog K); Da = hF - a^2 - 2 delta t c; y = Dlog t, w = Dlog c.
Rows from C3.txt and res_L45.json only. Sympy, no lane code.
"""
import json, sys
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
t, c, y, w, w1, delta, q0 = sp.symbols("t c y w w1 delta q0")
PAR = sp.symbols("hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG")
P_ = dict(zip([str(p) for p in PAR], PAR))
hF, omF, omG = P_["hF"], P_["omF"], P_["omG"]


def rows():
    out = {"C3": sp.sympify((ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**"))}
    raw = json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text())
    for name in ("L4_W11", "L4_H03"):
        f = 0
        for n, d, fac in raw[name]:
            term = sp.Rational(n, d)
            for v, e in fac:
                term *= (sp.Integer(1) if v == "I" else sp.Symbol(v))**e   # strip I (one per W term)
            f += term
        out[name] = f
    return out


def main(remaining):
    q = (q0 - 1/(16*t)) if not remaining else -1/(16*t)
    if remaining:
        omGv = 0
    d = q/c
    a = c + d - delta*t/2 - y/2
    b = a + delta*t
    Dt, Dc = t*y, c*w
    Da_rhs = hF - a**2 - 2*delta*t*c

    def Dgen(f, Dw, Dy):
        return sp.diff(f, t)*Dt + sp.diff(f, c)*Dc + sp.diff(f, y)*Dy + sp.diff(f, w)*Dw
    # Dy from Da: a depends on t,c,y -> Da = D(a) with unknown Dy
    Dy_s = sp.Symbol("Dy")
    Dy = sp.solve(sp.Eq(Dgen(a, 0, Dy_s), Da_rhs), Dy_s)[0]
    DlogK = a - 2*c
    env = {"K0": 1, "Kb0": 1/t, "u0": 1, "ub0": t, "g0": a, "gb0": b/t, "I": 1}
    Q = [t*c]; Qb = [d/t]
    for n in range(2):
        Q.append(sp.expand(Dgen(Q[-1], w1, Dy) + 2*DlogK*Q[-1]))
        Qb.append(sp.expand(Dgen(Qb[-1], w1, Dy) - 2*DlogK*Qb[-1]))
    R = rows()
    sub = {sp.Symbol(f"Q{j}"): Q[j] for j in range(3)}
    sub.update({sp.Symbol(f"Qb{j}"): Qb[j] for j in range(3)})
    sub.update({sp.Symbol(k): v for k, v in env.items()})
    if remaining:
        sub[omG] = 0
    C3 = sp.expand(sp.together(R["C3"].subs(sub, simultaneous=True)))
    num = sp.numer(sp.together(C3))
    assert sp.Poly(num, w1).degree() <= 0, "Dw does not cancel in C3"
    # C3 linear in w? if the Q2/Qb2 jets cancel Dw, solve for w
    pw = sp.Poly(num, w)
    assert pw.degree() == 1, pw.degree()
    wsol = sp.cancel(-pw.coeff_monomial(1)/pw.coeff_monomial(w))
    py = sp.Poly(sp.numer(sp.together(wsol)), y); den = sp.denom(sp.together(wsol))
    assert sp.Poly(den, y).degree() == 0
    print("w = P y^2 + ... with P =", sp.factor(py.coeff_monomial(y**2)/den))
    # now everything as explicit functions of t,c,y (w = wsol); recompute all jets (W11 needs Q3, Qb3)
    Dy_e = sp.cancel(Dy.subs(w, wsol))
    a_e = a  # a has no w
    def Dfun(f):
        return sp.cancel(sp.diff(f, t)*t*y + sp.diff(f, c)*c*wsol + sp.diff(f, y)*Dy_e)
    Qe, Qbe = [t*c], [d/t]
    for n in range(3):
        Qe.append(sp.cancel(Dfun(Qe[-1]) + 2*(a_e - 2*c)*Qe[-1]))
        Qbe.append(sp.cancel(Dfun(Qbe[-1]) - 2*(a_e - 2*c)*Qbe[-1]))
        print("jet", n+1, "done", flush=True)
    sub2 = {sp.Symbol(f"Q{j}"): Qe[j] for j in range(4)}
    sub2.update({sp.Symbol(f"Qb{j}"): Qbe[j] for j in range(4)})
    sub2.update({sp.Symbol(k): v for k, v in env.items()})
    if remaining:
        sub2[omG] = 0
    # sanity: C3 vanishes identically with the explicit jets
    chk = sp.cancel(R["C3"].subs(sub2, simultaneous=True))
    print("C3 with explicit jets:", chk, flush=True)
    for name in ("L4_W11",):
        f = sp.cancel(sp.together(R[name].subs(sub2, simultaneous=True)))
        nm, dn = sp.numer(f), sp.denom(f)
        assert sp.Poly(dn, y).degree() == 0
        P = sp.Poly(sp.expand(nm), y)
        deg = P.degree()
        print(name, "y-degree", deg, flush=True)
        for k in range(deg, max(deg-4, -1), -1):
            co = sp.factor(sp.cancel(P.coeff_monomial(y**k)/dn))
            print("  [y^%d]" % k, co, flush=True)


if __name__ == "__main__":
    main("--remaining" in sys.argv)
