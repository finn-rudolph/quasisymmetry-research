"""Independent check of the leading coefficients of fx2_fuchs_sym.py (Lemma F), INCLUDING the nonlinear terms:
exact rational series.  Take the symmetric background (m = 1 + pX, a(X) random, s = 0) and the perturbed data
m = 1 + pX + n0 X^(j+2) + n1 X^(j+3), s = sig0 X^j + sig1 X^(j+1) for a numeric j, build (k, h, g) from the exact
(nonlinear) relations, evaluate R1, T11, D11 (M25's polynomials) and compare the lowest coefficients with the formulas."""
import sys, pickle, random
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpq_poly, fmpq, Ordering
jj = int(sys.argv[1]) if len(sys.argv) > 1 else 4
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
random.seed(seed)
T = jj + 8
def rnd():
    return Fr(random.randint(-9, 9) or 1, random.randint(1, 5))
h0, g0 = rnd(), rnd()
a1 = g0 / 2 - 2 * h0; pim = h0 - g0 / 2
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
a = P([Fr(0), a1] + [rnd() for _ in range(T - 1)])
n0 = (rnd(), rnd()); n1 = (rnd(), rnd()); sig0, sig1 = rnd(), rnd()
STAGE2 = len(sys.argv) > 3 and sys.argv[3] == '2'
if STAGE2:
    sig0 = Fr(0); n0 = (Fr(0), n0[1])
def build(pert):
    mre = [Fr(1), Fr(-1)] + [Fr(0)] * (T - 1); mim = [Fr(0), pim] + [Fr(0)] * (T - 1)
    s = [Fr(0)] * (T + 1)
    if pert:
        mre[jj + 2] += n0[0]; mim[jj + 2] += n0[1]; mre[jj + 3] += n1[0]; mim[jj + 3] += n1[1]
        s[jj] = sig0; s[jj + 1] = sig1
    mre, mim, s = P(mre), P(mim), P(s)
    den = inv(tr(mre * mre + mim * mim))
    # pi = m'/m
    dre, dim = mre.derivative(), mim.derivative()
    pre = tr(tr(dre * mre + dim * mim) * den); pimg = tr(tr(dim * mre - dre * mim) * den)
    # -i a'/(1 - i a) = -i a' (1 + i a)/(1 + a^2) = (a a' - i a')/(1 + a^2)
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
bgv = evalall(*build(False))
for nm in EQ:
    assert all(c == 0 for c in bgv[nm][:T - 4]), nm
pv = evalall(*build(True))
j = jj
nr0, ni0 = n0
pred = {
 ('R1_im', j - 1): 4 * (16 * h0 + g0) * j * sig0,
 ('T11_re', j - 2): 16 * g0 * (64 * h0**2 - 8 * h0 * g0 - 1) * j * (j - 1) * sig0 + 32 * g0 * h0 * j * (j - 1) * (j + 1) * (j + 2) * nr0,
 ('T11_im', j - 2): 64 * g0 * h0 * j * (j - 1) * sig0,
 ('D11_re', j - 2): 16 * g0 * j * (j - 1) * (16 * j * h0**2 - 4 * j * h0 * g0 + 16 * h0**2 - h0 * g0 - 1) * sig0 + 32 * g0 * h0 * j * (j - 1) * (j + 1) * (j + 2) * nr0,
 ('D11_im', j - 3): -64 * g0 * h0 * j * (j - 1) * (j - 2) * sig0,
}
if STAGE2:
    pred = {
     ('R1_im', j): 4 * (8 * h0 + g0) * (j + 1) * (j + 2) * ni0 + 4 * (16 * h0 + g0) * (j + 1) * sig1,
     ('D11_im', j - 2): -32 * g0 * h0 * (j - 1) * j * (j + 1) * (j + 2) * ni0 - 64 * g0 * h0 * (j - 1) * j * (j + 1) * sig1,
    }
ok = True
print('j = %d, h0 = %s, g0 = %s (a1 = %s)' % (j, h0, g0, a1))
for nm in EQ:
    low = next((i for i, c in enumerate(pv[nm]) if c != 0), None)
    print('  %-7s lowest non-zero order X^%s (j%+d)' % (nm, low, low - j))
for (nm, e), val in pred.items():
    if e < 0:
        continue                      # void entry (negative power of X)
    got = pv[nm][e]
    lower = all(c == 0 for c in pv[nm][:e])
    good = (got == val) and lower
    ok &= good
    print('  %-7s X^(j%+d): predicted %s, exact nonlinear value %s, lower orders zero: %s  %s' % (nm, e - j, val, got, lower, 'OK' if good else 'MISMATCH'))
# second-order relations with sig0 = 0? (checked in a separate run with sig0 = 0, nr0 = 0)
print('ALL OK' if ok else 'FAILED')
