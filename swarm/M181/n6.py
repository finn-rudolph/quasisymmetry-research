"""M181: the top coefficient of the six-variable determinant D6 (hypothesis (N6) of infinite.md).

Run from the repository root:  swarm/sw run M181 swarm/M181/n6.py

Scaled variables of swarm/X155/determinant.md: D = lambda^2, column weights (0,1,1,2,3,5,1,3) for (y,d,u,e,s,w,h,r).
Part 1 (symbolic, rules of swarm/X155/check_rows.py via poly_rows.py):
  a. every P-row i has order <= 1 + weight_i and the constraint row C has order <= 5 (asserted while reading M1, M0, C5, C4);
  b. C5 = J s + H w and C5 M1 = 0, so C_1 = T C_0 + C_0 M has order <= 5, and C_i has order <= 4 + i for i >= 1;
     hence lambda-degree of D6 <= 5 + (5+6+7+8+9) - (0+1+1+2+3+1) = 32, i.e. degree <= 16 in D;
  c. M1 has zero rows s, w, h, r and zero column h; the h entry of R1 = T C5 + C5 M0 + C4 M1 is J I'.
Part 2 (exact rational numbers at the base points of poly_jets.py / d6_general.py):
  a16 (from the determinant, by interpolation) is compared with
     det(top),  top = rows  C5, R1, R1 M1, R1 M1^2, R1 M1^3, R1 M1^4  on the six columns (y,d,u,e,s,h),
  and with the closed form   J * (J I') * det(fast) * Krylov(Lrow; fast),   fast = M1[:4,:4], Lrow = R1[:4]
  (Krylov = det of the rows Lrow, Lrow fast, Lrow fast^2, Lrow fast^3: the first factor of a_21 in X155).
Exit 3 if a comparison fails.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
from sympy import Matrix, zeros, expand, diff, Add, Rational
import poly_rows as R
from poly_jets import background, polynomial, det_poly

n = R.n
vars8 = R.vars8
weights = (0, 1, 1, 2, 3, 5, 1, 3)
M1 = zeros(8); M0 = zeros(8)
C5 = zeros(1, 8); C4 = zeros(1, 8)
for i, expr in enumerate(list(R.rows) + [R.C]):
    wmax = 1 + weights[i] if i < 8 else 5
    for j, v in enumerate(vars8):
        aij = expand(diff(expr, v))
        for term in Add.make_args(aij):
            if not term: continue
            dn = term.as_powers_dict()[n]
            order = 2 * dn + weights[j]
            assert order <= wmax, (i, j, order, wmax, term)
            if order >= wmax - 1:
                a0_ = term.subs(n, 1)
                if i == 8: (C5 if order == wmax else C4)[0, j] += a0_
                else: (M1 if order == wmax else M0)[i, j] += a0_
print("1a. orders: P-rows <= 1 + weight, C <= 5: OK (asserted)")
ok = True
def check(val, name):
    global ok
    good = all(expand(x) == 0 or sp.cancel(x) == 0 for x in (val if isinstance(val, Matrix) else [val]))
    print(("OK   " if good else "FAIL ") + name); ok &= good

rho, c, k, z, A = R.rho, R.c, R.k, R.z, R.A
eta = R.eta
beta = k - eta * z
J = beta * (1 + eta)
H = rho * (R.g - eta * R.t)
Ip = -c / rho
y, d, u, e, s, w, h, r = vars8
check(C5 - Matrix([[0, 0, 0, 0, J, H, 0, 0]]), "1b. C5 = J s + H w")
check(C5 * M1, "1b. C5 M1 = 0")
check(M1[4:, :], "1c. rows s, w, h, r of M1 vanish")
check(M1[:, 6], "1c. column h of M1 vanishes")
R1sym_h = (C5 * M0 + C4 * M1)[0, 6]
check(R1sym_h - J * Ip, "1c. h entry of R1 = J I'")
check(M0[5, 6], "1c. M0[w, h] = 0")
print("1b. hence degree of D6 in D <= (5 + 5+6+7+8+9 - 8)/2 = 16")

six = [0, 1, 2, 3, 4, 6]
allsyms = set()
for mat in (M1, M0, C5, C4): allsyms |= mat.free_symbols


def compare(tag, series, Tser):
    global ok
    val = {s_: Rational(series(str(s_)).c[0].numerator, series(str(s_)).c[0].denominator) for s_ in allsyms}
    m1 = M1.subs(val); m0 = M0.subs(val); c5 = C5.subs(val); c4 = C4.subs(val)
    # T C5 at the point: T acts on J and H; use the series of the entries
    def Tval(ex):
        if ex == 0: return Rational(0)
        from poly_jets import evaluate, Ser
        raise RuntimeError
    # T(C5) only has s and w entries; the w entry is outside the six columns and the s entry T(J) is needed:
    # get T J from the series of J along the meridian.
    from poly_jets import evaluate, Ser
    env = {s_: series(str(s_)) for s_ in J.free_symbols}
    Jser = evaluate(sp.sympify(J), env, {}, lambda x: Ser.const(x))
    TJ = Tser(Jser).c[0]
    TC5 = zeros(1, 8); TC5[0, 4] = Rational(TJ.numerator, TJ.denominator)
    R1 = TC5 + c5 * m0 + c4 * m1
    R1[0, 5] = 0; R1[0, 7] = 0                       # entries w, r are not needed (rows w, r of M1 vanish)
    rows = [c5, R1]
    for _ in range(4): rows.append(rows[-1] * m1)
    top = Matrix([[rw[0, j] for j in six] for rw in rows])
    dtop = top.det()
    fast = m1[:4, :4]
    Lrow = R1[:, :4]
    kry = Matrix.vstack(Lrow, Lrow * fast, Lrow * fast**2, Lrow * fast**3).det()
    Jv = J.subs(val); Ipv = Ip.subs(val)
    closed = Jv * (Jv * Ipv) * fast.det() * kry
    poly, maxdeg, full = polynomial(series, Tser, extra_rows=0, want_matrix=True)
    p6, md6 = det_poly([[rw[j_] for j_ in six] for rw in full[:6]])
    a16 = Rational(p6[16].numerator, p6[16].denominator) if len(p6) > 16 else Rational(0)
    deg = len(p6) - 1
    r1 = dtop / a16 if a16 != 0 else None
    r2 = closed / a16 if a16 != 0 else None
    print(f"[{tag}] degree of D6 = {deg}; a16 = {float(a16):.6e}; det(top)/a16 = {r1}; closed form/a16 = {r2};"
          f" Krylov = {float(kry):.4e}, J = {float(Jv):.4f}, I' = {float(Ipv):.4f}, det(fast) = {float(fast.det()):.4f}")
    good = deg <= 16 and r1 is not None and abs(r1) == 1 and abs(r2) == 1
    ok &= good
    return good


def main():
    global ok
    r_, ps = sp.symbols("r psi")
    W = (ps - r_**4 / 8) / (1 + r_**2) * 2
    fS = r_**3 / 2 + r_ * W
    g2S = 2 * (ps - r_**4 / 8) * (1 + r_**2)
    A2S = sp.Rational(7, 4) - 2 * ps
    series, Tser, sym, extra = background(fS, g2S, r_, [ps], {ps: 1}, A2S, {r_: Fr(1), ps: Fr(3, 8)}, (1, Fr(5, 4), 1))
    compare("S", series, Tser)
    a_, P_, K_ = sp.symbols("a P K")
    Pp = sp.Rational(3, 2) * P_**2
    Kp = (-a_ * Pp + P_ * (1 - K_**2) / K_ + 4 * K_ * P_) / (2 - a_ * P_ / K_)
    ap = 2 * (a_ * Kp + 1 - K_**2) / K_
    fI = r_ * (K_ - r_**2 * P_ / 2)
    g2I = r_**2 - a_ - fI**2
    series, Tser, sym, extra = background(fI, g2I, r_, [a_, P_, K_], {a_: ap, P_: Pp, K_: Kp}, a_,
                                          {r_: Fr(5, 3), a_: Fr(1), P_: Fr(1), K_: Fr(841, 450)}, (Fr(16, 15), Fr(4, 3), 1))
    compare("I", series, Tser)
    mm = Fr(15, 52); G3 = Fr(4, 3); f3 = G3 * 2 * mm / (1 + mm**2); g3 = G3 * (1 - mm**2) / (1 + mm**2)
    P3 = 2 * (Fr(19, 10) - f3 / Fr(5, 3)) / Fr(25, 9)
    series, Tser, sym, extra = background(fI, g2I, r_, [a_, P_, K_], {a_: ap, P_: Pp, K_: Kp}, a_,
                                          {r_: Fr(5, 3), a_: Fr(1), P_: P3, K_: Fr(19, 10)}, (g3, G3, 1))
    compare("I3", series, Tser)
    if not ok:
        print("a check failed"); sys.exit(3)
    print("all checks passed")


if __name__ == "__main__":
    main()
