"""M181: exact check of the factorization of X155's top coefficient (swarm/X155/determinant.md, sections 2-4),
as it is used in Lemma 8 of infinite.md:

    a_21 = +- det(M_f)^3 * K * det_slow,        a16 (six-variable) = J^2 I' det(M_f) K   (n6.py),

where M_f = M1[:4,:4], K = Krylov determinant of the fast row L_f, and det_slow is the observability determinant of
    T s = a_s s + I' h,  T w = b_s s + p_u w + I' r,  T h = 0,  T r = -A m h,   output J s + H w
(rows C, TC + C M_s, ... , four rows).  Hence a_21 / a16 = +- det(M_f)^2 det_slow / (J^2 I').

Run from the repository root:  swarm/sw run M181 swarm/M181/factor_check.py
Also checked: det_slow = J^4 I'^6 * (-G^2 (2 Lam' - Lam^2 + 2 Lam nu + 4 mu G)), the closed form of part B of
second_factor.py for the system (20), and the identity (19).
Exact rational arithmetic on the Solov'ev base point of poly_jets.py (not isodynamic, A != 0) and on the test
reference J (j = 1, xi = 1/20).  Exit 3 if a ratio is not +-1.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
from sympy import Matrix, zeros, expand, diff, Add, Rational
import poly_rows as R
from poly_jets import background, polynomial, evaluate, Ser

n = R.n
vars8 = R.vars8
weights = (0, 1, 1, 2, 3, 5, 1, 3)
M1 = zeros(8); M0 = zeros(8)
C5 = zeros(1, 8); C4 = zeros(1, 8)
for i, expr in enumerate(list(R.rows) + [R.C]):
    wmax = 1 + weights[i] if i < 8 else 5
    for j, v in enumerate(vars8):
        for term in Add.make_args(expand(diff(expr, v))):
            if not term: continue
            order = 2 * term.as_powers_dict()[n] + weights[j]
            assert order <= wmax
            if order >= wmax - 1:
                a0_ = term.subs(n, 1)
                if i == 8: (C5 if order == wmax else C4)[0, j] += a0_
                else: (M1 if order == wmax else M0)[i, j] += a0_

rho, c, k, z, A, q, t = R.rho, R.c, R.k, R.z, R.A, R.q, R.t
eta = R.eta
beta = k - eta * z
f = c * (1 + eta)
J = beta * f / c
B0 = -rho**-2
b = -1 / (c * rho)
chi = (eta * t - R.g) / b
H = chi / c
Ip = -c / rho
pu = 2 * eta * t
S = q - t
Cd = c * B0 * (pu - 2 * S)
Vu = B0 * (R.X(R.L) + R.a0 * R.L) - 2 * R.omega * z * f - R.m
Delta = beta * J - A**2 * chi**2 * B0
dstar = A**2 * chi * H / Delta
ustar = -A * beta * H / Delta
a_s = pu + Cd * dstar + Vu * ustar
b_s = A * (Vu * c * B0 * dstar + Cd * f * ustar + Vu - R.m)
ok = True
# consistency of the slow rows with M0 (symbolic)
xs = Matrix(vars8)
slow = (M0[4:, :] * xs)
exp_s = Cd * vars8[1] + Vu * vars8[2] + pu * vars8[4] + Ip * vars8[6]
exp_w = A * Vu * c * B0 * vars8[1] + A * Cd * f * vars8[2] + A * (Vu - R.m) * vars8[4] + pu * vars8[5] + Ip * vars8[7]
for nm, val in (("s", slow[0] - exp_s), ("w", slow[1] - exp_w), ("h", slow[2]), ("r", slow[3] + A * R.m * vars8[6])):
    good = expand(val) == 0 or sp.cancel(val) == 0
    print(("OK   " if good else "FAIL ") + f"slow row {nm} of M0 as in determinant (17)"); ok &= good

needed = set()
for ex in (J, H, Ip, pu, a_s, b_s, A * R.m):
    needed |= sp.sympify(ex).free_symbols
allsyms = set()
for mat in (M1, M0, C5, C4): allsyms |= mat.free_symbols


def run(tag, series, Tser):
    wrap = lambda x: Ser.const(x)
    env = {s_: series(str(s_)) for s_ in needed}
    memo = {}
    ev = lambda ex: evaluate(sp.sympify(ex), env, memo, wrap)
    Js, Hs, Ips, pus, as_, bs_, Ams = (ev(x) for x in (J, H, Ip, pu, a_s, b_s, A * R.m))
    zero = Ser.const(0)
    Ms = [[as_, zero, Ips, zero], [bs_, pus, zero, Ips], [zero, zero, zero, zero], [zero, zero, Ams * (-1), zero]]
    rows = [[Js, Hs, zero, zero]]
    for _ in range(3):
        prev = rows[-1]
        new = []
        for j in range(4):
            acc = Tser(prev[j])
            for l in range(4):
                acc = acc + prev[l] * Ms[l][j]
            new.append(acc)
        rows.append(new)
    slowdet = Matrix([[Rational(x.c[0].numerator, x.c[0].denominator) for x in rw] for rw in rows]).det()
    # the closed form of part B of second_factor.py for the system (20):
    #   det_slow = J^4 I'^6 * ( -G^2 (2 Lam' - Lam^2 + 2 Lam nu + 4 mu G) ),  ' = T/I',
    #   G = (T F + A m F^2)/I', F = H/J, mu = A m/I', nu = p_u/I' - F (b_s/I' + mu), Lam = G'/G + nu + 2 F mu
    Iinv = Ips.inv()
    dot = lambda x: Tser(x) * Iinv
    Fs = Hs * Js.inv()
    mu = Ams * Iinv
    Gs_ = dot(Fs) + mu * Fs * Fs
    nu = pus * Iinv - Fs * (bs_ * Iinv + mu)
    Lam = dot(Gs_) * Gs_.inv() + nu + Fs * mu * 2
    det20 = (Gs_ * Gs_ * (dot(Lam) * 2 - Lam * Lam + Lam * nu * 2 + mu * Gs_ * 4)) * (-1)
    closed20 = (Js * Js * Js * Js) * (Ips * Ips * Ips * Ips * Ips * Ips) * det20
    c20 = Rational(closed20.c[0].numerator, closed20.c[0].denominator)
    r20 = c20 / slowdet if slowdet != 0 else None
    print(f"[{tag}] J^4 I'^6 (-G^2 (2 Lam' - Lam^2 + 2 Lam nu + 4 mu G)) / det_slow = {r20}")
    # (19): a_s - p_u = -F (b_s + A m)
    e19 = (as_ - pus + Fs * (bs_ + Ams)).iszero()
    print(f"[{tag}] (19) a_s - p_u = -F_* (b_s + A m) along the meridian: {e19}")
    global ok
    ok &= (r20 is not None and abs(r20) == 1) and e19
    val = {s_: Rational(series(str(s_)).c[0].numerator, series(str(s_)).c[0].denominator) for s_ in allsyms}
    m1 = M1.subs(val); m0 = M0.subs(val); c5 = C5.subs(val); c4 = C4.subs(val)
    Lf = (c5 * m0 + c4 * m1)[:, :4]
    Mf = m1[:4, :4]
    kry = Matrix.vstack(Lf, Lf * Mf, Lf * Mf**2, Lf * Mf**3).det()
    poly, maxdeg = polynomial(series, Tser)
    a21 = Rational(poly[21].numerator, poly[21].denominator) if len(poly) > 21 else Rational(0)
    pred = Mf.det()**3 * kry * slowdet
    ratio = pred / a21 if a21 != 0 else None
    Jv = Rational(Js.c[0].numerator, Js.c[0].denominator); Iv = Rational(Ips.c[0].numerator, Ips.c[0].denominator)
    a16 = Jv**2 * Iv * Mf.det() * kry
    print(f"[{tag}] a_21 = {float(a21):.6e}; det(M_f)^3 K det_slow / a_21 = {ratio}; det_slow = {float(slowdet):.6e};"
          f" a_21/a16 = {float(a21 / a16):.6e}")
    ok &= ratio is not None and abs(ratio) == 1


def main():
    global ok
    r_, ps = sp.symbols("r psi")
    W = (ps - r_**4 / 8) / (1 + r_**2) * 2
    fS = r_**3 / 2 + r_ * W
    g2S = 2 * (ps - r_**4 / 8) * (1 + r_**2)
    A2S = sp.Rational(7, 4) - 2 * ps
    series, Tser, sym, extra = background(fS, g2S, r_, [ps], {ps: 1}, A2S, {r_: Fr(1), ps: Fr(3, 8)}, (1, Fr(5, 4), 1))
    run("S", series, Tser)
    Aex = 1 + ps / 10
    Kex = sp.Rational(12, 25) + sp.Rational(25, 18) * Aex**2
    fJ = r_ * (Kex - r_**2 / 2)
    lam = sp.Rational(3, 10) * (r_ - sp.Rational(5, 3) * Aex)
    g2J = r_**2 - Aex**2 - fJ**2 + ps * r_**2 * lam
    xi = Fr(1, 20); A0 = 1 + xi / 10
    ser, Tse, symJ, exJ = background(fJ, g2J, r_, [ps], {ps: 1}, Aex**2, {r_: Fr(5, 3) * A0, ps: xi},
                                     (Fr(16, 15) * A0, Fr(4, 3) * A0, A0), k_commutator=True)
    run("J, j = 1, xi = 1/20", ser, Tse)
    if not ok:
        print("a check failed"); sys.exit(3)
    print("all checks passed")


if __name__ == "__main__":
    main()
