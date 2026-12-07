"""M151 check (group 4): do local solutions of level 3 satisfy the PRINTED second-order QS equations of
Jorge, Sengupta, Landreman, Nucl. Fusion 60, 076021 (2020) (arXiv:2003.06388): eq. (sandra1) for psi_31^s and the
linear system Psi_3' = M_3 Psi_3 + M_4 (eq. qseqs2fin, appendix bb1-bb4), parsed from the LaTeX source by jsl_parse.py?

Method (exact rational Taylor series at s = 0, eta-bar = B0 = 1, nu = 2 pi B0 F0):
 1. Generate a local solution of the sigma equation and of M23's Q2 = 0 (= C_3 = 0 by c3_vs_q2.py) with arbitrary
    rational data: tau(s) a polynomial, kappa, kappa', kappa'', sigma at 0, constants b20, b11, b02.
 2. psi_31^s from (sandra1); psi_31^c, psi_33^c, psi_33^s from rows 1, 3, 4 of the ODE with unknown initial values
    (three basis solutions plus a particular one).
 3. Row 2 of the ODE is then an overdetermined linear condition L0 = 0 on the three initial values, one equation per
    Taylor order. Report the ranks: consistent iff rank(augmented) = rank.
 Control: the same with Q2 != 0 (kappa''' perturbed) must be inconsistent.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M151/checks')
import jsl_parse as J

N = 16  # Taylor order of kappa
DIAG = True
FIX = False
LASTRES = []


class S:
    def __init__(self, c, n=None):
        if not isinstance(c, list):
            c = [Fr(c)] + [Fr(0)] * (N - 1)
        self.c = [Fr(x) for x in c]
    def __len__(self): return len(self.c)
    def _co(self, o):
        return o if isinstance(o, S) else S([Fr(o)] + [Fr(0)] * (len(self) - 1))
    def __add__(self, o):
        o = self._co(o); n = min(len(self), len(o)); return S([self.c[i] + o.c[i] for i in range(n)])
    __radd__ = __add__
    def __neg__(self): return S([-x for x in self.c])
    def __sub__(self, o): return self + (-self._co(o))
    def __rsub__(self, o): return self._co(o) - self
    def __mul__(self, o):
        o = self._co(o); n = min(len(self), len(o))
        return S([sum(self.c[i] * o.c[k - i] for i in range(k + 1)) for k in range(n)])
    __rmul__ = __mul__
    def inv(self):
        n = len(self); r = [Fr(1) / self.c[0]]
        for k in range(1, n):
            r.append(-sum(self.c[i] * r[k - i] for i in range(1, k + 1)) / self.c[0])
        return S(r)
    def __truediv__(self, o):
        o = self._co(o); return self * o.inv()
    def __rtruediv__(self, o): return self._co(o) * self.inv()
    def __pow__(self, e):
        assert int(e) == e
        e = int(e)
        if e < 0: return (self.inv()) ** (-e)
        r = self._co(1)
        for _ in range(e): r = r * self
        return r
    def d(self): return S([(i + 1) * self.c[i + 1] for i in range(len(self) - 1)])


from sympy.printing.str import StrPrinter


class _ExactPrinter(StrPrinter):
    def _print_Rational(self, e):
        return '_F(%d, %d)' % (e.p, e.q)


def xl(args, expr):
    """exact replacement for sp.lambdify.  sp.lambdify prints Rational(8, 3) as 8/3 and sp.sstr prints a constant
    Rational(1, 7) as 1/7, i.e. Python floats, which silently entered the Fraction series (bug found 00:50 and 00:55;
    all runs before 00:55 were float-contaminated).  Rationals are printed as Fraction(p, q) here."""
    names = ['_a%d' % i for i in range(len(args))]
    e = sp.sympify(expr).subs(dict(zip(args, sp.symbols(names))))
    assert not e.atoms(sp.Float), 'float in expression'
    return eval('lambda ' + ','.join(names) + ': ' + _ExactPrinter().doprint(e), {'_F': Fr})


def run(nu, kap0, kap1, kap2, sig0, tau_poly, b20, b11, b02, perturb=0, return_series=False, kick=None):
    nu = Fr(nu)
    # symbolic right-hand sides
    k, k1, k2, k3, sg, ta, t1, t2 = sp.symbols('k k1 k2 k3 sg ta t1 t2')
    NU = sp.Rational(nu.numerator, nu.denominator)
    sig1 = -NU * (1 + sg**2 + 1 / k**4) - 2 * ta / k**2
    # sigma'' by the chain rule along the solution
    def dd(e):  # total derivative with kappa', ... and sigma' = sig1
        return (sp.diff(e, k) * k1 + sp.diff(e, k1) * k2 + sp.diff(e, k2) * k3 + sp.diff(e, sg) * sig1
                + sp.diff(e, ta) * t1 + sp.diff(e, t1) * t2)
    w = k1 / k
    P = w - NU * sg; T = ta + NU / k**2
    P1 = dd(P); T1 = dd(T); P2 = dd(P1); T2 = sp.Symbol('T2x')
    # T2 needs tau'': include via t2 (already in dd of T1 through t1 -> t2)
    T2 = dd(T1)
    f = sp.Rational
    a2 = 1 / k**2; a4 = a2**2; KK2 = k**2
    Th = (P**2 + T**2) / 2; Th1 = P * P1 + T * T1; Th2 = P * P2 + P1**2 + T * T2 + T1**2
    B20_, B11_, B02_ = [sp.Rational(Fr(x).numerator, Fr(x).denominator) for x in (b20, b11, b02)]
    Q2 = (f(8, 3) * Th2 + f(4, 3) * w * (Th1 + 2 * P * Th) - f(20, 3) * P * Th1 - f(8, 3) * P * P * Th
          + (f(16, 3) * NU**2 * a4 + f(4, 3) * NU**2 - 8 * NU * a2 * T) * Th + f(4, 3) * NU * a2 * (P1 * T - P * T1) - 4 * NU * T
          + f(2, 3) * KK2 * (P1 - 2 * P * P + w * P + w * w) - f(1, 3) * NU**2 * KK2 + f(2, 3) * NU**2 * a2
          + B20_ * (-f(4, 3) * NU**2 * a2 + f(2, 3) * NU**2 * KK2 - f(4, 3) * KK2 * (w - P)**2 + f(16, 3) * NU * T)
          + B02_ * (f(2, 3) * NU**2 * a2 - f(4, 3) * NU**2 * KK2 + f(2, 3) * KK2 * (w - P)**2 - f(8, 3) * NU * T)
          + B11_ * (-4 * NU * a2 * P - 4 * (w - P) * T - 2 * NU * KK2 * (w - P)))
    Q2 = sp.together(sp.expand(Q2))
    num = sp.expand(sp.numer(Q2))
    cK3 = num.coeff(k3, 1); rest = sp.expand(num - cK3 * k3)
    assert sp.expand(cK3.diff(k3)) == 0 and sp.expand(rest.diff(k3)) == 0
    R = -rest / cK3 + perturb  # kappa''' on the solution (perturb != 0: control)
    Rf = xl((k, k1, k2, sg, ta, t1, t2), R)
    S1f = xl((k, sg, ta), sig1)
    # tau series
    tau = S([Fr(x) for x in tau_poly] + [Fr(0)] * (N - len(tau_poly)))
    tau1, tau2 = tau.d(), tau.d().d()
    kc = [Fr(kap0), Fr(kap1), Fr(kap2) / 2] + [Fr(0)] * (N - 3)
    sc = [Fr(sig0)] + [Fr(0)] * (N - 1)
    for m in range(N - 3):
        # series valid to order m are enough
        K = S(kc[:m + 3]); Sg = S(sc[:m + 1])
        L = m + 1
        Kt = S(K.c[:L]); K1 = S(K.d().c[:L]); K2 = S(K.d().d().c[:L])
        Tt, T1s, T2s = S(tau.c[:L]), S(tau1.c[:L]), S(tau2.c[:L])
        Sgt = S(Sg.c[:L])
        r = Rf(Kt, K1, K2, Sgt, Tt, T1s, T2s)
        kc[m + 3] = r.c[m] / ((m + 1) * (m + 2) * (m + 3))
        s1 = S1f(S(kc[:L]), Sgt, Tt)
        sc[m + 1] = s1.c[m] / (m + 1)
    M = N - 3
    if kick is not None:   # change one Taylor coefficient of kappa after the fact (jsl_converse.py)
        kc[kick[0]] += kick[1]
    if return_series:
        return kc[:M], sc[:M], tau.c[:M]
    K = S(kc[:M]); Sg = S(sc[:M])
    # derivatives (each loses one order)
    K1 = K.d(); K2 = K1.d(); K3 = K2.d()
    Sg1 = Sg.d(); Sg2 = Sg1.d()
    Tt, T1s, T2s = S(tau.c[:M]), S(tau1.c[:M]), S(tau2.c[:M])
    L = M - 3
    cut = lambda x: S(x.c[:L])
    if DIAG:
        Qf = xl((k, k1, k2, k3, sg, ta, t1, t2), num)
        chk = Qf(cut(K), cut(K1), cut(K2), cut(K3), cut(Sg), cut(Tt), cut(T1s), cut(T2s))
        sgchk = cut(Sg1) - S1f(cut(K), cut(Sg), cut(Tt))
        print('   Q2 numerator on the series (should be 0 unless control):', [float(x) for x in chk.c[:6]])
        print('   sigma equation residual:', [float(x) for x in sgchk.c[:6]])
    env = dict(k=cut(K), kp=cut(K1), kpp=cut(K2), kppp=cut(K3), sg=cut(Sg), sp=cut(Sg1), spp=cut(Sg2), ta=cut(Tt),
               tp=cut(T1s), tpp=cut(T2s), eb=1, B0=1)
    out, M3, M4 = J.load()
    if FIX:   # printed M3[4,3] = 3 kappa^2 sigma/(2 etabar^2); the re-derivation (jsl_derive.py) gives sigma' there
        M3 = M3.copy(); M3[3, 2] = M3[3, 2].subs(J.NAMES['sg'], J.NAMES['sp'])
    F0v = sp.Symbol('F0')
    subsF = {F0v: NU / (2 * sp.pi)}
    def ev(e):
        e = sp.simplify(e.subs(subsF))
        syms = [J.NAMES[n] for n in ('k', 'kp', 'kpp', 'kppp', 'sg', 'sp', 'spp', 'ta', 'tp', 'tpp', 'eb', 'B0')]
        g = xl(syms, e)
        v = g(*[env[n] for n in ('k', 'kp', 'kpp', 'kppp', 'sg', 'sp', 'spp', 'ta', 'tp', 'tpp', 'eb', 'B0')])
        return v if isinstance(v, S) else S([Fr(sp.Rational(v).p, sp.Rational(v).q)] + [Fr(0)] * (L - 1))
    lhs, rhs = out['sandra1']
    coef = sp.simplify((lhs / J.NAMES['psi31s']).subs(subsF))
    psi31s = ev(rhs / coef / sp.pi)   # psi3 rescaled by 1/pi (JSL psi carries a factor pi B0)
    M3e = [[ev(M3[i, j]) for j in range(4)] for i in range(4)]
    M4e = [ev(M4[i] / sp.pi) for i in range(4)]
    # integrate rows 1,3,4 (indices 0,2,3) for a = psi31c, b = psi33c, c = psi33s
    def integrate(init, with_inhom):
        a = [Fr(init[0])] + [Fr(0)] * (L - 1); b = [Fr(init[1])] + [Fr(0)] * (L - 1); c = [Fr(init[2])] + [Fr(0)] * (L - 1)
        ps = psi31s if with_inhom else S([Fr(0)] * L)
        for m in range(L - 1):
            A, B, C = S(a), S(b), S(c)
            def row(i):
                r = M3e[i][0] * A + M3e[i][1] * ps + M3e[i][2] * B + M3e[i][3] * C
                return r + M4e[i] if with_inhom else r
            a[m + 1] = row(0).c[m] / (m + 1); b[m + 1] = row(2).c[m] / (m + 1); c[m + 1] = row(3).c[m] / (m + 1)
        A, B, C = S(a), S(b), S(c)
        L0 = ps.d() - (M3e[1][0] * S(A.c[:L - 1]) + M3e[1][1] * S(ps.c[:L - 1]) + M3e[1][2] * S(B.c[:L - 1])
                       + M3e[1][3] * S(C.c[:L - 1]) + (S(M4e[1].c[:L - 1]) if with_inhom else 0))
        return L0
    part = integrate((0, 0, 0), True)
    basis = [integrate(e, False) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    nrow = len(part)
    Mx = sp.Matrix([[sp.Rational(basis[j].c[i].numerator, basis[j].c[i].denominator) for j in range(3)] for i in range(nrow)])
    rhsv = sp.Matrix([-sp.Rational(part.c[i].numerator, part.c[i].denominator) for i in range(nrow)])
    if DIAG:
        sol = Mx[:3, :].LUsolve(rhsv[:3, :]) if Mx[:3, :].rank() == 3 else None
        if sol is not None:
            res = Mx * sol - rhsv
            LASTRES[:] = list(res)
            print('   residuals by order:', [0 if x == 0 else '%.3g (num %d bits, den %d bits)' % (float(x), sp.Rational(x).p.bit_length(), sp.Rational(x).q.bit_length()) for x in res[:5]])
    return nrow, Mx.rank(), Mx.row_join(rhsv).rank()


if __name__ == '__main__':
    import jsl_derive_data
    for FIX in (False, True):
        print('M3[4,3] as printed' if not FIX else "M3[4,3] with sigma -> sigma' (typo correction)")
        for inst, data in enumerate(jsl_derive_data.DATA):
            n, r, ra = run(**data)
            print('instance', inst, 'level-3 solution:  equations', n, ' rank', r, ' augmented rank', ra, ' consistent:', r == ra)
            n, r, ra = run(**data, perturb=sp.Rational(1, 10))
            print('instance', inst, 'control (Q2 != 0): equations', n, ' rank', r, ' augmented rank', ra, ' consistent:', r == ra)
