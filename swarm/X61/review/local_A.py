"""Referee's local test for case A (a_G = d_FG = 0, I = 0), at a symmetry section.

Gauge w = 1, m = x = A = 0 at s = 0. Unknowns: y0, x'(0) (fixes S0 = y0 (2 y0^2 + 1/4 - x'(0))),
a = a_F, g = d_GG, c = J.  The reduced flow (E' = w a m, J = c) is integrated as a power series
in mpmath; Phat (statements/degenerate_axis.md, a_FFF = 0) is evaluated on the series.  Im Phat
must vanish identically (validates the reduced flow), the odd coefficients of Re Phat vanish by
the reversal, coefficient 0 fixes a_FFF.  The even coefficients 2..10 are five equations in five
unknowns; 12, 14, 16 are held out.

Starts: the lane's five best local fits (runs/local_A_0.jsonl), refined by Newton at 50 digits.
Usage: swarm/sw run X61 swarm/X61/review/local_A.py
"""
import json, sys, time
from pathlib import Path
import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
src = (ROOT / 'statements/degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip()
names = 'p0 p1 p2 p3 p4 q0 q1 q2 q3 q4 u m aF aG dFG dGG eta aFF aFFF'.split()
SY = {n: sp.Symbol(n) for n in names}
PHAT = sp.sympify(src, locals={**SY, 'I': sp.I})
phat_fn = sp.lambdify([SY[n] for n in names], PHAT, modules=[{'I': mp.mpc(0, 1)}, 'mpmath'])

N = 22  # series length for the state; Phat known to order N-5

class Ser:
    def __init__(self, c, n=None):
        n = n or N
        c = list(c)[:n]
        self.c = c + [mp.mpf(0)] * (n - len(c))
    @staticmethod
    def lift(o, n):
        return o if isinstance(o, Ser) else Ser([o], n)
    def __add__(self, o):
        o = Ser.lift(o, len(self.c)); return Ser([a + b for a, b in zip(self.c, o.c)], len(self.c))
    __radd__ = __add__
    def __neg__(self): return Ser([-a for a in self.c], len(self.c))
    def __sub__(self, o): return self + (-Ser.lift(o, len(self.c)))
    def __rsub__(self, o): return Ser.lift(o, len(self.c)) - self
    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser([a * o for a in self.c], len(self.c))
        n = len(self.c)
        return Ser([mp.fsum(self.c[i] * o.c[k - i] for i in range(k + 1)) for k in range(n)], n)
    __rmul__ = __mul__
    def __pow__(self, k):
        r = Ser([1], len(self.c))
        for _ in range(k): r = r * self
        return r
    def inv(self):
        n = len(self.c); r = [1 / self.c[0]]
        for k in range(1, n):
            r.append(-mp.fsum(self.c[i] * r[k - i] for i in range(1, k + 1)) / self.c[0])
        return Ser(r, n)
    def __truediv__(self, o):
        if not isinstance(o, Ser): return self * (1 / o)
        return self * o.inv()
    def deriv(self):
        return Ser([(k + 1) * self.c[k + 1] for k in range(len(self.c) - 1)] + [0], len(self.c))
    def conj(self):
        return Ser([mp.conj(a) for a in self.c], len(self.c))

def field(z, a, d, g, c):
    w, m, x, y, S, A = z
    u = w.inv(); R = x * x + y * y; iR = R.inv()
    lam = w * m * iR * (a / 2)
    rot = (S - w * y * mp.mpf(0.5)) * iR - y * 2
    dx = lam * x - rot * y - w * mp.mpf(0.25)
    dy = lam * y + rot * x
    q = m * m + u * u
    src = (q * (-g / 2) + c) - m * d + m * (dy + x * y * 2) * (3 * a)
    dA = w * src - (dx * 3 + (x * x - y * y * 11) * mp.mpf(0.5)) * a
    return [w * x * 2, u * y * 2, dx, dy, A, dA]

def taylor_state(z0, a, d, g, c):
    z = [Ser([v]) for v in z0]
    for n in range(N - 1):
        f = field(z, a, d, g, c)
        for i in range(6):
            z[i].c[n + 1] = f[i].c[n] / (n + 1)
    return z

def phat_series(z0, a, d, g, c):
    z = taylor_state(z0, a, d, g, c)
    w, m, x, y, S, A = z
    p = x + y * mp.mpc(0, 1)
    ps = [p]
    for k in range(4): ps.append(ps[-1].deriv())
    M = N - 5
    cut = lambda s: Ser(s.c[:M], M)
    args = dict(u=cut(w.inv()), m=cut(m), aF=a, aG=0, dFG=d, dGG=g, eta=0, aFF=0, aFFF=0)
    for k in range(5):
        args['p%d' % k] = cut(ps[k]); args['q%d' % k] = cut(ps[k].conj())
    P = phat_fn(*[args[n] for n in names])
    return P.c

def coeffs(v):
    y0, xp, a, g, c = v
    S0 = y0 * (2 * y0**2 + mp.mpf(1) / 4 - xp)
    return phat_series([mp.mpf(1), 0, 0, y0, S0, 0], a, 0, g, c)

EQ = [2, 4, 6, 8, 10]; HELD = [12, 14, 16]

SCALE = [mp.mpf(1)]

def resid(v):
    P = coeffs(v)
    return mp.matrix([mp.re(P[k]) * SCALE[0]**k for k in EQ]), P

def newton(v, it=30):
    v = mp.matrix(v)
    for _ in range(it):
        r, P = resid(v)
        if mp.norm(r) < mp.mpf(10) ** (-mp.mp.dps + 8): break
        J = mp.matrix(5, 5); eps = mp.mpf(10) ** (-mp.mp.dps // 2)
        for j in range(5):
            vv = v.copy(); vv[j] += eps
            J[:, j] = (resid(vv)[0] - r) / eps
        step = mp.lu_solve(J, -r)
        lam = mp.mpf(1)
        for _ in range(30):
            if mp.norm(resid(v + lam * step)[0]) < mp.norm(r): break
            lam /= 2
        v = v + lam * step
    r, P = resid(v)
    return v, r, P, J

if __name__ == '__main__':
    mp.mp.dps = 50
    rows = [json.loads(l) for l in open(ROOT / 'swarm/X61/lane/runs/local_A_0.jsonl')]
    rows = sorted([r for r in rows if 'first_unit' in r], key=lambda r: r['first_unit'])
    pick = [int(t) for t in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(5)
    for r in [rows[i] for i in pick]:
        SCALE[0] = mp.mpf(r['scale'])
        t = time.time()
        yv, qv, Av, av, dv, gv, cv = r['v']
        v0 = [mp.mpf(yv), mp.mpf(qv), mp.mpf(av), mp.mpf(gv), mp.mpf(cv)]
        v, res, P, J = newton(v0)
        sv = mp.svd_r(J, compute_uv=False)
        rec = dict(scale=r['scale'], start=[round(t_, 6) for t_ in r['v']], lane_first_unit=r['first_unit'],
                   root=[mp.nstr(t_, 12) for t_ in v], eq_residual_scaled=mp.nstr(mp.norm(res), 3),
                   jac_singular_values=[mp.nstr(s, 3) for s in sv],
                   max_im_coeff=mp.nstr(max(abs(mp.im(t_)) for t_ in P), 3),
                   max_odd_re_coeff=mp.nstr(max(abs(mp.re(P[k])) for k in range(1, len(P), 2)), 3),
                   aFFF=mp.nstr(-mp.re(P[0]) / 4, 12),
                   held={k: mp.nstr(mp.re(P[k]), 6) for k in HELD},
                   eq_coeffs={k: mp.nstr(mp.re(P[k]), 3) for k in EQ},
                   seconds=round(time.time() - t, 1))
        print(json.dumps(rec), flush=True)
