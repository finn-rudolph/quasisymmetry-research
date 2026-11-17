"""Nonlinear check for any M (cf. f4_check.py): impose on random perturbation data ALL linear relations that the
staircase elimination (rows solved for sig_r / nr_r only, never for ni_r) yields below a given offset, then compare the
exact nonlinear Taylor coefficients of the five equations with the linear table.
Usage: f6_check_auto.py pickle j seed maxoff      (relations from rows with offset + shift <= maxoff are imposed)"""
import sys, pickle, random
from fractions import Fraction as Fr
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq_poly, fmpq, Ordering
from f0lib import load, Stair
fn = sys.argv[1]; jj = int(sys.argv[2]); seed = int(sys.argv[3]); maxoff = int(sys.argv[4])
random.seed(seed)
D = pickle.load(open(fn, 'rb'))
rn, C, M = D['rn'], D['C'], D['M']
T = jj + C + 6
def rnd():
    return Fr(random.randint(-9, 9) or 1, random.randint(1, 5))
vals = {v: rnd() for v in rn}
vals['j'] = Fr(jj)
def ev(pd):
    tot = Fr(0)
    for mon, co in pd.items():
        t = Fr(int(co.p), int(co.q))
        for v, e in zip(rn, mon):
            if e:
                t *= vals[v] ** int(e)
        tot += t
    return tot
# ---- linear relations (symbolic), then numeric
sd, rows, extra = load(fn)
eqs = ['R1_im', 'T11_im', 'T11_re', 'D11_re', 'D11_im']
shift = dict(zip(eqs, [0, 0, 0, 0, 1]))
St = Stair(sd, rows)
def rank(u):
    kind = 0 if u.startswith('ni') else (2 if u.startswith('sig') else 1)
    return (int(u[3:]) if u.startswith('sig') else int(u[2:]), kind)
order = sorted(((o + shift[nm], eqs.index(nm), nm, o) for (nm, o) in rows), key=lambda t: t[:2])
used = []
for _, _, nm, o in order:
    if o + shift[nm] > maxoff:
        break
    lf = St.row(nm, o)
    cand = [u for u in lf if not u.startswith('ni')]
    if not cand:
        continue
    u = max(cand, key=rank)
    if rank(u)[0] > C - 1:
        continue
    St.solve(lf, u, '%s[j%+d]' % (nm, o)); used.append('%s[j%+d]->%s' % (nm, o, u))
subsn = {sd[v]: sp.Rational(vals[v].numerator, vals[v].denominator) for v in rn}
U = {}
for r in range(C + 1):
    for nmu in ('sig%d', 'nr%d', 'ni%d'):
        U[nmu % r] = rnd()
for u, rel in St.sub.items():
    tot = Fr(0)
    for v, c in rel.items():
        cv = sp.Rational(sp.cancel(c).subs(subsn))
        tot += Fr(int(cv.p), int(cv.q)) * U[v]
    U[u] = tot
# fixed point: relations may refer to unknowns that are themselves solved (Stair keeps them back-substituted)
abg = [ev(x) for x in D['a']]
abg = abg + [rnd() for _ in range(T + 1 - len(abg))]
h0 = vals['h0']
a1 = abg[1]; pim = -a1 - h0
def P(c):
    return fmpq_poly([fmpq(x.numerator, x.denominator) for x in c])
def tr(pz, n=T):
    return fmpq_poly(pz.coeffs()[:n + 1] or [0])
def inv(pz, n=T):
    c = [Fr(int(x.p), int(x.q)) for x in pz.coeffs()] + [Fr(0)] * (n + 1)
    b = [1 / c[0]]
    for m in range(1, n + 1):
        b.append(-sum(c[q] * b[m - q] for q in range(1, m + 1)) / c[0])
    return P(b)
a = P(abg[:T + 1])
def build(pert):
    mre = [Fr(1), Fr(-1)] + [Fr(0)] * (T - 1); mim = [Fr(0), pim] + [Fr(0)] * (T - 1)
    s = [Fr(0)] * (T + 1)
    if pert:
        for r in range(C + 1):
            mre[jj + 2 + r] += U['nr%d' % r]; mim[jj + 2 + r] += U['ni%d' % r]; s[jj + r] += U['sig%d' % r]
    mre, mim, s = P(mre), P(mim), P(s)
    den = inv(tr(mre * mre + mim * mim))
    dre, dim = mre.derivative(), mim.derivative()
    pre = tr(tr(dre * mre + dim * mim) * den); pimg = tr(tr(dim * mre - dre * mim) * den)
    ia2 = inv(tr(P([Fr(1)]) + a * a))
    ad = a.derivative()
    k = tr(tr(a * ad) * ia2) - pre
    h = -tr(ad * ia2) - pimg
    g = tr(tr(2 * tr(k * a).derivative() + 4 * tr(k * h) - 4 * tr(tr(k * k + h * h) * a) - 4 * tr(k * s)) * ia2)
    return k, h, g
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
EQ = {nm: ctx.from_dict(d['polys'][nm]) for nm in eqs}
def evalall(k, h, g):
    ser = {}
    for b, f in (('k', k), ('h', h), ('a', a), ('g', g)):
        cur = f
        for i in range(5):
            ser['%s%d' % (b, i)] = cur
            cur = cur.derivative()
    out = {}
    for nm, f in EQ.items():
        acc = fmpq_poly([0]); pw = {}
        for mon, co in f.to_dict().items():
            t = fmpq_poly([co])
            for v, e in zip(names, mon):
                if e:
                    if (v, e) not in pw:
                        r = fmpq_poly([1])
                        for _ in range(e):
                            r = tr(r * ser[v])
                        pw[(v, e)] = r
                    t = tr(t * pw[(v, e)])
            acc = acc + t
        out[nm] = [Fr(int(x.p), int(x.q)) for x in acc.coeffs()] + [Fr(0)] * (T + 1)
    return out
pv = evalall(*build(True))
def uname(ix):
    return ('sig%d' if ix % 3 == 0 else ('nr%d' if ix % 3 == 1 else 'ni%d')) % (ix // 3)
print('M = %d, j = %d, seed %d, relations imposed up to offset %d: %s' % (M, jj, seed, maxoff, ' '.join(used)))
for nm in eqs:
    e, L = D['res'][nm]
    first_diff = None; first_nz = None
    for r in range(C + 1):
        o = jj + e + r
        if o < 0:
            continue
        pred = sum(ev(v) * U[uname(ix)] for ix, v in L[r].items())
        got = pv[nm][o]
        if first_nz is None and got != 0:
            first_nz = o - jj
        if got != pred and first_diff is None:
            first_diff = o - jj
    print('  %-7s first non-zero order j%s;  linear table exact below order %s' % (
        nm, ('%+d' % first_nz) if first_nz is not None else ' > j%+d' % (e + C),
        ('j%+d = 2j%+d' % (first_diff, first_diff - jj)) if first_diff is not None else '(all orders to j%+d agree)' % (e + C)))
