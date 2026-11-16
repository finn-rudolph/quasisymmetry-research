"""Fuchsian analysis at the axis crossing (see fx1_fuchs.py), SYMBOLIC in the axis parameters (h0, g0) and in the
induction index j; the higher background coefficients a_2, a_3, ... are symbolic too (option) or random rationals.

All coefficients live in R = Q[j, h0, g0, a2, ..., a_{NA}].  Background: m = 1 + p X, p = -1 + i (h0 - g0/2),
a = a1 X + a2 X^2 + ..., a1 = g0/2 - 2 h0.  Output: the lowest X-coefficients of the five linearised equations as linear
forms in (sig_r, Re n_r, Im n_r), with factorisations."""
import sys, pickle, time, random, argparse
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpq, Ordering
ap = argparse.ArgumentParser()
ap.add_argument('--K', type=int, default=3)        # X-orders kept in the background jets (0..K)
ap.add_argument('--C', type=int, default=2)        # subleading perturbation coefficients kept
ap.add_argument('--NA', type=int, default=0)       # a_2 .. a_NA symbolic (0: all numeric random)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--tag', default='fx2')
A = ap.parse_args()
K, C = A.K, A.C
T = K + 4
random.seed(A.seed)
rn = ['j', 'h0', 'g0'] + ['a%d' % i for i in range(2, A.NA + 1)]
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
G = dict(zip(rn, R.gens()))
jv, h0, g0 = G['j'], G['h0'], G['g0']
zero = R.from_dict({}); one = R.from_dict({tuple([0] * len(rn)): 1})
half = fmpq(1, 2)

def smul(a, b, n=T):
    out = [zero] * (n + 1)
    for i, x in enumerate(a):
        if i > n or x.is_zero():
            continue
        for q, y in enumerate(b):
            if i + q > n:
                break
            if not y.is_zero():
                out[i + q] = out[i + q] + x * y
    return out
def sadd(a, b, sb=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else zero) + (b[i] if i < len(b) else zero) * sb for i in range(n)]
def sscale(a, c):
    return [x * c for x in a]
def sder(a):
    return [a[i] * i for i in range(1, len(a))] + [zero]
def sinv1(a, n=T):
    """1/a for a[0] = 1"""
    assert a[0] == one
    b = [one]
    for m in range(1, n + 1):
        s = zero
        for q in range(1, m + 1):
            if q < len(a):
                s = s + a[q] * b[m - q]
        b.append(-s)
    return b
ONE = [one] + [zero] * T
ZERO = [zero] * (T + 1)
def cmul(P, Q):
    return (sadd(smul(P[0], Q[0]), smul(P[1], Q[1]), -1), sadd(smul(P[0], Q[1]), smul(P[1], Q[0])))
def cinv(P):
    d = sinv1(sadd(smul(P[0], P[0]), smul(P[1], P[1])))
    return (smul(P[0], d), sscale(smul(P[1], d), -1))
a1 = g0 * half - h0 * 2
pim = h0 - g0 * half
a = [zero, a1]
for i in range(2, T + 1):
    a.append(G['a%d' % i] if i <= A.NA else one * fmpq(random.randint(-9, 9), random.randint(1, 5)))
ms = ([one, -one] + [zero] * (T - 1), [zero, pim] + [zero] * (T - 1))
mu = (ONE, sscale(a, -1))
lam_a = cmul((ZERO, sscale(sder(a), -1)), cinv(mu))
minv = cinv(ms)
pi = cmul((sder(ms[0]), sder(ms[1])), minv)
k = sadd(lam_a[0], pi[0], -1); h = sadd(lam_a[1], pi[1], -1)
ia2 = sinv1(sadd(ONE, smul(a, a)))
num = sadd(sadd(sscale(sder(smul(k, a)), 2), sscale(smul(k, h), 4)), sscale(smul(sadd(smul(k, k), smul(h, h)), a), -4))
g = smul(num, ia2)
assert k[0] == one and h[0] == h0 and g[0] == g0, (k[0], h[0], g[0])
bg = {'k': k, 'h': h, 'a': a, 'g': g}
J = {}
for b in 'khag':
    cur = bg[b]
    for i in range(5):
        J['%s%d' % (b, i)] = cur[:K + 1]
        cur = sder(cur)
# big ring with X for the composition
bn = ['X'] + rn
B = fmpq_mpoly_ctx.get(bn, Ordering.degrevlex)
BG = dict(zip(bn, B.gens()))
def lift(c):
    return c.compose(*[BG[n] for n in rn], ctx=B)
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
EQ = {nm: ctx.from_dict(d['polys'][nm]) for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im')}
imgs = []
for v in names:
    if v == 'I':
        imgs.append(B.from_dict({}))
    else:
        acc = B.from_dict({})
        for t, c in enumerate(J[v]):
            if not c.is_zero():
                acc = acc + lift(c) * BG['X'] ** t
        imgs.append(acc)
def eval_series(f, n=K):
    """coefficients 0..n in X of f(background jets): list of elements of R"""
    v = f.compose(*imgs, ctx=B)
    out = [dict() for _ in range(n + 1)]
    for mon, co in v.to_dict().items():
        if mon[0] <= n:
            out[mon[0]][mon[1:]] = co
    return [R.from_dict(dd) for dd in out]
t0 = time.time()
for nm, f in EQ.items():
    v = eval_series(f, 2)
    print('  background check %-7s: X^0..X^2 coefficients zero: %s' % (nm, [c.is_zero() for c in v]), flush=True)
print('(%.1fs)' % (time.time() - t0), flush=True)

# linear forms {unknown index: element of R}; j-series
def ladd(P, Q, sb=1):
    out = dict(P)
    for kx, v in Q.items():
        out[kx] = out.get(kx, zero) + v * sb
    return {kx: v for kx, v in out.items() if not v.is_zero()}
def lscale(P, c):
    out = {}
    for kx, v in P.items():
        w = v * c
        if not w.is_zero():
            out[kx] = w
    return out
class JS:
    def __init__(self, e, L):
        self.e = e; self.L = L
    def mulser(self, b):
        out = []
        for r in range(C + 1):
            acc = {}
            for t in range(r + 1):
                if t < len(b) and not b[t].is_zero():
                    acc = ladd(acc, lscale(self.L[r - t], b[t]))
            out.append(acc)
        return JS(self.e, out)
    def der(self):
        return JS(self.e - 1, [lscale(self.L[r], jv + (self.e + r)) for r in range(C + 1)])
    def shift_to(self, e):
        dlt = self.e - e
        assert dlt >= 0
        return JS(e, ([{}] * dlt + self.L)[:C + 1])
def jadd(P, Q, sb=1):
    e = min(P.e, Q.e)
    P2, Q2 = P.shift_to(e), Q.shift_to(e)
    return JS(e, [ladd(P2.L[r], Q2.L[r], sb) for r in range(C + 1)])
Nre = JS(2, [{3 * r + 1: one} for r in range(C + 1)])
Nim = JS(2, [{3 * r + 2: one} for r in range(C + 1)])
sig = JS(0, [{3 * r: one} for r in range(C + 1)])
Qre = jadd(Nre.mulser(minv[0]), Nim.mulser(minv[1]), -1)
Qim = jadd(Nre.mulser(minv[1]), Nim.mulser(minv[0]))
dk = Qre.der().mulser([-one]); dh = Qim.der().mulser([-one])
t1 = dk.mulser(a).der().mulser([one * 2])
t2 = jadd(dk.mulser(sscale(h, 4)), dh.mulser(sscale(k, 4)))
t3 = jadd(dk.mulser(sscale(smul(k, a), -8)), dh.mulser(sscale(smul(h, a), -8)))
t4 = sig.mulser(sscale(k, -4))
dg = jadd(jadd(jadd(t1, t2), t3), t4).mulser(ia2)
pert = {'k': dk, 'h': dh, 'g': dg}
PJ = {}
for b in 'khg':
    cur = pert[b]
    for i in range(5):
        PJ['%s%d' % (b, i)] = cur
        cur = cur.der()
def uname(ix):
    return ('sig%d' if ix % 3 == 0 else ('nr%d' if ix % 3 == 1 else 'ni%d')) % (ix // 3)
def show(c):
    cc, fs = c.factor()
    return str(cc) + '*' + '*'.join(('(%s)' % q if e == 1 else '(%s)^%d' % (q, e)) for q, e in fs) if fs else str(cc)
res = {}
for nm, f in EQ.items():
    tot = None
    for v in names:
        if v[0] not in 'khg':
            continue
        df = f.derivative(names.index(v))
        if df.is_zero():
            continue
        cl = eval_series(df, K)
        term = PJ[v].mulser(cl)
        tot = term if tot is None else jadd(tot, term)
    res[nm] = tot
    print('%s: leading exponent j%+d  (%.1fs)' % (nm, tot.e, time.time() - t0), flush=True)
    for r in range(C + 1):
        L = tot.L[r]
        print('   X^(j%+d):' % (tot.e + r))
        for ix, v in sorted(L.items()):
            sv = show(v)
            print('        %-5s * %s' % (uname(ix), sv if len(sv) < 600 else '[%d terms]' % len(v)))
pickle.dump({'rn': rn, 'K': K, 'C': C, 'res': {nm: (q.e, [{ix: v.to_dict() for ix, v in L.items()} for L in q.L]) for nm, q in res.items()}},
            open('swarm/M27/runs/%s_K%d_C%d_NA%d.pkl' % (A.tag, K, C, A.NA), 'wb'))
print('done (%.1fs)' % (time.time() - t0))
