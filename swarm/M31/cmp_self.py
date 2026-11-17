"""consistency of qexp.py with itself: raw conditions exported at a numeric point against the symbolic export
specialised at that point: per-stage and cumulative Q-spans (exact ranks mod a large prime).
usage: cmp_self.py <symbolic dump.json> h0 g0 [s0]"""
import sys
from fractions import Fraction
import qexp
from flint import nmod_mat
P = 2147483629
ctx, names, conds, meta = qexp.load(sys.argv[1])
vals = {'h0': Fraction(sys.argv[2]), 'g0': Fraction(sys.argv[3])}
if len(sys.argv) > 4:
    vals['s0'] = Fraction(sys.argv[4])
E = qexp.QEng(meta['L'], str(vals['h0']), str(vals['g0']), str(vals.get('s0', 0)), n2zero=bool(int(meta.get('n2zero', 0))), verbose=False)
for w in range(5, meta['L'] + 1):
    E.solve_stage(w)
def modp(fr):
    return fr.numerator % P * pow(fr.denominator % P, -1, P) % P
rest = [n for n in names if n not in vals]
def vec_sym(f):
    d = {}
    for mon, co in f.to_dict().items():
        c = modp(Fraction(int(co.p), int(co.q)))
        key = []
        for n, e in zip(names, mon):
            if n in vals:
                c = c * pow(modp(vals[n]), e, P) % P
            else:
                key.append(e)
        key = tuple(key)
        d[key] = (d.get(key, 0) + c) % P
    return {k: v for k, v in d.items() if v}
def vec_num(f):
    d = {}
    for mon, co in f.to_dict().items():
        key = tuple(mon[E.ix[n]] for n in rest)
        d[key] = modp(Fraction(int(co.p), int(co.q)))
    return d
def rank(vs):
    mons = {}
    for v in vs:
        for k in v:
            mons.setdefault(k, len(mons))
    if not vs or not mons:
        return 0
    M = nmod_mat(len(vs), len(mons), P)
    for i, v in enumerate(vs):
        for k, c in v.items():
            M[i, mons[k]] = c
    return M.rank()
sym = {}; num = {}
for st, lab, f in conds:
    sym.setdefault(st, []).append(vec_sym(f))
for st, lab, f in E.conditions:
    num.setdefault(st, []).append(vec_num(f))
ok = True
cs, cn = [], []
for st in sorted(set(sym) | set(num)):
    a, b = sym.get(st, []), num.get(st, [])
    cs += a; cn += b
    r = (rank(a), rank(b), rank(a + b), rank(cs), rank(cn), rank(cs + cn))
    good = r[3] == r[4] == r[5]
    ok = ok and good
    print('stage %d: per stage (symbolic-specialised, numeric, union) = %s; cumulative = %s  %s' % (st, r[:3], r[3:], 'SAME' if good else 'DIFFERENT'))
print('CUMULATIVE SPANS EQUAL AT EVERY STAGE' if ok else 'MISMATCH')
