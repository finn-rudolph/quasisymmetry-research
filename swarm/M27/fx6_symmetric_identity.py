"""FACT 1 for Lemma F (exact over Q): the symmetric line data satisfy M25's level-1 and level-3 equations identically.

Symmetric line data at an arbitrary point: a(x) arbitrary (jets a0..a7), m affine, i.e. pi = m'/m with pi' = -pi^2
(pi = pr + i pi_ at the point), strain 0:
    lambda = k + i h = -i a'/(1 - i a) - pi,       (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a.
With q := 1/(1 + a^2) everything is polynomial in (a0..a7, q, pr, pi_); D a_n = a_(n+1), D q = -2 a0 a1 q^2,
D pr = -(pr^2 - pi_^2), D pi_ = -2 pr pi_.  The polynomials R1, T11_re, T11_im, D11_re, D11_im (swarm/M25/runs/stage6_real.pkl)
are evaluated on the jets and reduced modulo q (1 + a0^2) = 1."""
import pickle, time, sys
from flint import fmpq_mpoly_ctx, Ordering
t0 = time.time()
NA = 7
vn = ['a%d' % i for i in range(NA + 1)] + ['q', 'pr', 'pi_']
R = fmpq_mpoly_ctx.get(vn, Ordering.degrevlex)
G = dict(zip(vn, R.gens()))
ix = {n: i for i, n in enumerate(vn)}
a0, a1, q, pr, pi_ = G['a0'], G['a1'], G['q'], G['pr'], G['pi_']
dimg = {'q': -2 * a0 * a1 * q**2, 'pr': -(pr**2 - pi_**2), 'pi_': -2 * pr * pi_}
for i in range(NA):
    dimg['a%d' % i] = G['a%d' % (i + 1)]
def D(f):
    out = R.from_dict({})
    for n, dg in zip(vn, f.degrees()):
        if dg:
            if n not in dimg:
                raise ValueError('jet exhausted ' + n)
            out = out + f.derivative(ix[n]) * dimg[n]
    return out
k = a0 * a1 * q - pr
h = -a1 * q - pi_
g = (2 * D(k * a0) + 4 * k * h - 4 * (k * k + h * h) * a0) * q
jets = {}
for b, f, n in (('k', k, 4), ('h', h, 4), ('g', g, 4), ('a', a0, 4)):
    cur = f
    for i in range(n + 1):
        jets['%s%d' % (b, i)] = cur
        if i < n:
            cur = D(cur)
print('jets built: sizes', {v: len(f) for v, f in jets.items()}, '(%.1fs)' % (time.time() - t0), flush=True)
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
iq, ia0 = ix['q'], ix['a0']
def reduce_q(P):
    """P = sum_k P_k q^k  ->  sum_k P_k (1 + a0^2)^(d-k)   (zero iff P = 0 modulo q (1 + a0^2) = 1)"""
    if P.is_zero():
        return P
    dq = P.degrees()[iq]
    parts = {}
    for mon, co in P.to_dict().items():
        kq = mon[iq]
        mm = list(mon); mm[iq] = 0
        parts.setdefault(kq, {})[tuple(mm)] = co
    out = R.from_dict({})
    w = 1 + a0**2
    for kq, dd in parts.items():
        out = out + R.from_dict(dd) * w**(dq - kq)
    return out
ok = True
for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = ctx.from_dict(d['polys'][nm])
    imgs = [jets[v] if v in jets else R.from_dict({}) for v in names]
    assert f.degrees()[names.index('I')] == 0
    P = f.compose(*imgs, ctx=R)
    Z = reduce_q(P)
    print('%-7s: %d terms before reduction, after reduction modulo q(1+a0^2)=1: %s  (%.1fs)' % (nm, len(P), 'IDENTICALLY ZERO' if Z.is_zero() else '%d terms: NOT ZERO' % len(Z), time.time() - t0), flush=True)
    ok &= Z.is_zero()
print('ALL OK' if ok else 'FAILED')
