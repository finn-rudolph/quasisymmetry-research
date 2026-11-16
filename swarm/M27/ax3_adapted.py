"""(AX) in ADAPTED variables at an axis-type point (a(x0) = 0, k(x0) = 1): the pointwise engine of M25 is fed with the jets
of (k, h, a, g) expressed through
     a = a1 X + a2 X^2 + ...,   m = 1 + p X + n2 X^2 + n3 X^3 + ... (complex),   s = s0 + s1 X + ...
(lambda = -i a'/(1 - i a) - m'/m, (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s;  p = -1 + i (h0 - g0/2 + 2 s0),
a1 = g0/2 - 2 h0 + 2 s0).  The symmetric jets are {n_j = 0, s_j = 0} with the a_j free; U_0, U_1 correspond to n2, n3.
Numeric (h0, g0) (and s0, default 0).  Prints the conditions per stage in the adapted variables."""
import sys, time, argparse
from math import factorial
from m27lib import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', type=int, default=1)
ap.add_argument('--g0', type=int, default=6)
ap.add_argument('--s0', default='0')            # integer or 'sym'
ap.add_argument('--tag', default='ax3')
ap.add_argument('--show', type=int, default=0)
ap.add_argument('--elim', type=int, default=0)
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--start2', type=int, default=0)     # 1: impose s1 = 0, n2 = n3 = 0 (hypothesis of Lemma F)
A = ap.parse_args()
p, L = A.p, A.L
half = pow(2, -1, p)
h0, g0 = A.h0 % p, A.g0 % p
NK = L - 2                        # k, h needed to order L-2; a, g to order L-3
ev = ['s0'] + ['a%dv' % i for i in range(2, NK + 2)] + ['s%dv' % i for i in range(1, NK)] + \
     ['nr%d' % i for i in range(2, NK + 3)] + ['ni%d' % i for i in range(2, NK + 3)] + ['tt']
E = Eng(p, L, {'k0': 1, 'h0': h0, 'a0': 0, 'g0': g0}, [], extra_vars=ev, verbose=False)
I = E.I
g = E.gen
s0 = g['s0'] if A.s0 == 'sym' else E.c(int(A.s0))
zero, one = E.zero, E.one
T = NK + 2
a1 = E.c((g0 * half - 2 * h0) % p) + s0 * 2
pim = E.c((h0 - g0 * half) % p) - s0 * 2            # Im p = -a1 - h0
a = [zero, a1] + [g['a%dv' % i] for i in range(2, NK + 2)]
a = a[:T + 1]
mre = [one, E.c(-1)] + [g['nr%d' % i] for i in range(2, T + 1)]
mim = [zero, pim] + [g['ni%d' % i] for i in range(2, T + 1)]
s = [s0] + [g['s%dv' % i] for i in range(1, NK)]
if A.start2:
    s[1] = zero; mre[2] = mre[3] = zero; mim[2] = mim[3] = zero
def mul(x, y, n=T):
    return E.xs_mul(x, y, n)
def add(x, y, c=1):
    return E.xs_add(x, E.xs_scale(y, c)) if c != 1 else E.xs_add(x, y)
def inv1(x, n=T):
    return E.xs_inv(x, n)
def der(x):
    return E.xs_der(x) + [zero]
# 1/m (complex): (mre - i mim)/(mre^2 + mim^2)
den = inv1(add(mul(mre, mre), mul(mim, mim)))
dre, dim = der(mre), der(mim)
pre = mul(add(mul(dre, mre), mul(dim, mim)), den)                 # Re m'/m
pimg = mul(add(mul(dim, mre), mul(dre, mim), -1), den)            # Im m'/m
ia2 = inv1(add([one], mul(a, a)))
ad = der(a)
k = add(mul(mul(a, ad), ia2), pre, -1)
h = add(E.xs_scale(mul(ad, ia2), -1), pimg, -1)
n3 = L - 3
kk = mul(k, k, n3); hh = mul(h, h, n3)
num = add(add(add(E.xs_scale(der(mul(k, a, n3 + 1))[:n3 + 1], 2), E.xs_scale(mul(k, h, n3), 4)),
              E.xs_scale(mul(add(kk, hh), a, n3), -4)), E.xs_scale(mul(k, s, n3), -4))
gg = mul(num, ia2, n3)
assert k[0] == one and h[0] == E.c(h0) and (gg[0] - E.c(g0)).is_zero(), (k[0], h[0], gg[0])
for j in range(1, L - 1):
    E.val['k%d' % j] = k[j] * (factorial(j) % p)
    E.val['h%d' % j] = h[j] * (factorial(j) % p)
for j in range(1, L - 2):
    E.val['a%d' % j] = a[j] * (factorial(j) % p)
    E.val['g%d' % j] = gg[j] * (factorial(j) % p)
E.core = [v for v in ev if v != 'tt']
E.max_level = A.maxlevel
t0 = time.time()
def desc(f):
    dg = dict(zip(E.names, f.degrees()))
    return '%d terms, deg %d, vars %s' % (len(f), f.total_degree(), [n for n in E.names if dg[n]])
for w in range(5, L + 1):
    E.solve_stage(w)
    if A.elim:
        el = E.solve_core_linear()
        print('   eliminated (constant pivots):', el)
    E.conditions = dedupe(E.conditions, p)
    new = [(st, f) for st, f in E.conditions if st == w]
    print('stage %d: %d new conditions, pending %s (%.1fs)' % (w, len(new), E.pending, time.time() - t0), flush=True)
    for st, f in new:
        print('     ', desc(f))
        if A.show and len(f) <= A.show:
            print('        ', f)
import pickle
pickle.dump({'names': E.names, 'p': p, 'conds': [(st, {m: int(c) for m, c in f.to_dict().items()}) for st, f in E.conditions]},
            open(os.path.join(RUNS, '%s_L%d.pkl' % (A.tag, L)), 'wb'))
path = os.path.join(RUNS, '%s_L%d_base.ms' % (A.tag, L))
vs = write_msolve(path, E.names, [f for st, f in E.conditions], p)
print('EXPORTED', relp(path), 'vars', vs)
tt = g['tt']
for nm in ('s1v', 'nr2', 'ni2', 'nr3', 'ni3'):
    path = os.path.join(RUNS, '%s_L%d_%s.ms' % (A.tag, L, nm))
    write_msolve(path, E.names, [f for st, f in E.conditions] + [g[nm] * tt - 1], p)
