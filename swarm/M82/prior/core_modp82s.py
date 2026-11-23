"""M82 prior-art copy of swarm/M52/prior/core_iia_modp.py, lean variant for stage 12: the JSON goes to $M82_SCR and is
written one polynomial at a time; gc.collect() and malloc_trim(0) after every elimination (the plain copy was
OOM-killed at a 6 GB RSS cap after the last elimination of pass 12). Algorithm unchanged.
mod-p version of core_iia_allow.py (top-down, non-monomial pivot factors restricted to ALLOWED), for stage 11."""
import sys, os, json, time, random, gc, ctypes
_libc = ctypes.CDLL('libc.so.6')
def trim():
    gc.collect(); _libc.malloc_trim(0)
ROOT = '/home/d92/Code/mhd'
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp
from flint import nmod_mpoly_ctx, Ordering

L = int(sys.argv[1]); p = int(sys.argv[2])
PROTECT = {'nr2'}
ALLOWED = os.environ.get('ALLOWED', '8*h0 + g0').split(';')
PARS = ('h0', 'g0')
def rss():
    return [int(l.split()[1]) // 1024 for l in open('/proc/self/status') if l.startswith('VmRSS')][0]
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', '0', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
gen = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
def tomod(f):
    dd = {}
    for m, c in f.to_dict().items():
        dd[m] = int(c.p) * pow(int(c.q), -1, p) % p
    return ctx.from_dict(dd)
polys = [(st, tomod(f)) for st, lab, f in E.conditions]
del E
print('raw conditions mod %d: %d, %.1fs, RSS %d' % (p, len(polys), time.time() - t0, rss()), flush=True)
P0 = {ix['h0']: 12345, ix['g0']: 23456}
def par_only(c):
    if not all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg):
        return False
    if c.subs(P0) == 0:
        return False
    if len(c) == 1:
        return True
    co, fac = c.factor()
    ok = True
    for q, e in fac:
        if len(q) == 1:
            continue
        q = q * pow(int(q.leading_coefficient()), -1, p)
        if not any(str(q) == str(a) for a in allowed_polys):
            ok = False
    return ok
allowed_polys = []
for a in ALLOWED:
    q = eval(a.replace('^', '**'), {}, {'h0': gen['h0'], 'g0': gen['g0']})
    allowed_polys.append(q * pow(int(q.leading_coefficient()), -1, p))
guards = [gen['g0'], gen['h0']] + allowed_polys
vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
cand = sorted([n for n in names if n[0] in 'asn' and n != 's0' and n not in PROTECT], key=vkey)
zero = ctx.from_dict({})
def norm(f):
    return f * pow(int(f.leading_coefficient()), -1, p) if not f.is_zero() else f
def dedupe(ps):
    seen = {}
    for st, f in ps:
        if f.is_zero(): continue
        f = norm(f); k = str(f)
        if k not in seen or st < seen[k][0]: seen[k] = (st, f)
    return list(seen.values())
def strip(f):
    for q in guards:
        while not f.is_zero():
            quo, rem = divmod(f, q)
            if not rem.is_zero(): break
            f = quo
    return f
for w in range(9, L + 1):
    changed = True
    while changed:
        changed = False
        polys = dedupe(polys)
        best = None
        for v in cand:
            iv = ix[v]
            for st, f in polys:
                if st > w or f.degrees()[iv] != 1: continue
                cf = f.derivative(iv)
                if not par_only(cf): continue
                key = (0 if cf.total_degree() == 0 else (1 if len(cf) == 1 else 2), st, len(cf), len(f))
                if best is None or key < best[0]: best = (key, st, f, cf, v)
            if best is not None: break
        if best is None: continue
        _, st0, f, cf, v = best; iv = ix[v]
        mg = -(f - cf * gen[v]); img0 = list(ctx.gens()); img0[iv] = zero
        new = []
        for st, f2 in polys:
            if f2 is f: continue
            d = f2.degrees()[iv]
            if d == 0: new.append((st, f2)); continue
            acc, cur, fact = zero, f2, 1
            for k in range(d + 1):
                hk = cur.compose(*img0) * pow(fact, -1, p)
                if not hk.is_zero(): acc = acc + hk * mg ** k * cf ** (d - k)
                cur = cur.derivative(iv); fact *= (k + 1)
            acc = strip(acc)
            if not acc.is_zero(): new.append((max(st, st0), acc))
        polys = new; cand.remove(v); changed = True
        del new; trim()
        print('  pass %d: elim %s (stage %d, pivot %s), %d polys, max terms %d, %.1fs, RSS %d' % (w, v, st0, str(cf)[:70], len(polys), max(len(f) for s, f in polys), time.time() - t0, rss()), flush=True)
    polys = dedupe(polys)
    ps = [f for st, f in polys if st <= w]
    vs = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in ps)]
    print('pass', w, 'vars', vs, 'n', len(ps), 'tdeg', sorted(int(f.total_degree()) for f in ps), 'terms', sorted(len(f) for f in ps), flush=True)
    if w == L:
        trim()
        with open(os.path.join(os.environ['M82_SCR'], 'core_iia_L%d_p%d_allow.json' % (L, p)), 'w') as fh:
            fh.write('{"names": %s, "p": %d, "guards": %s, "L": %d, "stage%d": {"vars": %s, "polys": [' % (
                json.dumps(names), p, json.dumps(['g0', 'h0'] + ALLOWED), L, L, json.dumps(vs)))
            for k, f in enumerate(ps):
                fh.write((', ' if k else '') + json.dumps([[list(map(int, m)), str(int(c))] for m, c in zip(f.monoms(), f.coeffs())]))
                fh.flush()
            fh.write(']}}')
print('done %.1fs RSS %d' % (time.time() - t0, rss()))
