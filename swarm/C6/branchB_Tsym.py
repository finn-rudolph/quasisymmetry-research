"""Branch B general C: symbolic edge coefficients of T and T4 (Newton polygon at U = infinity).
Only the top U-degree part of each U_t-power is needed; computed with exact Poly arithmetic, full symbols."""
import sympy as sp, pickle, time
from jets2 import Dt
t0 = time.time()
d = pickle.load(open('swarm/C6/branchB_rel.pkl', 'rb')); R1 = pickle.load(open('swarm/C6/branchB_R1.pkl', 'rb'))
U, Us, Ut, Ust, Utt = sp.symbols('U_00 U_10 U_01 U_11 U_02')
DR1 = Dt(R1)
syms = sorted(set().union(*[e.free_symbols for e in (R1, DR1, d['e_tt'], d['e_st'], d['cod_b'])]) - {U, Us, Ut, Ust, Utt}, key=str)
gens = [Ust, Utt, Us, Ut, U] + syms
P_ = lambda e: sp.Poly(e, *gens, domain='ZZ')
def split(p, v):          # p = c1*v + c0
    i = gens.index(v); c1 = {}; c0 = {}
    for mon, co in p.terms():
        assert mon[i] <= 1
        (c1 if mon[i] else c0)[mon[:i] + (0,) + mon[i + 1:]] = co
    return sp.Poly(c1, *gens, domain='ZZ'), sp.Poly(c0, *gens, domain='ZZ')
ett, est, cb, r1, dr1 = [P_(e) for e in (d['e_tt'], d['e_st'], d['cod_b'], R1, DR1)]
a1, a0 = split(ett, Utt); s1, s0 = split(est, Ust)
def red(p):               # insert U_st = -s0/s1, U_tt = -a0/a1 (a1 = s1), multiplied by a1
    q, c0 = split(p, Ust) if any(m[0] for m in p.monoms()) else (P_(0), p)
    w, c0 = split(c0, Utt) if any(m[1] for m in c0.monoms()) else (P_(0), c0)
    return c0 * a1 - q * s0 - w * a0
A1, A0 = split(r1, Us)
res = {}
for nm, p in (('T', cb), ('T4', dr1)):
    r = red(p); print(nm, 'reduced relation terms', len(r.terms()), round(time.time() - t0, 1), flush=True)
    B1, B0 = split(r, Us)
    T = B0 * A1 - B1 * A0
    print(nm, 'terms', len(T.terms()), round(time.time() - t0, 1), flush=True)
    iu, it = gens.index(U), gens.index(Ut)
    top = {}
    for mon, co in T.terms():
        k = mon[it]
        if k not in top or mon[iu] > top[k][0]: top[k] = [mon[iu], {}]
        if mon[iu] == top[k][0]: top[k][1][mon] = co
    res[nm] = {k: (v[0], sp.Poly(v[1], *gens, domain='ZZ').as_expr().subs({U: 1, Ut: 1})) for k, v in top.items()}
    for k in sorted(res[nm]):
        print('  ', nm, 'U_t^%d: top U-degree %d, coefficient terms %d' % (k, res[nm][k][0], len(sp.Add.make_args(res[nm][k][1]))), flush=True)
pickle.dump(res, open('swarm/C6/branchB_Tsym.pkl', 'wb'))
