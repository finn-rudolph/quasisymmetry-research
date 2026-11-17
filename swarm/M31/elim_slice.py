"""Numeric slice: eliminate every variable that occurs linearly with a CONSTANT coefficient in some condition, in
passes by stage (pass w uses only pivots of stage <= w, w = first stage .. L), so that after pass w the conditions of
stage <= w are exactly equivalent to the raw conditions of stage <= w.  A condition that receives a substitution from
a pivot of stage w gets the stage max(own, w).  Saves <dump>_slice.pkl: {'names', 'by_pass': {w: [(stage, poly str)]}}.
usage: elim_slice.py <dump.json> [first pass stage, default 9]"""
import sys, time, pickle
import qexp
from flint import fmpq, fmpz
path = sys.argv[1]
w0 = int(sys.argv[2]) if len(sys.argv) > 2 else 9
ctx, names, conds, meta = qexp.load(path)
L = meta['L']
gen = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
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
    return (-int(''.join(ch for ch in n if ch.isdigit())), n)
def dedupe(polys):
    seen = {}; 
    for st, f in polys:
        if f.is_zero():
            continue
        k = str(f)
        if k not in seen or st < seen[k][0]:
            seen[k] = (st, f)
    return list(seen.values())
t0 = time.time()
elim = []
by_pass = {}
for w in range(w0, L + 1):
    changed = True
    while changed:
        changed = False
        polys = dedupe(polys)
        for v in sorted(names, key=vkey):
            iv = ix[v]
            best = None
            for st, f in polys:
                if st > w or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if not cf.is_constant():
                    continue
                if best is None or (st, len(f)) < (best[0], len(best[1])):
                    best = (st, f, cf)
            if best is None:
                continue
            st0, f, cf = best
            c0 = cf.coeffs()[0]
            expr = (gen[v] * cf - f) * fmpq(c0.q, c0.p)
            imgs = list(ctx.gens()); imgs[iv] = expr
            new = []
            for st, f2 in polys:
                if f2 is f:
                    continue
                if f2.degrees()[iv]:
                    f2 = prim(f2.compose(*imgs))
                    st = max(st, st0)
                if not f2.is_zero():
                    new.append((st, f2))
            polys = new
            elim.append((v, st0))
            changed = True
            break
    polys = dedupe(polys)
    by_pass[w] = [(st, str(f)) for st, f in polys if st <= w]
    sub = [(st, f) for st, f in polys if st <= w]
    left = sorted(set(n for st, f in sub for n, d in zip(names, f.degrees()) if d), key=lambda n: names.index(n))
    print('pass %d: eliminated so far %d variables; conditions of stage <= %d: %d in %s; max terms %d, max degree %d (%.1fs)'
          % (w, len(elim), w, len(sub), left, max([len(f) for st, f in sub] or [0]), max([f.total_degree() for st, f in sub] or [0]), time.time() - t0), flush=True)
print('eliminated (variable, stage of the pivot):', elim)
pickle.dump(dict(names=names, by_pass=by_pass, elim=elim, polys=by_pass[L]), open(path.replace('.json', '_slice.pkl'), 'wb'))
