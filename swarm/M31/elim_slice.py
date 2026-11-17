"""Numeric slice: eliminate every variable that occurs linearly with a CONSTANT coefficient in some condition
(repeat); print what is left by stage.  usage: elim_slice.py <dump.json>"""
import sys, time, pickle
import qexp
from flint import fmpq, fmpz
path = sys.argv[1]
ctx, names, conds, meta = qexp.load(path)
gen = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
zero = ctx.from_dict({})
polys = [(st, f) for st, lab, f in conds]
def prim(f):
    if f.is_zero():
        return f
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f
def vkey(n):
    num = int(''.join(ch for ch in n if ch.isdigit()))
    return (-num, n)
t0 = time.time()
elim = []
changed = True
while changed:
    changed = False
    seen = set(); out = []
    for st, f in polys:
        k = str(f)
        if k not in seen and not f.is_zero():
            seen.add(k); out.append((st, f))
    polys = out
    for v in sorted(names, key=vkey):
        iv = ix[v]
        best = None
        for st, f in polys:
            if f.degrees()[iv] != 1:
                continue
            cf = f.derivative(iv)
            if not cf.is_constant():
                continue
            if best is None or len(f) < len(best[1]):
                best = (st, f, cf)
        if best is None:
            continue
        st0, f, cf = best
        expr = (gen[v] * cf - f) * (1 / cf.coefficient(0)) if False else (gen[v] * cf - f) * fmpq(cf.coeffs()[0].q, cf.coeffs()[0].p)
        imgs = list(ctx.gens()); imgs[iv] = expr
        new = []
        for st, f2 in polys:
            if f2 is f:
                continue
            if f2.degrees()[iv]:
                f2 = prim(f2.compose(*imgs))
            if not f2.is_zero():
                new.append((st, f2))
        polys = new
        elim.append((v, st0))
        changed = True
        break
print('eliminated (variable, stage of the pivot):', elim)
left = sorted(set(n for st, f in polys for n, d in zip(names, f.degrees()) if d), key=lambda n: names.index(n))
print('left: %d conditions in %s (%.1fs)' % (len(polys), left, time.time() - t0))
for st, f in polys:
    print('  stage %d: %d terms, total degree %d, degrees %s' % (st, len(f), f.total_degree(), {n: d for n, d in zip(names, f.degrees()) if d}))
pickle.dump(dict(names=names, polys=[(st, str(f)) for st, f in polys], elim=elim), open(path.replace('.json', '_slice.pkl'), 'wb'))
