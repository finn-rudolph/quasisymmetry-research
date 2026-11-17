"""M32: generator of the pointwise line system at an axis-type point in M27's ADAPTED variables (module form of
swarm/M27/ax3_adapted.py; M25's engine pjet.Eng is imported by path, nothing is copied from it).

Axis-type point x0 on the symmetry line: a(x0) = 0, k(x0) = 1.  Adapted Taylor coefficients (X = x - x0):
    a = a1 X + a2 X^2 + ...,     m = 1 + p X + n2 X^2 + n3 X^3 + ...  (complex, n_j = nr_j + i ni_j),
    s = s0 + s1 X + ...,
with lambda = k + i h = -i a'/(1 - i a) - m'/m and (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s, so that
    a1 = g0/2 - 2 h0 + 2 s0,      p = -1 + i (h0 - g0/2 - 2 s0).
Symmetric jets (Killing witness): all n_j = 0 and all s_j = 0, the a_j (j >= 2) free.

gen(L, p, h0, g0, s0, ...) returns (E, info): E.conditions = list of (nominal stage, poly) in the ring of E, in the
variables s0 (if symbolic), a<j>v (j >= 2), s<j>v (j >= 1), nr<j>, ni<j> (j >= 2).
"""
import sys, os, time
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
M25 = os.path.join(os.path.dirname(HERE), 'M25')
if M25 not in sys.path:
    sys.path.insert(1, M25)
from pjet import Eng          # noqa: E402
from m32lib import dedupe     # noqa: E402


def gen(L, p, h0, g0, s0='sym', maxlevel=10**6, elim=False, zero=(), verbose=False, extra=()):
    """h0, g0: integers (mod p).  s0: integer or 'sym'.  zero: names of adapted variables set to 0 (e.g. 'nr2','ni2').
    elim: eliminate adapted variables that occur linearly with CONSTANT pivot after each stage."""
    half = pow(2, -1, p)
    h0, g0 = h0 % p, g0 % p
    NK = L - 2
    ev = ['s0'] + ['a%dv' % i for i in range(2, NK + 2)] + ['s%dv' % i for i in range(1, NK)] + \
         ['nr%d' % i for i in range(2, NK + 3)] + ['ni%d' % i for i in range(2, NK + 3)] + ['tt'] + list(extra)
    E = Eng(p, L, {'k0': 1, 'h0': h0, 'a0': 0, 'g0': g0}, [], extra_vars=ev, verbose=False)
    g = E.gen
    zs = set(zero)

    def V(nm):
        return E.zero if nm in zs else g[nm]
    s0p = g['s0'] if s0 == 'sym' else E.c(int(s0))
    zero_, one = E.zero, E.one
    T = NK + 2
    a1 = E.c((g0 * half - 2 * h0) % p) + s0p * 2
    pim = E.c((h0 - g0 * half) % p) - s0p * 2
    a = ([zero_, a1] + [V('a%dv' % i) for i in range(2, NK + 2)])[:T + 1]
    mre = [one, E.c(-1)] + [V('nr%d' % i) for i in range(2, T + 1)]
    mim = [zero_, pim] + [V('ni%d' % i) for i in range(2, T + 1)]
    s = [s0p] + [V('s%dv' % i) for i in range(1, NK)]

    def mul(x, y, n=T):
        return E.xs_mul(x, y, n)

    def add(x, y, c=1):
        return E.xs_add(x, E.xs_scale(y, c)) if c != 1 else E.xs_add(x, y)

    def der(x):
        return E.xs_der(x) + [zero_]
    den = E.xs_inv(add(mul(mre, mre), mul(mim, mim)), T)
    dre, dim = der(mre), der(mim)
    pre = mul(add(mul(dre, mre), mul(dim, mim)), den)
    pimg = mul(add(mul(dim, mre), mul(dre, mim), -1), den)
    ia2 = E.xs_inv(add([one], mul(a, a)), T)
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
    E.core = [v for v in ev if v != 'tt' and v not in extra and v not in zs]
    E.max_level = maxlevel
    t0 = time.time()
    log = []
    for w in range(5, L + 1):
        E.solve_stage(w)
        el = E.solve_core_linear() if elim else []
        E.conditions = dedupe(E.conditions, p)
        new = [(st, f) for st, f in E.conditions if st == w]
        log.append((w, len(new), list(el), list(E.pending)))
        if verbose:
            print('stage %d: %d new conditions, eliminated %s, pending %s (%.1fs)'
                  % (w, len(new), el, E.pending, time.time() - t0), flush=True)
    return E, dict(log=log, ev=ev, k=k, h=h, a=a, g=gg, s=s, mre=mre, mim=mim)


def used_vars(E, polys):
    used = set()
    for f in polys:
        for i, d in enumerate(f.degrees()):
            if d:
                used.add(E.names[i])
    return [n for n in E.names if n in used]


def desc(E, f):
    dg = dict(zip(E.names, f.degrees()))
    return '%d terms, deg %d, vars %s' % (len(f), f.total_degree(), [n + ('^%d' % dg[n] if dg[n] > 1 else '') for n in E.names if dg[n]])


def write_singular(path, E, polys, p, extra_cmds='', ordering='dp'):
    vs = used_vars(E, polys)
    with open(path, 'w') as fh:
        fh.write('ring R = %d,(%s),%s;\n' % (p, ','.join(vs), ordering))
        fh.write('ideal I =\n' + ',\n'.join(str(f).replace(' ', '') for f in polys) + ';\n')
        fh.write(extra_cmds + '\nquit;\n')
    return vs
