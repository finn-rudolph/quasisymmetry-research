"""Exploration: fraction-free linear elimination of the s_j, n_j inside the raw Q conditions (parameters h0, g0).
usage: elim_explore.py <dump.json> [--set var=value ...]"""
import sys, time, pickle
import qexp
from flint import fmpq
path = sys.argv[1]
ctx, names, conds, meta = qexp.load(path)
gen = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
zero = ctx.from_dict({}); one = zero + 1
PARS = {'h0', 'g0', 's0'}
for i_, a_ in enumerate(sys.argv):
    if a_ == '--pivot-vars':          # further variables allowed in pivots (they are then guards, not eliminated)
        PARS = PARS | set(sys.argv[i_ + 1].split(','))
SUFFIX = ''
for i_, a_ in enumerate(sys.argv):
    if a_ == '--suffix':
        SUFFIX = sys.argv[i_ + 1]
polys = [(st, f) for st, lab, f in conds]
guards = [gen['g0']] if 'g0' in gen else [gen['h0']]

def prim(f):
    if f.is_zero():
        return f
    c = f.content() if hasattr(f, 'content') else None
    from flint import fmpz
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f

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
    return prim(f)

def subs_lin(polys, v, cf, rest, pst=0):
    """v = -rest/cf, fraction-free"""
    iv = ix[v]
    out = []
    for st, f in polys:
        d = f.degrees()[iv]
        if d:
            cs = []
            for i in range(d + 1):
                cs.append(ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f.to_dict().items() if m[iv] == i}))
            acc = zero; mr = one
            pw = [one]
            for i in range(1, d + 1):
                pw.append(pw[-1] * cf)
            for i in range(d + 1):
                if not cs[i].is_zero():
                    acc = acc + cs[i] * mr * pw[d - i]
                mr = mr * (-rest)
            f = strip(acc)
            st = max(st, pst)
        if not f.is_zero():
            out.append((st, f))
    return out

def set_var(polys, v, val):
    imgs = list(ctx.gens()); imgs[ix[v]] = val
    out = []
    for st, f in polys:
        if f.degrees()[ix[v]]:
            f = strip(f.compose(*imgs))
        if not f.is_zero():
            out.append((st, f))
    return out

def dedupe(polys):
    seen = set(); out = []
    for st, f in polys:
        k = str(f)
        if k not in seen:
            seen.add(k); out.append((st, f))
    return out

t0 = time.time()
CLS = 'asn' if '--with-a' in sys.argv else 'sn'
unknown = [n for n in names if n[0] in CLS and n not in PARS]
vkey = lambda n: (int(''.join(ch for ch in n if ch.isdigit())) + (2 if n[0] == 's' else 0) + (0 if n[0] != 'a' else 0), n)
if '--high-first' in sys.argv:
    _vk = vkey
    vkey = lambda n: (-_vk(n)[0], n)
log = []
changed = True
while changed:
    changed = False
    polys = dedupe(polys)
    # a condition that is (guard-free) a single variable times parameters: variable = 0
    for v in sorted(unknown, key=vkey):
        iv = ix[v]
        best = None
        for st, f in polys:
            if f.degrees()[iv] != 1:
                continue
            cf = f.derivative(iv)
            if any(dd > 0 and names[i] not in PARS for i, dd in enumerate(cf.degrees())):
                continue
            if best is None or len(f) < len(best[0]):
                best = (f, cf, st)
        if best is None:
            continue
        f, cf, st = best
        rest = f - gen[v] * cf
        fac = [q for q, e in cf.factor()[1]]
        for q in fac:
            if not any((q - u).is_zero() or (q + u).is_zero() for u in guards):
                guards.append(q)
        polys = [(s_, f_) for s_, f_ in polys if f_ is not f]
        polys = subs_lin(polys, v, cf, rest, st)
        unknown.remove(v)
        log.append((v, st, cf, rest))
        print('eliminated %s (stage-%d condition, %d terms): pivot %s; %d conditions left, max terms %d (%.1fs)'
              % (v, st, len(f), cf.factor(), len(polys), max([len(f_) for s_, f_ in polys] or [0]), time.time() - t0), flush=True)
        changed = True
        break
polys = dedupe(polys)
print('GUARDS:', [str(u) for u in guards])
print('left: %d conditions; unknowns still present: %s' % (len(polys), [v for v in unknown if any(f.degrees()[ix[v]] for st, f in polys)]))
out = path.replace('.json', '_elim%s%s.txt' % ('A' if '--with-a' in sys.argv else '', SUFFIX))
with open(out, 'w') as fh:
    fh.write('NAMES ' + ','.join(names) + '\n')
    fh.write('GUARDS ' + ' ; '.join(str(u) for u in guards) + '\n')
    for v, st, cf, rest in log:
        fh.write('PIVOT %s %d ; %s ; %s\n' % (v, st, cf, rest))
    for st, f in polys:
        fh.write('COND %d %s\n' % (st, f))
print('saved', out, flush=True)
for st, f in polys:
    print('  stage %d: %d terms, total degree %d, degrees %s' % (st, len(f), f.total_degree(), {n: d for n, d in zip(names, f.degrees()) if d}))
