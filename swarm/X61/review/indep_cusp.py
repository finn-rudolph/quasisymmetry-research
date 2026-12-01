"""Referee's independent check of X61's cusp restriction and K_4 sign (case B).

Route: the ORIGINAL system only -- E = |p|^2 + kappa^2/4 == 1 (equivalent to I == 0 at
a_F = a_G = 0) and Phat == 0 (complex, from statements/degenerate_axis.md, a_FFF = 0) -- solved
as power series at a stop s = 0 (p(0) = 0, w(0) = 4, m(0) = 0).  No moment equations, no
singular chart, no K formula.  At order j the unknown p_{j+3} enters E at order j+4 and Phat
at order j affinely: three real equations for two real unknowns.  I solve E_{j+4} = 0 and
Im Phat_j = 0 for p_{j+3}; the leftover Re Phat_j is the obstruction.  By X59 (11),
Re Phat_j = 8 (j+1) K_{j+1}.

Stop jets: p_1 = -(h^2 + i h)/(1+h^2), p_2 = Phi0 (3h + i(1-2h^2))/2 (X59 stop lemma, E = 1);
the script checks E_2 = E_3 = 0 and that the smooth S = x y' - y x' + (E+R) y has S''(0) = Phi0.

Part 1 (exact, sympy): Re Phat_0 against the lane's 8 K'(0).
Part 2 (mpmath, 50 digits): Jacobian of (K_2, K_3) in (d, g) against the lane's determinant at
  random points; then at Phi0 from K_1 = 0, fit (d, g) to K_2 = K_3 = 0 and report K_4.
Usage: swarm/sw run X61 swarm/X61/review/indep_cusp.py
"""
import json, random, sys
from pathlib import Path
import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
src = (ROOT / 'statements/degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip()
names = 'p0 p1 p2 p3 p4 q0 q1 q2 q3 q4 u m aF aG dFG dGG eta aFF aFFF'.split()
SY = {n: sp.Symbol(n) for n in names}
PHAT = sp.sympify(src, locals={**SY, 'I': sp.I})

# ---------------- Part 1: exact order 0 ----------------
def part1():
    h, F, X3, Y3 = sp.symbols('h Phi0 X3 Y3', real=True)
    p1 = -(h**2 + sp.I * h) / (1 + h**2)
    p2 = F * (3 * h + sp.I * (1 - 2 * h**2)) / 2
    p3 = X3 + sp.I * Y3
    s = sp.Symbol('s')
    pser = p1 * s + p2 * s**2 + p3 * s**3
    x = sp.re(sp.expand(pser)); y = sp.im(sp.expand(pser))
    x = sp.expand(sp.re(p1)) * s + sp.expand(sp.re(p2)) * s**2 + X3 * s**3
    y = sp.expand(sp.im(p1)) * s + sp.expand(sp.im(p2)) * s**2 + Y3 * s**3
    # w' = 2 x w, w(0) = 4  -> series to s^4
    wc = [sp.Integer(4)]
    xc = [0, sp.re(p1), sp.re(p2), X3]
    yc = [0, sp.im(p1), sp.im(p2), Y3]
    for n in range(1, 5):
        wc.append(sp.Rational(2, n) * sum(xc[i] * wc[n - 1 - i] for i in range(0, n) if i < len(xc)))
    Rc = [sum(xc[i] * xc[n - i] + yc[i] * yc[n - i] for i in range(n + 1) if i < 4 and n - i < 4) for n in range(5)]
    E = [sp.simplify(Rc[n] + wc[n] / 4) for n in range(5)]
    assert E[0] == 1 and sp.simplify(E[1]) == 0 and sp.simplify(E[2]) == 0 and sp.simplify(E[3]) == 0, E[:4]
    # S''(0) from the smooth formula S = x y' - y x' + (E + R) y with E = 1
    xs = sum(xc[i] * s**i for i in range(4)); ys = sum(yc[i] * s**i for i in range(4))
    Ssm = xs * sp.diff(ys, s) - ys * sp.diff(xs, s) + (1 + xs**2 + ys**2) * ys
    S2 = sp.simplify(sp.diff(Ssm, s, 2).subs(s, 0))
    assert sp.simplify(S2 - F) == 0, S2
    vals = {SY['p0']: 0, SY['q0']: 0, SY['p1']: p1, SY['q1']: sp.conjugate(p1),
            SY['p2']: 2 * p2, SY['q2']: sp.conjugate(2 * p2), SY['p3']: 6 * p3, SY['q3']: sp.conjugate(6 * p3),
            SY['p4']: sp.Symbol('P4'), SY['q4']: sp.Symbol('Q4'), SY['u']: sp.Rational(1, 4), SY['m']: 0,
            SY['aF']: 0, SY['aG']: 0, SY['eta']: 0, SY['aFF']: 0, SY['aFFF']: 0,
            SY['dFG']: sp.Symbol('d'), SY['dGG']: sp.Symbol('g')}
    P0 = sp.expand(PHAT.subs(vals))
    assert not P0.has(sp.Symbol('P4')) and not P0.has(sp.Symbol('d')) and not P0.has(sp.Symbol('g'))
    reP, imP = [sp.simplify(t) for t in sp.expand(P0).as_real_imag()]
    sol = sp.solve([E[4], imP], [X3, Y3], dict=True)
    assert len(sol) == 1
    re0 = sp.factor(sp.simplify(reP.subs(sol[0])))
    lane = (6 * h**4 - F**2 * (1 + h**2)**2 * (1 + 4 * h**2)) / (8 * (1 + h**2) * (1 + 3 * h**2))
    ok = sp.simplify(re0 - 8 * lane) == 0
    return dict(Re_Phat_0=str(re0), equals_8_times_lane_Kprime0=bool(ok),
                p3=str({k: sp.factor(v) for k, v in sol[0].items()}))

# ---------------- Part 2: numerical series to order 3 ----------------
class Ser:
    N = 5
    def __init__(self, c):
        c = list(c)[:Ser.N]
        self.c = c + [mp.mpc(0)] * (Ser.N - len(c))
    @staticmethod
    def lift(o):
        return o if isinstance(o, Ser) else Ser([mp.mpc(o)])
    def __add__(self, o):
        o = Ser.lift(o); return Ser([a + b for a, b in zip(self.c, o.c)])
    __radd__ = __add__
    def __neg__(self): return Ser([-a for a in self.c])
    def __sub__(self, o): return self + (-Ser.lift(o))
    def __rsub__(self, o): return Ser.lift(o) - self
    def __mul__(self, o):
        o = Ser.lift(o)
        return Ser([sum(self.c[i] * o.c[n - i] for i in range(n + 1)) for n in range(Ser.N)])
    __rmul__ = __mul__
    def __pow__(self, k):
        r = Ser([mp.mpc(1)])
        for _ in range(k): r = r * self
        return r

phat_fn = sp.lambdify([SY[n] for n in names], PHAT, modules=[{'I': mp.mpc(0, 1)}, 'mpmath'])

def build(pc, d, g, order):
    """pc: complex Taylor coeffs p_0..p_K (p_0 = 0). Returns (E coeffs, Phat coeffs up to `order`)."""
    K = len(pc) - 1
    x = [mp.re(v) for v in pc]; y = [mp.im(v) for v in pc]
    L = K + 2
    w = [mp.mpf(4)]
    for n in range(1, L):
        w.append(mp.mpf(2) / n * sum(x[i] * w[n - 1 - i] for i in range(n) if i <= K))
    u = [1 / w[0]]
    for n in range(1, L):
        u.append(-sum(w[i] * u[n - i] for i in range(1, n + 1)) / w[0])
    m = [mp.mpf(0)]
    for n in range(1, L):
        m.append(mp.mpf(2) / n * sum(u[i] * y[n - 1 - i] for i in range(n) if n - 1 - i <= K))
    R = [sum(x[i] * x[n - i] + y[i] * y[n - i] for i in range(n + 1) if i <= K and n - i <= K) for n in range(L)]
    E = [R[n] + w[n] / 4 for n in range(L)]
    # derivative series of p
    def deriv(c, k):
        out = []
        for n in range(len(c) - k):
            f = mp.mpf(1)
            for t in range(n + 1, n + k + 1): f *= t
            out.append(f * c[n + k])
        return out
    Ser.N = order + 1
    ps = [Ser(deriv(pc + [mp.mpc(0)] * 6, k)) for k in range(5)]
    qs = [Ser([mp.conj(v) for v in s.c]) for s in ps]
    args = dict(u=Ser(u), m=Ser(m), aF=0, aG=0, dFG=d, dGG=g, eta=0, aFF=0, aFFF=0)
    for k in range(5): args['p%d' % k] = ps[k]; args['q%d' % k] = qs[k]
    P = phat_fn(*[args[n] for n in names])
    return E, P.c

def solve_series(h, F, d, g, order):
    """Determine p_3..p_{order+3}; return Re Phat_j for j = 0..order."""
    p1 = -(h**2 + 1j * h) / (1 + h**2)
    p2 = F * (3 * h + 1j * (1 - 2 * h**2)) / 2
    pc = [mp.mpc(0), mp.mpc(p1), mp.mpc(p2)]
    res = []
    for j in range(order + 1):
        def eqs(Z):
            E, P = build(pc + [Z], d, g, j)
            return mp.matrix([E[j + 4], mp.im(P[j])]), mp.re(P[j])
        base, _ = eqs(mp.mpc(0))
        c1, _ = eqs(mp.mpc(1)); c2, _ = eqs(mp.mpc(0, 1))
        M = mp.matrix([[c1[0] - base[0], c2[0] - base[0]], [c1[1] - base[1], c2[1] - base[1]]])
        XY = mp.lu_solve(M, -base)
        Z = mp.mpc(XY[0], XY[1])
        chk, re = eqs(Z)
        scale = max(1, max(abs(M[i, k]) for i in range(2) for k in range(2)), abs(base[0]), abs(base[1]))
        assert max(abs(chk[0]), abs(chk[1])) < scale * mp.mpf(10) ** (-mp.mp.dps + 15), (chk, scale)
        pc.append(Z); res.append(re)
    return res

def lane_det(h, F):
    return F * h**2 * (240 * h**4 + 57 * h**2 + 5) / (1536 * (8 * h**2 + 1) * (15 * h**2 + 1))

def part2():
    mp.mp.dps = 60
    out = {}
    # affinity in (d, g) and the Jacobian, at random points (not on K_1 = 0)
    rnd = random.Random(7)
    rows = []
    for _ in range(4):
        h = mp.mpf(rnd.uniform(-3, 3)); F = mp.mpf(rnd.uniform(-2, 2))
        def K23(d, g):
            r = solve_series(h, F, mp.mpf(d), mp.mpf(g), 2)
            return r[1] / 16, r[2] / 24
        k00 = K23(0, 0); k10 = K23(1, 0); k01 = K23(0, 1); k11 = K23(2, -3)
        J = [[k10[0] - k00[0], k01[0] - k00[0]], [k10[1] - k00[1], k01[1] - k00[1]]]
        aff = max(abs(k11[i] - (k00[i] + 2 * J[i][0] - 3 * J[i][1])) for i in range(2))
        det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        rows.append(dict(h=mp.nstr(h, 8), Phi0=mp.nstr(F, 8), affine_err=mp.nstr(aff, 3),
                         det_rel_err=mp.nstr(abs(det / lane_det(h, F) - 1), 3)))
    out['jacobian_checks'] = rows
    # K_4 after K_1 = K_2 = K_3 = 0
    def k4(h, sgnF):
        F = sgnF * mp.sqrt(6 * h**4 / ((1 + h**2)**2 * (1 + 4 * h**2)))
        r0 = solve_series(h, F, 0, 0, 0)[0]
        def K23(d, g):
            r = solve_series(h, F, d, g, 2)
            return mp.matrix([r[1] / 16, r[2] / 24])
        b = K23(mp.mpf(0), mp.mpf(0))
        J = mp.matrix(2, 2)
        c1 = K23(mp.mpf(1), mp.mpf(0)) - b; c2 = K23(mp.mpf(0), mp.mpf(1)) - b
        J[0, 0], J[1, 0], J[0, 1], J[1, 1] = c1[0], c1[1], c2[0], c2[1]
        dg = mp.lu_solve(J, -b)
        r = solve_series(h, F, dg[0], dg[1], 3)
        return dict(K1=r[0] / 8, K1_before_fit=r0 / 8, d=dg[0], g=dg[1], K2=r[1] / 16, K3=r[2] / 24, K4=r[3] / 32)
    ex = k4(mp.mpf(1), 1)
    out['example_h1'] = {k: mp.nstr(v, 16) for k, v in ex.items()}
    signs = []
    hs = [mp.mpf(10) ** (mp.mpf(e) / 4) for e in range(-12, 13)]
    for h in hs:
        for sh in (1, -1):
            for sF in (1, -1):
                r = k4(sh * h, sF)
                signs.append((float(sh * h), sF, float(r['K4']), float(max(abs(r['K1']), abs(r['K2']), abs(r['K3'])))))
    agree = sum(1 for hh, sF, K4, _ in signs if mp.sign(K4) == -mp.sign(hh * sF))
    out['K4_sign_sample'] = dict(points=len(signs), agree_with_minus_sign_hPhi=agree,
                                 min_abs_K4=min(abs(t[2]) for t in signs),
                                 max_fit_residual=max(t[3] for t in signs),
                                 table=[(round(t[0], 5), t[1], '%.4e' % t[2]) for t in signs if t[1] == 1 and t[0] > 0])
    return out

if __name__ == '__main__':
    r1 = part1()
    print(json.dumps(r1, indent=1), flush=True)
    r2 = part2()
    print(json.dumps(r2, indent=1, default=str), flush=True)
