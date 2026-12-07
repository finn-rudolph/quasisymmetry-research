"""Referee check of M151 Result C, independent of the lane's c3_vs_q2.py.
- C3 read from the git-tracked swarm/M150/attach/source_rows/C3.txt, evaluated with my own exact Gaussian-rational
  arithmetic (no sympy); integer literals become Fractions, so '23/2' is exact.
- Q2 transcribed by me from swarm/M23/theorem.md Theorem 2 (l.75-80).
- Frame dictionary derived by hand (REVIEW.md): M23 Lemma 1(i) normal Hessian G=[[-P,-T],[-T,P]] in (n,b);
  complex form Gv = Gamma conj(v) with Gamma = -(P+iT) e^{2 i alpha}; the normal Hessian of chi_2 = Re(Q zbar^2) is
  v -> 2 Q conj(v); so Q = -(P+iT)/2 e^{2 i alpha}, alpha' = tau.  K = kappa e^{i alpha}; g from its DEFINITION
  g = K' + 2 conj(K) Q with K' = (kappa' + i kappa tau) e^{i alpha}.  A general Bishop angle alpha is used
  (e^{i alpha} = (3+4i)/5), not alpha = 0.
- Constants: NOT taken from the lane. hF = -nu^2 is checked from level 2 (g' = hF K - 2 conj(g) Q along the Riccati
  equation). hFF, omF, omG and the factor c in C3 = c kappa^2 Q2 are SOLVED for from random points (C3 is affine in
  them), then the identity is tested at fresh random points, and the solved values are compared with the lane's
  dictionary.
"""
import re, random
from fractions import Fraction as F

class G:
    __slots__ = ('r', 'i')
    def __init__(s, r, i=0):
        s.r = F(r); s.i = F(i)
        assert not isinstance(r, float) and not isinstance(i, float)
    @staticmethod
    def c(o): return o if isinstance(o, G) else G(o)
    def __add__(s, o): o = G.c(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __neg__(s): return G(-s.r, -s.i)
    def __sub__(s, o): return s + (-G.c(o))
    def __rsub__(s, o): return G.c(o) - s
    def __mul__(s, o): o = G.c(o); return G(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__
    def conj(s): return G(s.r, -s.i)
    def __truediv__(s, o):
        o = G.c(o); n = o.r * o.r + o.i * o.i
        return s * G(o.r / n, -o.i / n)
    def __rtruediv__(s, o): return G.c(o) / s
    def __pow__(s, e):
        assert isinstance(e, int) and e >= 0
        r = G(1)
        for _ in range(e): r = r * s
        return r
    def __eq__(s, o): o = G.c(o); return s.r == o.r and s.i == o.i
    def __repr__(s): return '(%s + %s i)' % (s.r, s.i)

I = G(0, 1)
src = open('/home/d92/Code/mhd/swarm/M150/attach/source_rows/C3.txt').read().strip()
expr = re.sub(r'(?<![A-Za-z0-9_])(\d+)', r'F(\1)', src.replace('^', '**'))
expr = re.sub(r'\*\*F\((\d+)\)', r'**\1', expr)          # exponents stay Python ints
C3code = compile(expr, 'C3', 'eval')

def rnd(rng): return F(rng.randint(-40, 40), rng.randint(1, 13))

def point(rng, b20, b11, b02, nu, ea=G(F(3, 5), F(4, 5))):
    kap = F(rng.randint(1, 30), rng.randint(1, 9))
    w, P, P1, P2, T, T1, T2 = [rnd(rng) for _ in range(7)]
    tau = T - nu / kap**2
    tau1 = T1 + 2 * nu * w / kap**2
    sig = (w - P) / nu
    A0 = -(P + I * T) / 2; A1 = -(P1 + I * T1) / 2; A2 = -(P2 + I * T2) / 2
    e2 = ea * ea
    K = kap * ea
    Q0 = A0 * e2
    Q1 = (A1 + 2 * I * tau * A0) * e2
    Q2b = (A2 + 2 * I * tau1 * A0 + 4 * I * tau * A1 - 4 * tau * tau * A0) * e2
    Kp = (w * kap + I * kap * tau) * ea
    g = Kp + 2 * K.conj() * Q0
    assert g == nu * (kap * sig - I / kap) * ea          # the lane's closed form
    # M23 Theorem 2, my transcription
    a2 = 1 / kap**2; a4 = a2 * a2; k2 = kap**2
    Th = (P**2 + T**2) / 2; Th1 = P * P1 + T * T1; Th2 = P * P2 + P1**2 + T * T2 + T1**2
    q2 = (F(8, 3) * Th2 + F(4, 3) * w * (Th1 + 2 * P * Th) - F(20, 3) * P * Th1 - F(8, 3) * P**2 * Th
          + (F(16, 3) * nu**2 * a4 + F(4, 3) * nu**2 - 8 * nu * a2 * T) * Th + F(4, 3) * nu * a2 * (P1 * T - P * T1)
          - 4 * nu * T + F(2, 3) * k2 * (P1 - 2 * P**2 + w * P + w**2) - F(1, 3) * nu**2 * k2 + F(2, 3) * nu**2 * a2
          + b20 * (-F(4, 3) * nu**2 * a2 + F(2, 3) * nu**2 * k2 - F(4, 3) * k2 * (w - P)**2 + F(16, 3) * nu * T)
          + b02 * (F(2, 3) * nu**2 * a2 - F(4, 3) * nu**2 * k2 + F(2, 3) * k2 * (w - P)**2 - F(8, 3) * nu * T)
          + b11 * (-4 * nu * a2 * P - 4 * (w - P) * T - 2 * nu * k2 * (w - P)))
    env = dict(F=F, I=I, K0=K, Kb0=K.conj(), g0=g, gb0=g.conj(), Q0=Q0, Q1=Q1, Q2=Q2b,
               Qb0=Q0.conj(), Qb1=Q1.conj(), Qb2=Q2b.conj())
    return env, kap, q2, dict(kap=kap, w=w, tau=tau, sig=sig, K=K, Kp=Kp, g=g, Q0=Q0, ea=ea)

def C3(env, hF, hFF, omF, omG):
    e = dict(env); e.update(hF=G(hF), hFF=G(hFF), omF=G(omF), omG=G(omG))
    return eval(C3code, {'__builtins__': {}}, e)

def solve(Mrows, rhs):   # exact Gaussian elimination, square system
    n = len(rhs); A = [list(r) + [b] for r, b in zip(Mrows, rhs)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]

rng = random.Random(20261207)
ok_all = True
for trial in range(4):
    nu = F(rng.choice([-1, 1]) * rng.randint(1, 9), rng.randint(1, 7))
    b20, b11, b02 = rnd(rng), rnd(rng), rnd(rng)
    hF = -nu**2
    # level-2 check of hF: g' = hF K - 2 conj(g) Q along the Riccati equation (sigma' from M23's Riccati, eta = 1)
    env, kap, q2, d = point(rng, b20, b11, b02, nu)
    sig1 = -nu * (1 + d['sig']**2 + 1 / kap**4) - 2 * d['tau'] / kap**2
    kap1 = d['w'] * kap
    ea = d['ea']
    gp = nu * (kap1 * d['sig'] + kap * sig1 + I * kap1 / kap**2) * ea + I * d['tau'] * d['g']
    lev2 = (gp == hF * d['K'] - 2 * d['g'].conj() * d['Q0'])
    # unknowns x = (c, hFF, omF, omG): C3 is affine in (hFF, omF, omG) at fixed hF;  C3 - c kap^2 q2 = 0
    rows, rhs = [], []
    for _ in range(4):
        env, kap, q2, d = point(rng, b20, b11, b02, nu)
        base = C3(env, hF, 0, 0, 0)
        cols = [G(-(kap**2) * q2)] + [C3(env, hF, *[1 if j == i else 0 for j in range(3)]) - base for i in range(3)]
        assert all(c.i == 0 for c in cols) and base.i == 0
        rows.append([c.r for c in cols]); rhs.append(-base.r)
    c, hFF, omF, omG = solve(rows, rhs)
    B20, B2c, B2s = (b20 + b02) / 2, (b20 - b02) / 2, b11 / 2
    lane = (F(3, 2), -nu**2 * (F(9, 2) + 3 * B2c - B20), 3 + B20 + 3 * B2c, -3 * B2s / nu)
    # fresh points
    fresh = []
    for _ in range(12):
        env, kap, q2, d = point(rng, b20, b11, b02, nu, ea=G(F(5, 13), F(-12, 13)) if _ % 2 else G(F(3, 5), F(4, 5)))
        v = C3(env, hF, hFF, omF, omG)
        fresh.append(v.i == 0 and v.r == c * kap**2 * q2)
    ok = lev2 and all(fresh) and (c, hFF, omF, omG) == lane
    ok_all &= ok
    print('trial %d: nu=%s b=(%s,%s,%s)  level-2 hF=-nu^2: %s  solved (c,hFF,omF,omG) = lane dictionary: %s  '
          'identity at 12 fresh points (two Bishop angles): %s' % (trial, nu, b20, b11, b02, lev2,
          (c, hFF, omF, omG) == lane, all(fresh)))
print('ALL OK' if ok_all else 'FAILURE')
