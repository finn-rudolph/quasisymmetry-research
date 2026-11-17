"""M35: the linearised line conditions at the axis crossing x0 (a(x0) = 0), X = x - x0, with the induction index j
symbolic.  Background = Killing family: m_v = 1 + p X, s^ = 0, a = a1 X + a2 X^2 + ..., profile Taylor coefficients
p_n = P^(n)(psi_c)/b(x0)^2, l_n = l^(n)(psi_c) at the axis value psi_c.  Normalisation K(x0) = k(x0) = 1:
    p = -1 + i p_i,  p_i = -a1 - h0,   a1 = g0/2 - 2 h0 - (p0 + l0)        (s^(x0) = 0, g0 = -8 q(x0), W(x0) = 2 g0).
Perturbation (hypothesis H_j): sg = sum_t s_t X^(j+t),  M = Mr + i Mi = sum_t (mr_t + i mi_t) X^(j+t).
Output: the lowest X-coefficients of the four linearised conditions as linear forms with coefficients in Q[j, parameters]."""
import sys, pickle, time, random, argparse, os
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpq, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--K', type=int, default=4)        # X-orders kept in the coefficient series (0..K)
ap.add_argument('--C', type=int, default=3)        # perturbation coefficients s_0..s_C etc.
ap.add_argument('--NA', type=int, default=1)       # a_2 .. a_NA symbolic (others random rationals)
ap.add_argument('--NP', type=int, default=0)       # p_1 .. p_NP, l_1 .. l_NP symbolic
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--L', type=int, default=6)
ap.add_argument('--emax', type=int, default=1)     # print coefficients up to X^(j+emax)
ap.add_argument('--vac', type=int, default=0)      # 1: p_n = l_n = 0
ap.add_argument('--tag', default='cross')
A = ap.parse_args()
K, C = A.K, A.C
random.seed(A.seed)
d = pickle.load(open(os.path.join(HERE, 'runs', 'lin_L%d.pkl' % A.L), 'rb'))
snames = d['names']
sctx = fmpq_mpoly_ctx.get(snames, Ordering.degrevlex)
ops = {nm: ({k: sctx.from_dict(v) for k, v in op.items()}, e) for nm, (op, e) in d['ops'].items()}
maxa = max(int(n[1:]) for n in snames if n[0] == 'a')
maxp = max(int(n[1:]) for n in snames if n[0] == 'P')
T = K + maxa + 1
rn = ['j', 'h0', 'g0', 'p0', 'l0'] + ['a%d' % i for i in range(2, A.NA + 1)] \
    + ['p%d' % i for i in range(1, A.NP + 1)] + ['l%d' % i for i in range(1, A.NP + 1)]
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
G = dict(zip(rn, R.gens()))
zero = R.from_dict({}); one = R.from_dict({tuple([0] * len(rn)): 1})
jv, h0, g0 = G['j'], G['h0'], G['g0']
p0, l0 = (zero, zero) if A.vac else (G['p0'], G['l0'])
half = fmpq(1, 2)
def rnd():
    return one * fmpq(random.randint(-9, 9), random.randint(1, 5))
def smul(a, b, n=None):
    n = T if n is None else n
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
def sint(a):
    return [zero] + [a[i] * fmpq(1, i + 1) for i in range(len(a) - 1)]
def sinv1(a, n=None):
    n = T if n is None else n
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
    dd = sinv1(sadd(smul(P[0], P[0]), smul(P[1], P[1])))
    return (smul(P[0], dd), sscale(smul(P[1], dd), -1))
a1 = g0 * half - h0 * 2 - (p0 + l0)
pim = -a1 - h0
a = [zero, a1] + [(G['a%d' % i] if i <= A.NA else rnd()) for i in range(2, T + 1)]
pcoef = [p0] + [(zero if A.vac else (G['p%d' % i] if i <= A.NP else rnd())) for i in range(1, maxp + K + 2)]
lcoef = [l0] + [(zero if A.vac else (G['l%d' % i] if i <= A.NP else rnd())) for i in range(1, maxp + K + 2)]
Qs = sinv1(sadd(ONE, smul(a, a)))
dpsi = sscale(sint(a), -1)
def profile(co, k):
    out = [co[k]] + [zero] * T
    pw = ONE; f = 1
    for n in range(1, T // 2 + 1):
        pw = smul(pw, dpsi); f *= n
        if k + n < len(co):
            out = sadd(out, sscale(pw, co[k + n] * fmpq(1, f)))
    return out
lser = [profile(lcoef, k) for k in range(maxp + 1)]
ms = ([one, -one] + [zero] * (T - 1), [zero, pim] + [zero] * (T - 1))
pis = cmul((sder(ms[0]), sder(ms[1])), cinv(ms))
ks = sadd(sadd(sscale(smul(a, lser[0]), -1), smul(smul(a, sder(a)), Qs)), pis[0], -1)
# E' = -2 k E, E(0) = 1
Ek = [one]
for m in range(1, T + 1):
    s = zero
    for q in range(m):
        s = s + ks[q] * Ek[m - 1 - q]
    Ek.append(s * fmpq(-2, m))
Pser = [smul(profile(pcoef, k), Ek) for k in range(maxp + 1)]
bg = {'pr': pis[0], 'pi': pis[1], 'Q': Qs}
cur = a
for i in range(maxa + 1):
    bg['a%d' % i] = cur
    cur = sder(cur)
for k in range(maxp + 1):
    bg['P%d' % k] = Pser[k]; bg['l%d' % k] = lser[k]
bgK = [[c for c in bg[n][:K + 1]] for n in snames]
val = [next((i for i, c in enumerate(s) if not c.is_zero()), K + 1) for s in bgK]
pwcache = {}
def spow(i, e):
    if (i, e) not in pwcache:
        if e == 1:
            pwcache[(i, e)] = bgK[i]
        else:
            pwcache[(i, e)] = smul(spow(i, e - 1), bgK[i], K)
    return pwcache[(i, e)]
def evalser(f):
    """f in S evaluated on the background: list of K+1 elements of R"""
    out = [zero] * (K + 1)
    for mon, co in f.to_dict().items():
        v = sum(e * val[i] for i, e in enumerate(mon) if e)
        if v > K:
            continue
        cur = None
        for i, e in sorted(((i, e) for i, e in enumerate(mon) if e), key=lambda t: -val[t[0]] * t[1]):
            cur = spow(i, e) if cur is None else smul(cur, spow(i, e), K)
        if cur is None:
            out[0] = out[0] + co
        else:
            for t in range(K + 1):
                if not cur[t].is_zero():
                    out[t] = out[t] + cur[t] * co
    return out
def ff(t, r):
    """(j+t)(j+t-1)...(j+t-r+1)"""
    out = one
    for i in range(r):
        out = out * (jv + (t - i))
    return out
def show(c):
    if c.is_zero():
        return '0'
    cc, fs = c.factor()
    s = str(cc) + ''.join(('*(%s)' % q if e == 1 else '*(%s)^%d' % (q, e)) for q, e in fs)
    return s if len(s) < 700 else '[%d terms, factors %s]' % (len(c), [(len(q), e) for q, e in fs])
t0 = time.time()
res = {}
print('parameters:', rn, ' K =', K, ' vac =', A.vac, flush=True)
for nm, (op, e) in ops.items():
    ser = {k: evalser(v) for k, v in op.items()}
    print('%s (x K^%d): valuations of the coefficient series:' % (nm, e),
          {k: next((i for i, c in enumerate(s) if not c.is_zero()), None) for k, s in sorted(ser.items())}, '(%.0f s)' % (time.time() - t0), flush=True)
    tab = {}
    for (u, r), s in ser.items():
        for n in range(K + 1):
            if s[n].is_zero():
                continue
            for t in range(C + 1):
                ex = t + n - r
                key = (ex, u, t)
                tab[key] = tab.get(key, zero) + s[n] * ff(t, r)
    res[nm] = tab
    emin = min(k[0] for k in tab)
    # coefficients X^(j+ex) are complete only if all series orders n <= K were enough: ex <= K - 3 (r <= 3, t >= 0)
    for ex in range(emin, min(A.emax, K - 3) + 1):
        print('   X^(j%+d):' % ex)
        for (e2, u, t), v in sorted(tab.items()):
            if e2 == ex and not v.is_zero():
                print('        %s_%d * %s' % ({'sg': 's', 'Mr': 'mr', 'Mi': 'mi'}[u], t, show(v)))
pickle.dump({'rn': rn, 'K': K, 'C': C, 'res': {nm: {k: v.to_dict() for k, v in tab.items()} for nm, tab in res.items()}},
            open(os.path.join(HERE, 'runs', '%s_K%d_NA%d_NP%d_v%d.pkl' % (A.tag, K, A.NA, A.NP, A.vac)), 'wb'))
print('done (%.0f s)' % (time.time() - t0))
