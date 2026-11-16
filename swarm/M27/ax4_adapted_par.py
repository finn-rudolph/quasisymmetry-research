"""(AX) in adapted variables with SYMBOLIC axis parameters (h0, g0) (and optionally s0): M25's parametric engine
(pjet2.Eng2) fed with the jets of (k, h, a, g) expressed through
     a = a1 X + a2 X^2 + ...,   m = 1 + p X + n2 X^2 + ... (complex),   s = s0 + s1 X + ...
(see ax3_adapted.py).  The only pivots are those of gamma_5, gamma_7, ... (multiples of V00(x0) = -2 i g0), so the only
unit is g0.  Exports msolve inputs (conditions = z-free numerators):
   <tag>_L<L>_base.ms     conditions + guard g0 * [s0 *] gd = 1
   <tag>_L<L>_<target>.ms Rabinowitsch for target in (s1v, nr2, ni2, nr3, ni3)   (when s0 = 0)."""
import sys, time, argparse, pickle
from math import factorial
from m27lib import *
from pjet2 import Eng2
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='sym'); ap.add_argument('--g0', default='sym'); ap.add_argument('--s0', default='0')
ap.add_argument('--tag', default='ax4')
ap.add_argument('--elim', type=int, default=0)     # 1: eliminate adapted variables that occur linearly with a pivot in the parameters only (guards)
ap.add_argument('--auto', type=int, default=24)
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--n2zero', type=int, default=0)   # 1: impose n2 = 0 (U(x0) = 0): sub-case j = 1 of (AX)
A = ap.parse_args()
p, L = A.p, A.L
half = pow(2, -1, p)
NK = L - 2
T = NK + 2
spare = ['zz%d' % i for i in range(A.auto)]
ev = spare + ['s0'] + ['a%dv' % i for i in range(2, T + 1)] + ['s%dv' % i for i in range(1, NK)] + \
     ['nr%d' % i for i in range(2, T + 1)] + ['ni%d' % i for i in range(2, T + 1)] + ['gd', 'tt']
num = {'k0': 1, 'a0': 0}
params = []
for n, v in (('h0', A.h0), ('g0', A.g0)):
    if v == 'sym':
        params.append(n)
    else:
        num[n] = int(v) % p
units = [('zg', lambda g, E: g['g0'])] if 'g0' in params else []
E = Eng2(p, L, num, params, [], units, extra_vars=ev, verbose=False)
E.spare_z = list(spare); E.auto_guard = A.auto
E.max_level = A.maxlevel
g = E.gen
PARS = set(params) | ({'s0'} if A.s0 == 'sym' else set())

def elim_params_only(order):
    """eliminate, in the given order, variables occurring linearly in some condition with a pivot that is (up to units)
    a polynomial in the parameters only; its factors are declared as units (guards).  Returns the eliminated names."""
    done = []
    for n in order:
        if n not in E.core:
            continue
        iu = E.ix[n]
        cand = None
        for st, f in E.conditions:
            if f.is_zero() or f.degrees()[iu] != 1:
                continue
            cf = f.derivative(iu)
            inv = E.unit_inverse(cf)
            if inv is not None:
                cand = (f, cf, inv, None); break
            numr = E.numerator(cf)
            if any(dd > 0 and E.names[i] not in PARS for i, dd in enumerate(numr.degrees())):
                continue
            if cand is None or len(numr) < len(cand[3]):
                cand = (f, cf, None, numr)
        if cand is None:
            continue
        f, cf, inv, numr = cand
        if inv is None:
            newf = [q for q, e in numr.factor()[1]]
            if len(newf) > len(E.spare_z):
                continue
            for q in newf:
                z = E.spare_z.pop(0)
                E.units.append((z, q)); E.zidx.append(E.ix[z]); E.auto_units.append((z, q))
                print('   [guard] new unit (for %s): %s' % (n, str(q)[:200]), flush=True)
            inv = E.unit_inverse(cf)
            assert inv is not None
        expr = E.cnf((E.gen[n] * cf - f) * inv)
        E.core.remove(n)
        E.subs_everywhere(n, expr)
        done.append(n)
    return done

h0, g0 = E.val['h0'], E.val['g0']
s0 = g['s0'] if A.s0 == 'sym' else (h0 * (p - 2) if A.s0 == 'm2h' else E.c(int(A.s0)))      # m2h: s0 = -2 h0
zero, one = E.zero, E.one
a1 = g0 * half - h0 * 2 + s0 * 2
pim = h0 - g0 * half - s0 * 2
a = ([zero, a1] + [g['a%dv' % i] for i in range(2, T + 1)])[:T + 1]
mre = [one, E.c(-1)] + [g['nr%d' % i] for i in range(2, T + 1)]
mim = [zero, pim] + [g['ni%d' % i] for i in range(2, T + 1)]
s = [s0] + [g['s%dv' % i] for i in range(1, NK)]
if A.n2zero:
    mre[2] = zero; mim[2] = zero
def mul(x, y, n=T):
    return E.xs_mul(x, y, n)
def add(x, y, c=1):
    return E.xs_add(x, E.xs_scale(y, c)) if c != 1 else E.xs_add(x, y)
def der(x):
    return E.xs_der(x) + [zero]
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
assert k[0] == one and (h[0] - h0).is_zero() and (gg[0] - g0).is_zero()
for j in range(1, L - 1):
    E.val['k%d' % j] = k[j] * (factorial(j) % p)
    E.val['h%d' % j] = h[j] * (factorial(j) % p)
for j in range(1, L - 2):
    E.val['a%d' % j] = a[j] * (factorial(j) % p)
    E.val['g%d' % j] = gg[j] * (factorial(j) % p)
print('jets built: sizes k %s, g %s (%.1fs)' % ([len(x) for x in k[:L - 1]], [len(x) for x in gg[:L - 2]], time.time() - t0), flush=True)
E.core = [v for v in ev if v[0] in 'sn' and v != 's0' and not (A.n2zero and v in ('nr2', 'ni2'))] if A.elim else []
def vkey(n):
    j = int(''.join(ch for ch in n if ch.isdigit()))
    return (-j, n)
for w in range(5, L + 1):
    E.solve_stage(w)
    new = [f for st, f in E.conditions if st == w]
    print('stage %d: %d new conditions (raw), pending %s (%.1fs)' % (w, len(new), E.pending, time.time() - t0), flush=True)
    if A.elim:
        E.conditions = [(st, E.cnf(f)) for st, f in E.conditions]
        el = elim_params_only(sorted(E.core, key=vkey))
        print('   eliminated %s; remaining unknowns %s (%.1fs)' % (el, E.core, time.time() - t0), flush=True)
conds = E.clean_conditions()
print('conditions: %d; (stage, terms, degree): %s' % (len(conds), [(st, len(f), f.total_degree()) for st, f in conds]), flush=True)
guard = E.one
for z, fj in E.units:
    guard = guard * fj
if A.s0 == 'sym':
    guard = guard * g['s0']
if A.s0 == 'm2h' and 'h0' in params:
    guard = guard * g['h0']
print('GUARDS (units):', [str(fj)[:120] for z, fj in E.units], flush=True)
base = [f for st, f in conds] + ([guard * g['gd'] - 1] if not guard.is_constant() else [])
path = os.path.join(RUNS, '%s_L%d_base.ms' % (A.tag, L))
vs = write_msolve(path, E.names, base, p)
print('EXPORTED', relp(path), 'variables', len(vs), vs, flush=True)
if A.s0 == '0':
    for nm in ('s1v', 'nr2', 'ni2', 'nr3', 'ni3'):
        if A.n2zero and nm in ('nr2', 'ni2'):
            continue
        tgt = g[nm] if nm not in E.val else E.numerator(E.cnf(E.val[nm]))
        if nm in E.val and nm not in E.core and A.elim:
            print('   target %s was eliminated: its numerator has %d terms' % (nm, len(tgt)))
        if tgt.is_zero():
            continue
        path = os.path.join(RUNS, '%s_L%d_%s.ms' % (A.tag, L, nm))
        write_msolve(path, E.names, base + [tgt * g['tt'] - 1], p)
        print('EXPORTED', relp(path), flush=True)
print('done (%.1fs)' % (time.time() - t0))
