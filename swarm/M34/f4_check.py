"""Exact check of the linear table of f0_fuchs.py AND of the remainder orders on the full NONLINEAR equations (L13).

Data: symmetric background (m_s = 1 + pX, a(X), s = 0) with g vanishing to order M at x0 (pickle of f0_fuchs.py, numeric
values for the symbolic parameters), perturbed by N = sum_r n_r X^(j+2+r), s = sum_r sig_r X^(j+r) (r <= C) with random
rational coefficients, numeric j.  (k, h, g) are built from the exact nonlinear relations (1.1), (E0); M25's five
polynomials are evaluated as exact rational series; each coefficient X^(j+e+r) is compared with the linear form of the
table.  'stage' imposes the conclusions already known:
   0: nothing;  1: sig0 = 0;  2: sig0 = nr0 = 0;  3: also 2 sig1 = -(j+2) ni0, nr1 = h0 ni0  (M = 1).
Prints, per equation, the first order at which the nonlinear value differs from the linear prediction (the true order
of the remainder for these data).  Usage: f4_check.py pickle j seed stage"""
import sys, pickle, random
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpq_poly, fmpq, Ordering
fn = sys.argv[1]; jj = int(sys.argv[2]); seed = int(sys.argv[3]); stage = int(sys.argv[4])
random.seed(seed)
D = pickle.load(open(fn, 'rb'))
rn, C, M = D['rn'], D['C'], D['M']
T = jj + C + 6
def rnd():
    return Fr(random.randint(-9, 9) or 1, random.randint(1, 5))
vals = {v: rnd() for v in rn}
vals['j'] = Fr(jj)
if D.get('h0') is not None:
    vals['h0'] = Fr(D['h0'])
def ev(pd):
    tot = Fr(0)
    for mon, co in pd.items():
        t = Fr(int(co.p), int(co.q))
        for v, e in zip(rn, mon):
            if e:
                t *= vals[v] ** int(e)
        tot += t
    return tot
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
U = {}
for r in range(C + 1):
    U['sig%d' % r] = rnd(); U['nr%d' % r] = rnd(); U['ni%d' % r] = rnd()
if stage >= 1:
    U['sig0'] = Fr(0)
if stage >= 2:
    U['nr0'] = Fr(0)
if stage >= 3:
    U['sig1'] = -Fr(jj + 2, 2) * U['ni0']; U['nr1'] = h0 * U['ni0']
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
EQ = {nm: ctx.from_dict(d['polys'][nm]) for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im')}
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
kb, hb, gb = build(False)
gc = [Fr(int(x.p), int(x.q)) for x in gb.coeffs()] + [Fr(0)] * 8
assert all(gc[i] == 0 for i in range(M)) and gc[M] != 0, gc[:M + 1]
bgv = evalall(kb, hb, gb)
for nm in EQ:
    assert all(c == 0 for c in bgv[nm][:T - 4]), nm
pv = evalall(*build(True))
def uname(ix):
    return ('sig%d' if ix % 3 == 0 else ('nr%d' if ix % 3 == 1 else 'ni%d')) % (ix // 3)
print('M = %d, j = %d, stage %d, h0 = %s, g_M = %s, seed %d' % (M, jj, stage, h0, gc[M], seed))
ok = True
for nm in EQ:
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
        ('j%+d = 2j%+d' % (first_diff, first_diff - jj)) if first_diff is not None else '(all %d orders agree)' % (C + 1)))
