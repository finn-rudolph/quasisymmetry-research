"""Fuchsian analysis of M25's line system (L13) at an axis-type point x0 (a(x0) = 0) where g has a ZERO of order M.

Adapted from swarm/M27/fx2_fuchs_sym.py (which treats g(x0) != 0).  Background = the symmetric family with the same
function a(x):  m_s = 1 + p X (Re p = -1, i.e. k(x0) = 1), s = 0, a = a1 X + a2 X^2 + ...; then h0 = -a1 - Im p and
g0 = 2 a1 + 4 h0.  The coefficient g_{i-1} of the background is  -2 i a_i + (polynomial in h0, a_1..a_{i-1}),
so "g vanishes to order M at x0" fixes a_1, ..., a_M as polynomials in h0, and g_M != 0 is a condition on a_{M+1}.

Ring: Q[j, h0, a_{M+1}, ..., a_NA]  (a_i for i > NA: random rationals).
Perturbation: m = m_s + N, N = sum_r (nr_r + i ni_r) X^(j+2+r); s = sum_r sig_r X^(j+r), r = 0..C.
Output: for each of the five equations of (L13), the coefficients of X^(j+e+r) of its linearisation at the symmetric
background, as linear forms in (sig_r, nr_r, ni_r), factorised.  Pickle in swarm/M34/runs/.
"""
import sys, pickle, time, random, argparse
from flint import fmpq_mpoly_ctx, fmpq, Ordering
ap = argparse.ArgumentParser()
ap.add_argument('--M', type=int, default=1)        # order of the zero of g at x0 (0: g0 != 0, variable a1)
ap.add_argument('--K', type=int, default=5)        # X-orders kept in the background jets (0..K)
ap.add_argument('--C', type=int, default=5)        # subleading perturbation coefficients kept
ap.add_argument('--NA', type=int, default=3)       # a_{M+1} .. a_NA symbolic, higher ones random rationals
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--tag', default='f0')
ap.add_argument('--h0', default=None)              # fix h0 to a rational (e.g. 0), default symbolic
ap.add_argument('--quiet', type=int, default=0)
ap.add_argument('--eqs', default='R1_im,T11_re,T11_im,D11_re,D11_im')
A = ap.parse_args()
M, K, C = A.M, A.K, A.C
assert K >= C
T = K + 4
random.seed(A.seed)
rn = ['j', 'h0'] + ['a%d' % i for i in range(M + 1, A.NA + 1)]
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
G = dict(zip(rn, R.gens()))
jv = G['j']
zero = R.from_dict({}); one = R.from_dict({tuple([0] * len(rn)): 1})
if A.h0 is None:
    h0 = G['h0']
else:
    num, _, den = A.h0.partition('/')
    h0 = one * fmpq(int(num), int(den or 1))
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

def background(a):
    """(k, h, g, minv, ia2) series for the symmetric data (m_s = 1 + pX, a, s = 0); Im p = -a1 - h0."""
    pim = -a[1] - h0
    ms = ([one, -one] + [zero] * (T - 1), [zero, pim] + [zero] * (T - 1))
    mu = (ONE, sscale(a, -1))
    lam_a = cmul((ZERO, sscale(sder(a), -1)), cinv(mu))
    minv = cinv(ms)
    pi = cmul((sder(ms[0]), sder(ms[1])), minv)
    k = sadd(lam_a[0], pi[0], -1); h = sadd(lam_a[1], pi[1], -1)
    ia2 = sinv1(sadd(ONE, smul(a, a)))
    num = sadd(sadd(sscale(sder(smul(k, a)), 2), sscale(smul(k, h), 4)), sscale(smul(sadd(smul(k, k), smul(h, h)), a), -4))
    g = smul(num, ia2)
    return k, h, g, minv, ia2

# the coefficients a_1..a_M from g_0 = ... = g_{M-1} = 0 (g_{i-1} is affine in a_i with coefficient -2i)
a = [zero] + [zero] * T
for i in range(1, T + 1):
    if i <= M:
        a[i] = zero
        rest = background(a)[2][i - 1]           # value with a_i = 0
        a[i] = one
        cf = background(a)[2][i - 1] - rest      # coefficient of a_i (a rational constant)
        cfd = cf.to_dict()
        assert len(cfd) == 1 and all(e == 0 for e in list(cfd.keys())[0]), cf
        a[i] = rest * (fmpq(-1) / list(cfd.values())[0])
        assert background(a)[2][i - 1].is_zero()
    elif i <= A.NA:
        a[i] = G['a%d' % i]
    else:
        a[i] = one * fmpq(random.randint(-9, 9), random.randint(1, 5))
k, h, g, minv, ia2 = background(a)
assert k[0] == one and h[0] == h0
for i in range(M):
    assert g[i].is_zero()
def show(c):
    if c.is_zero():
        return '0'
    cc, fs = c.factor()
    return str(cc) + '*' + '*'.join(('(%s)' % q if e == 1 else '(%s)^%d' % (q, e)) for q, e in fs) if fs else str(cc)
print('M = %d;  a_1..a_M = %s' % (M, [show(a[i]) for i in range(1, M + 1)]))
print('g_M = %s ;  k_1 = %s ; h_1 = %s' % (show(g[M]), show(k[1]), show(h[1])))
bg = {'k': k, 'h': h, 'a': a, 'g': g}
J = {}
for b in 'khag':
    cur = bg[b]
    for i in range(5):
        J['%s%d' % (b, i)] = cur[:K + 1]
        cur = sder(cur)
bn = ['X'] + rn
B = fmpq_mpoly_ctx.get(bn, Ordering.degrevlex)
BG = dict(zip(bn, B.gens()))
def lift(c):
    return c.compose(*[BG[n] for n in rn], ctx=B)
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
EQ = {nm: ctx.from_dict(d['polys'][nm]) for nm in A.eqs.split(',')}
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
def eval_series_compose(f, n=K):
    v = f.compose(*imgs, ctx=B)
    out = [dict() for _ in range(n + 1)]
    for mon, co in v.to_dict().items():
        if mon[0] <= n:
            out[mon[0]][mon[1:]] = co
    return [R.from_dict(dd) for dd in out]
_pw = {}
def _pow(v, e, n):
    key = (v, e)
    if key not in _pw:
        if e == 1:
            _pw[key] = list(J[v][:n + 1])
        else:
            _pw[key] = smul(_pow(v, e - 1, n), J[v][:n + 1], n)
    return _pw[key]
def eval_series(f, n=K):
    """coefficients X^0..X^n of f(background jets), truncated series arithmetic (same result as eval_series_compose)"""
    assert n <= K
    out = [zero] * (n + 1)
    for mon, co in f.to_dict().items():
        cur = None
        dead = False
        for v, e in zip(names, mon):
            if not e:
                continue
            if v == 'I':
                dead = True; break
            pv = _pow(v, e, K)
            cur = pv if cur is None else smul(cur, pv, K)
            if all(x.is_zero() for x in cur[:n + 1]):
                dead = True; break
        if dead:
            continue
        if cur is None:
            cur = [one] + [zero] * K
        for t in range(n + 1):
            if not cur[t].is_zero():
                out[t] = out[t] + cur[t] * co
    return out
t0 = time.time()
for nm, f in EQ.items():
    v = eval_series(f, min(K, 3))
    print('  background check %-7s: X^0..X^%d coefficients zero: %s' % (nm, min(K, 3), [c.is_zero() for c in v]), flush=True)
print('(%.1fs)' % (time.time() - t0), flush=True)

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
    print('%s: nominal leading exponent j%+d  (%.1fs)' % (nm, tot.e, time.time() - t0), flush=True)
    if not A.quiet:
        for r in range(C + 1):
            L = tot.L[r]
            print('   X^(j%+d):' % (tot.e + r))
            for ix, v in sorted(L.items()):
                sv = show(v)
                print('        %-5s * %s' % (uname(ix), sv if len(sv) < 400 else '[%d terms]' % len(v)))
fn = 'swarm/M34/runs/%s_M%d_K%d_C%d_NA%d%s.pkl' % (A.tag, M, K, C, A.NA, '' if A.h0 is None else '_h' + A.h0.replace('/', 'o'))
pickle.dump({'rn': rn, 'M': M, 'K': K, 'C': C, 'h0': A.h0, 'a': [x.to_dict() for x in a], 'g': [x.to_dict() for x in g],
             'res': {nm: (q.e, [{ix: v.to_dict() for ix, v in L.items()} for L in q.L]) for nm, q in res.items()}},
            open(fn, 'wb'))
print('saved', fn, ' done (%.1fs)' % (time.time() - t0))
