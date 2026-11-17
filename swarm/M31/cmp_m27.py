"""Cross-check of the characteristic-0 exporter (qexp.py) against M27/M25's mod-p engine (pjet2.Eng2, fed as in
swarm/M27/ax4_adapted_par.py: adapted variables, only the gamma's solved, unit g0).  For every stage w the F_p-span of the
raw conditions of stage w is compared: rank(mine mod p), rank(theirs), rank(union).  Equal ranks = same span.
usage: cmp_m27.py <dump.json> [p]"""
import sys, os, time
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M27'))
sys.path.insert(1, os.path.join(HERE, '..', 'M25'))
from pjet2 import Eng2
from flint import nmod_mat
import qexp

path = sys.argv[1]
p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
ctxQ, namesQ, condsQ, meta = qexp.load(path)
L = meta['L']; n2zero = int(meta.get('n2zero', 0))
spec = {n: meta.get(n, 'sym') for n in ('h0', 'g0', 's0')}
half = pow(2, -1, p)
NK = L - 2; T = NK + 2
ev = ['s0'] + ['a%dv' % i for i in range(2, T + 1)] + ['s%dv' % i for i in range(1, NK)] + \
     ['nr%d' % i for i in range(2, T + 1)] + ['ni%d' % i for i in range(2, T + 1)]
from fractions import Fraction
def modp(v):
    fr = Fraction(v); return fr.numerator * pow(fr.denominator, -1, p) % p
num = {'k0': 1, 'a0': 0}
params = []
for n in ('h0', 'g0'):
    if spec[n] == 'sym':
        params.append(n)
    else:
        num[n] = modp(spec[n])
units = [('zg', lambda g, E: g['g0'])] if 'g0' in params else []
E = Eng2(p, L, num, params, [], units, extra_vars=ev, verbose=False)
g = E.gen
h0, g0 = E.val['h0'], E.val['g0']
s0 = g['s0'] if spec['s0'] == 'sym' else E.c(modp(spec['s0']))
zero, one = E.zero, E.one
a1 = g0 * half - h0 * 2 + s0 * 2
pim = h0 - g0 * half - s0 * 2
a = ([zero, a1] + [g['a%dv' % i] for i in range(2, T + 1)])[:T + 1]
mre = [one, E.c(-1)] + [g['nr%d' % i] for i in range(2, T + 1)]
mim = [zero, pim] + [g['ni%d' % i] for i in range(2, T + 1)]
s = [s0] + [g['s%dv' % i] for i in range(1, NK)]
if n2zero:
    mre[2] = zero; mim[2] = zero
mul = lambda x, y, n=T: E.xs_mul(x, y, n)
add = lambda x, y, c=1: E.xs_add(x, E.xs_scale(y, c)) if c != 1 else E.xs_add(x, y)
der = lambda x: E.xs_der(x) + [zero]
t0 = time.time()
den = E.xs_inv(add(mul(mre, mre), mul(mim, mim)), T)
dre, dim = der(mre), der(mim)
pre = mul(add(mul(dre, mre), mul(dim, mim)), den)
pimg = mul(add(mul(dim, mre), mul(dre, mim), -1), den)
ia2 = E.xs_inv(add([one], mul(a, a)), T)
ad = der(a)
k = add(mul(mul(a, ad), ia2), pre, -1)
h = add(E.xs_scale(mul(ad, ia2), -1), pimg, -1)
n3 = L - 3
num_g = add(add(add(E.xs_scale(der(mul(k, a, n3 + 1))[:n3 + 1], 2), E.xs_scale(mul(k, h, n3), 4)),
                E.xs_scale(mul(add(mul(k, k, n3), mul(h, h, n3)), a, n3), -4)), E.xs_scale(mul(k, s, n3), -4))
gg = mul(num_g, ia2, n3)
for j in range(1, L - 1):
    E.val['k%d' % j] = k[j] * (factorial(j) % p)
    E.val['h%d' % j] = h[j] * (factorial(j) % p)
for j in range(1, L - 2):
    E.val['a%d' % j] = a[j] * (factorial(j) % p)
    E.val['g%d' % j] = gg[j] * (factorial(j) % p)
E.core = []
for w in range(5, L + 1):
    E.solve_stage(w)
theirs = {}
for st, f in E.conditions:
    f = E.numerator(f)
    if not f.is_zero():
        theirs.setdefault(st, []).append(f)
print('M27 engine (mod %d): conditions per stage %s (%.1fs)' % (p, {st: len(v) for st, v in theirs.items()}, time.time() - t0), flush=True)
# my conditions mod p in their ring
mine = {}
ixE = [E.ix[n] for n in namesQ]
for st, lab, f in condsQ:
    d = {}
    for mon, co in f.to_dict().items():
        m2 = [0] * len(E.names)
        for i, e in zip(ixE, mon):
            m2[i] = e
        c = int(co.p) % p * pow(int(co.q) % p, -1, p) % p
        if c:
            d[tuple(m2)] = c
    fm = E.ctx.from_dict(d)
    if not fm.is_zero():
        mine.setdefault(st, []).append(fm)

def rank(polys):
    mons = {}
    rows = []
    for f in polys:
        r = {}
        for mon, co in f.to_dict().items():
            j = mons.setdefault(mon, len(mons))
            r[j] = int(co)
        rows.append(r)
    M = nmod_mat(len(rows), max(len(mons), 1), p)
    for i, r in enumerate(rows):
        for j, c in r.items():
            M[i, j] = c
    return M.rank()

ok = True
cum_a, cum_b = [], []
for st in sorted(set(mine) | set(theirs)):
    a_, b_ = mine.get(st, []), theirs.get(st, [])
    cum_a = cum_a + a_; cum_b = cum_b + b_
    print('   cumulative ranks through stage %d (mine, M27, union): %d %d %d' % (st, rank(cum_a), rank(cum_b), rank(cum_a + cum_b)))
    ra, rb, rab = rank(a_), rank(b_), rank(a_ + b_)
    flag = 'SAME SPAN' if ra == rb == rab else 'DIFFERENT'
    ok = ok and (ra == rb == rab)
    print('stage %d: mine %d polys rank %d; M27 %d polys rank %d; union rank %d: %s' % (st, len(a_), ra, len(b_), rb, rab, flag), flush=True)
print('ALL STAGES: SAME SPAN mod %d' % p if ok else 'MISMATCH')
# ---- the same comparison on numeric specialisations of the symbolic parameters (the modules over F_p[params, 1/g0]
# agree iff the spans agree at generic parameter values; a polynomial change of basis shows up as DIFFERENT above)
import random
random.seed(1)
syms = [n for n in ('h0', 'g0', 's0') if spec[n] == 'sym']
if syms and not ok:
    allok = True
    for trial in range(3):
        vals = {n: random.randrange(2, p - 1) for n in syms}
        imgs = list(E.ctx.gens())
        for n, v in vals.items():
            imgs[E.ix[n]] = E.c(v)
        res = []
        for st in sorted(set(mine) | set(theirs)):
            a_ = [f.compose(*imgs) for f in mine.get(st, [])]
            b_ = [f.compose(*imgs) for f in theirs.get(st, [])]
            ra, rb, rab = rank(a_), rank(b_), rank(a_ + b_)
            res.append((st, ra, rb, rab))
            allok = allok and (ra == rb == rab)
        print('specialised %s: (stage, rank mine, rank M27, rank union) %s' % (vals, res), flush=True)
    print('SPECIALISED: SAME SPAN at all trials' if allok else 'SPECIALISED: MISMATCH')

# ---- IDEAL COMPARISON (numeric dumps): the reduced Groebner bases (msolve, grevlex, same variable order, coefficients
# already reduced mod p) of the two systems must coincide; msolve is started with the address-space cap lifted
if not syms and not ok:
    import subprocess, resource
    used = [n for i, n in enumerate(E.names) if any(f.degrees()[i] for fs in list(mine.values()) + list(theirs.values()) for f in fs)]
    def nolimit():
        try:
            resource.setrlimit(resource.RLIMIT_AS, (resource.RLIM_INFINITY, resource.RLIM_INFINITY))
        except Exception:
            pass
    outs = []
    for tag, D in (('mine', mine), ('m27', theirs)):
        polys = [str(f).replace(' ', '') for st in sorted(D) for f in D[st]]
        pth = os.path.join(HERE, 'runs', 'cmp_%s_tmp.ms' % tag)
        open(pth, 'w').write(','.join(used) + '\n%d\n' % p + ',\n'.join(polys) + '\n')
        if os.path.exists(pth + '.out'):
            os.remove(pth + '.out')
        subprocess.run(['timeout', '600', 'msolve', '-g', '2', '-t', '2', '-f', pth, '-o', pth + '.out'], capture_output=True, preexec_fn=nolimit)
        txt = open(pth + '.out').read() if os.path.exists(pth + '.out') else ''
        outs.append(txt.split('---')[-1].strip())
        for f in (pth, pth + '.out'):
            if os.path.exists(f):
                os.remove(f)
    same = bool(outs[0]) and outs[0] == outs[1]
    print('IDEAL COMPARISON (msolve, reduced Groebner bases mod %d, %d variables): %s (basis text %d / %d characters)'
          % (p, len(used), 'IDENTICAL: the two systems generate the same ideal' if same else 'DIFFERENT or no output', len(outs[0]), len(outs[1])))
