"""Claim 3 of the X72 Section 6 review: the three arbitrary-field-period families of Issan et al.

Source: refs/equilibria_arbitrary_field_periods.tex
  map l. 179-183, mode numbers l. 189-190, C_1..C_5 l. 195-203, D_pm and C_2(rho_a) l. 209-213,
  B = d x/d zeta l. 216-222, psi, p, H(rho, eta) l. 225-233, Jacobian l. 239-244, families l. 260-282,
  derivation (covariant force balance l. 935-962, closure l. 1050-1053, constants l. 1056-1062).

Method (exact, sympy, polynomial arithmetic only).
Generic part, for each family k = 1, 0, -1 with N symbolic: the amplitudes enter through the Euler equations they
satisfy (checked against the paper's explicit C_i in claim3b_explicit.py):
    a = m1 C1 = al^2, b = m3 C3 = be^2 (both > 0), rho al' = m1 al/2, rho be' = -m3 be/2,
    C5 = 2 al be / N (the closure N^2 C5^2 = 4 m1 m3 C1 C3 with C5 > 0), rho (D_- C2)' = -N D_- C2,
    C4 = N^2 C5 / D_+.
1/rho, 1/D_+, 1/D_- are carried as symbols iR, iP, iM with their derivative rules; a final identity is cleared of
iP, iM by multiplying with powers of D_+, D_-.  The sign s and rho_a only enter the constant in C2, which is free.
Horizontal position: x + i y = e^{i m2 zeta} P(w), w = e^{i N zeta}; z = eta + C5 (w - 1/w)/(2i).
Dot products: Re(conj(.)(.)) with conj(w) = 1/w; the phase e^{i m2 zeta} cancels.
"""
import sys
import sympy as sp

sys.stdout.reconfigure(line_buffering=True)
N = sp.Symbol('N', positive=True, integer=True)
eta = sp.Symbol('eta', real=True)
al, be, c2, iR, iP, iM = sp.symbols('alpha beta c2 iR iP iM', real=True)
im1, im3 = sp.symbols('im1 im3', real=True)          # 1/m1, 1/m3 (kept as symbols: sympy expand would expand denominators)
w = sp.Symbol('w')
FAIL = []


def report(name, ok, extra=''):
    print(f'[{"OK" if ok else "FAIL"}] {name}' + ('' if ok else f'   {extra}'))
    if not ok:
        FAIL.append(name)


def conj(f):
    return sp.expand(f).xreplace({sp.I: -sp.I}).subs(w, 1 / w)


def re(f):
    return sp.expand((f + conj(f)) / 2)


def im(f):
    return sp.expand((f - conj(f)) / (2 * sp.I))


def generic(kk):
    m1, m2, m3 = 1 + (kk - 1) * N, 1 + kk * N, 1 + (kk + 1) * N
    A, Bs = al**2, be**2
    Dp = (m1 + m2) * A + (m3 + m2) * Bs
    Dm = (m1 + m2) * A - (m3 + m2) * Bs
    c5 = 2 * al * be / N
    C1, C3, C4 = A * im1, Bs * im3, N**2 * c5 * iP

    dal, dbe = m1 * al * iR / 2, -m3 * be * iR / 2
    dDp = sp.diff(Dp, al) * dal + sp.diff(Dp, be) * dbe
    dDm = sp.diff(Dm, al) * dal + sp.diff(Dm, be) * dbe
    rules = {al: dal, be: dbe, c2: c2 * (-N * iR - dDm * iM), iP: -iP**2 * dDp, iM: -iM**2 * dDm, iR: -iR**2}

    def d_rho(f):
        return sp.expand(sum(sp.diff(f, s) * ds for s, ds in rules.items()))

    def d_zeta(f):
        return sp.expand(sp.I * N * w * sp.diff(f, w))

    def zero(expr):
        """expr is a polynomial in iP, iM, im1, im3 (and the rest); test it vanishes when iP = 1/D_+, iM = 1/D_-,
        im1 = 1/m1, im3 = 1/m3, by multiplying with the matching powers of D_+, D_-, m1, m3."""
        e = sp.expand(expr)
        if e == 0:
            return True
        gens = (iP, iM, im1, im3)
        dens = (Dp, Dm, m1, m3)
        poly = sp.Poly(e, *gens)
        top = [max(m[i] for m in poly.monoms()) for i in range(4)]
        tot = 0
        for mon, cf in poly.terms():
            fac = 1
            for i in range(4):
                fac *= dens[i]**(top[i] - mon[i])
            tot += cf * fac
        return sp.expand(tot) == 0

    print(f'--- family k = {kk}: (m1, m2, m3) = ({m1}, {m2}, {m3})')
    P = C1 / w + c2 + sp.I * eta * C4 - C3 * w
    z = eta + c5 * (w - 1 / w) / (2 * sp.I)
    Q = sp.expand(sp.I * m2 * P + d_zeta(P))
    P_r, P_e = d_rho(P), sp.expand(sp.diff(P, eta))
    z_r, z_e, z_z = d_rho(z), sp.Integer(1), d_zeta(z)
    d_, e_ = m2 * c2, m2 * eta * C4

    report('G1 B_x + i B_y = i e^{i m2 zeta}(a e^{-iN zeta} + d + i e - b e^{iN zeta})  [a=m1C1, b=m3C3, d=m2C2, e=m2 eta C4]',
           zero(Q - sp.I * (A / w + d_ + sp.I * e_ - Bs * w)))
    report('G2 paper B_x + i B_y (l. 218) = zeta derivative of the map',
           zero(Q - (sp.I * m1 * C1 / w + sp.I * m2 * (c2 + sp.I * eta * C4) - sp.I * m3 * C3 * w)))
    report('G3 B_z = N C5 cos(N zeta)', zero(z_z - N * c5 * (w + 1 / w) / 2))

    g_rz = re(conj(P_r) * Q) + sp.expand(z_r * z_z)
    g_ez = re(conj(P_e) * Q) + sp.expand(z_e * z_z)
    g_zz = re(conj(Q) * Q) + sp.expand(z_z**2)
    E = sp.expand((A + Bs)**2 + m2**2 * (c2**2 + eta**2 * C4**2))      # the paper's H(rho, eta), l. 232
    # covariant force balance (paper l. 948-952): d_zeta g_{i zeta} - d_i g_{zeta zeta} = d_i p, p = const - E (l. 228-230)
    report('G4 force balance rho component: d_zeta g_rz - d_rho g_zz = -d_rho E', zero(d_zeta(g_rz) - d_rho(g_zz) + d_rho(E)))
    report('G5 force balance eta component: d_zeta g_ez - d_eta g_zz = -d_eta E', zero(d_zeta(g_ez) - sp.diff(g_zz, eta) + sp.diff(E, eta)))
    Jac = sp.expand(z_r * im(conj(Q) * P_e) - z_z * im(conj(P_r) * P_e) + z_e * im(conj(P_r) * Q))
    Jpaper = Dm * iR * iP * ((A + Bs)**2 - m2**2 * eta**2 * C4**2) - Dp * iR * iM * m2**2 * c2**2
    report('G6 Jacobian det dx/d(rho,zeta,eta) = paper formula l. 241-242 (zeta-independent: div B = 0)', zero(Jac - Jpaper))

    # Fourier modes of H = |B|^2 = g_zz; hat H_{jN} is the coefficient of w^j
    pol = sp.Poly(sp.expand(g_zz * w**4), w)
    modes = {kk_ - 4: sp.expand(cf) for (kk_,), cf in pol.terms()}
    present = sorted(j for j, cf in modes.items() if not zero(cf))
    print('   modes of H present (units of N):', present)
    H0, H1, Hm1, H2 = (modes.get(j, sp.Integer(0)) for j in (0, 1, -1, 2))
    report('G7 hat H_{2N} = 0', zero(H2) and zero(modes.get(-2, sp.Integer(0))))
    report('G8 hat H_0 = E = (a+b)^2 + d^2 + e^2', zero(H0 - E))
    report('G9 hat H_N = (a-b) d + i (a+b) e', zero(H1 - ((A - Bs) * d_ + sp.I * (A + Bs) * e_)))
    report('G10 |hat H_N|^2 = (a+b)^2 E - (a+b)^4 - 4ab d^2',
           zero(sp.expand(H1 * Hm1) - sp.expand((A + Bs)**2 * E - (A + Bs)**4 - 4 * A * Bs * d_**2)))
    report('G11 H has only the modes 0, +-N', set(present) <= {-1, 0, 1})
    # slope of the power in E at fixed rho and its rho derivative
    slope = sp.expand((A + Bs)**2)
    report("G12 d/drho (a+b)^2 = 2 (a+b)(m1 a - m3 b)/rho", zero(d_rho(slope) - 2 * (A + Bs) * (m1 * A - m3 * Bs) * iR))
    report('G13 d/drho (a/b) = (a/b) 2 m2 / rho  (so m1 a - m3 b has at most one zero when m2 != 0)',
           zero(d_rho(al**2 * (1 / be**2)) - al**2 / be**2 * 2 * m2 * iR))
    print('   d E/d eta =', sp.factor(sp.diff(E, eta)), ' with iP = 1/D_+  (nonzero iff eta * m2 * C5 != 0)')


for kk in (1, 0, -1):
    generic(kk)

print()
print('(The explicit amplitudes of the paper are checked against these relations in claim3b_explicit.py.)')

print()
if FAIL:
    print('FAILED:', FAIL)
    sys.exit(1)
print('ALL CHECKS PASSED')
