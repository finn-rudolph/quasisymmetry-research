"""(AX), adapted variables, symbolic parameters: generate the nominal-stage-L conditions WITHOUT elimination (as
ax4_adapted_par.py: only the gamma's are solved, unit g0), then eliminate afterwards, inside the conditions only:
unknowns s_j, n_j that occur linearly with a pivot in the parameters only are substituted fraction-free
(f <- pivot^deg * f(v = -rest/pivot), then powers of the known guards are divided out).  Guards are printed.
Exports the reduced system for msolve (base + Rabinowitsch targets)."""
import sys, time, argparse
from math import factorial
from m27lib import *
from pjet2 import Eng2
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='sym'); ap.add_argument('--g0', default='sym'); ap.add_argument('--s0', default='0')
ap.add_argument('--tag', default='ax9')
ap.add_argument('--n2zero', type=int, default=0)
ap.add_argument('--maxlevel', type=int, default=10**6)
A = ap.parse_args()
p, L = A.p, A.L
half = pow(2, -1, p)
NK = L - 2; T = NK + 2
ev = ['s0'] + ['a%dv' % i for i in range(2, T + 1)] + ['s%dv' % i for i in range(1, NK)] + \
     ['nr%d' % i for i in range(2, T + 1)] + ['ni%d' % i for i in range(2, T + 1)] + ['gd', 'tt']
num = {'k0': 1, 'a0': 0}
params = []
for n, v in (('h0', A.h0), ('g0', A.g0)):
    if v == 'sym':
        params.append(n)
    elif not v.startswith('*'):
        num[n] = int(v) % p
units = [('zg', lambda g, E: g['g0'])] if 'g0' in params else []
if A.g0.startswith('*'):               # g0 = c * h0 with h0 symbolic: unit h0
    num['g0'] = 0
    units = [('zh', lambda g, E: g['h0'])]
E = Eng2(p, L, num, params, [], units, extra_vars=ev, verbose=False)
if A.g0.startswith('*'):
    E.val['g0'] = E.gen['h0'] * (int(A.g0[1:]) % p)
E.max_level = A.maxlevel
g = E.gen
PARS = set(params) | ({'s0'} if A.s0 == 'sym' else set())
h0, g0 = E.val['h0'], E.val['g0']
s0 = g['s0'] if A.s0 == 'sym' else (h0 * (p - 2) if A.s0 == 'm2h' else E.c(int(A.s0)))
zero, one = E.zero, E.one
a1 = g0 * half - h0 * 2 + s0 * 2
pim = h0 - g0 * half - s0 * 2
a = ([zero, a1] + [g['a%dv' % i] for i in range(2, T + 1)])[:T + 1]
mre = [one, E.c(-1)] + [g['nr%d' % i] for i in range(2, T + 1)]
mim = [zero, pim] + [g['ni%d' % i] for i in range(2, T + 1)]
s = [s0] + [g['s%dv' % i] for i in range(1, NK)]
if A.n2zero:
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
conds = E.clean_conditions()
print('generated: %d conditions, max terms %d (%.1fs)' % (len(conds), max(len(f) for st, f in conds), time.time() - t0), flush=True)
del E.val
# ---------------- elimination inside the conditions ----------------
guards = [g['g0']] if 'g0' in params else ([g['h0']] if A.g0.startswith('*') else [])
if A.s0 == 'sym':
    guards.append(g['s0'])
def strip(f):
    if f.is_zero():
        return f
    for u in guards:
        while True:
            q, r = divmod(f, u)
            if r.is_zero() and not q.is_zero():
                f = q
            else:
                break
    return f
unknown = [v for v in ev if v[0] in 'sn' and v != 's0' and not (A.n2zero and v in ('nr2', 'ni2'))]
vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit())), n)
polys = [(st, f) for st, f in conds]
solved = {}
remaining = list(unknown)
for stage in range(5, L + 1):
    active = [f for st, f in polys if st <= stage]
    progress = True
    while progress:
        progress = False
        for v in sorted(remaining, key=vkey):
            iv = E.ix[v]
            best = None
            for st, f in polys:
                if st > stage or f.is_zero() or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if any(dd > 0 and E.names[i] not in PARS for i, dd in enumerate(cf.degrees())):
                    continue
                if best is None or len(f) < len(best[0]):
                    best = (f, cf)
            if best is None:
                continue
            f, cf = best
            rest = f - g[v] * cf                      # v = -rest/cf
            for q, e in cf.factor()[1]:
                if not any((q - u).is_zero() or (q + u).is_zero() for u in guards):
                    guards.append(q)
                    print('   [guard] %s   (pivot of %s)' % (str(q)[:160], v), flush=True)
            newp = []
            for st2, f2 in polys:
                if f2 is f:
                    continue
                d = f2.degrees()[iv] if not f2.is_zero() else 0
                if d:
                    # f2 = sum_i c_i v^i  ->  sum_i c_i (-rest)^i cf^(d-i)
                    acc = zero; cur = f2
                    cs = []
                    for i in range(d + 1):
                        # coefficient of v^i
                        ci = E.ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f2.to_dict().items() if m[iv] == i})
                        cs.append(ci)
                    mr = one; pw = [one]
                    for i in range(1, d + 1):
                        pw.append(pw[-1] * cf)
                    for i in range(d + 1):
                        if not cs[i].is_zero():
                            acc = acc + cs[i] * mr * pw[d - i]
                        mr = mr * (-rest)
                    f2 = strip(acc)
                if not f2.is_zero():
                    newp.append((st2, f2))
            polys = newp
            solved[v] = (rest, cf)
            remaining.remove(v)
            progress = True
            print('   stage %d: eliminated %s; %d conditions, max terms %d (%.1fs)' % (stage, v, len(polys), max([len(f) for st, f in polys] or [0]), time.time() - t0), flush=True)
            break
# normalise, dedupe
seen = set(); out = []
for st, f in polys:
    f = strip(f)
    if f.is_zero():
        continue
    f = f * pow(int(f.leading_coefficient()), -1, p)
    key = hash(str(f)) if len(f) < 20000 else (len(f), f.total_degree(), int(f.leading_coefficient()))
    if key not in seen:
        seen.add(key); out.append((st, f))
left = [v for v in remaining if any(f.degrees()[E.ix[v]] > 0 for st, f in out)]
print('reduced: %d conditions; (stage, terms, degree): %s' % (len(out), [(st, len(f), f.total_degree()) for st, f in out]), flush=True)
print('unknowns left:', left)
print('GUARDS:', [str(u)[:160] for u in guards], flush=True)
guard = one
for u in guards:
    guard = guard * u
base = [f for st, f in out] + [guard * g['gd'] - 1]
path = os.path.join(RUNS, '%s_L%d_base.ms' % (A.tag, L))
vs = write_msolve(path, E.names, base, p)
print('EXPORTED', relp(path), 'variables', len(vs), vs, flush=True)
if A.s0 == '0':
    for v in left:
        path = os.path.join(RUNS, '%s_L%d_%s.ms' % (A.tag, L, v))
        write_msolve(path, E.names, base + [g[v] * g['tt'] - 1], p)
        print('EXPORTED', relp(path), flush=True)
print('done (%.1fs)' % (time.time() - t0))
