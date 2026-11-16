"""Fuchsian (indicial) analysis of the LINEARISED line system (levels 1 and 3: R1, T11, D11 of M25, exact polynomials in
the jets of (k, h, a, g)) at the AXIS CROSSING x0 (a(x0) = 0) of a SYMMETRIC background.

Variables.  m := u_c on l (complex), c_1 = (1 - i a)/m, pi = m'/m, lambda = c_1'/c_1 = -i a'/(1 - i a) - pi,
s = strain: (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s.   Symmetric  <=>  m'' = 0 and s = 0 (a(x) free).
Background (X = x - x0): m = 1 + p X, p = -1 + i p_i (k(x0) = 1), a = a_1 X + a_2 X^2 + ..., s = 0;
   h0 = -a_1 - p_i, g0 = 2 a_1 + 4 h0.
Perturbation: m -> m + eps N, s -> eps sigma (a unchanged), N = sum_r n_r X^(j+2+r), sigma = sum_r sig_r X^(j+r),
with a SYMBOLIC integer j.  delta pi = (N/m)', delta lambda = -delta pi,
   (1 + a^2) delta g = 2 (a dk)' + 4 (h dk + k dh) - 8 (k dk + h dh) a - 4 k sigma.
Output: for each equation the coefficients of the lowest powers of X of its linearisation: linear forms in the unknowns
(sig_r, Re n_r, Im n_r) with coefficients in Q[j]."""
import sys, pickle, time, random
from fractions import Fraction as Fr
from flint import fmpq_mpoly_ctx, fmpq_poly, fmpq, Ordering

T = int(sys.argv[1]) if len(sys.argv) > 1 else 10          # background series order
C = int(sys.argv[2]) if len(sys.argv) > 2 else 2           # number of subleading perturbation coefficients kept
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
h0 = Fr(sys.argv[4]) if len(sys.argv) > 4 else Fr(3)
g0 = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(5)
random.seed(seed)

# ---------- truncated rational power series in X: lists of Fraction of length T+1 ----------
def smul(a, b, n=None):
    n = T if n is None else n
    out = [Fr(0)] * (n + 1)
    for i, x in enumerate(a):
        if x == 0 or i > n:
            continue
        for jx, y in enumerate(b):
            if i + jx > n:
                break
            if y:
                out[i + jx] += x * y
    return out
def sadd(a, b, sb=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + sb * (b[i] if i < len(b) else 0) for i in range(n)]
def sscale(a, c):
    return [c * x for x in a]
def sder(a):
    return [a[i] * i for i in range(1, len(a))] + [Fr(0)]
def sinv(a, n=None):
    n = T if n is None else n
    b = [Fr(1) / a[0]]
    for m in range(1, n + 1):
        s = sum(a[jx] * b[m - jx] for jx in range(1, m + 1) if jx < len(a))
        b.append(-s / a[0])
    return b
ONE = [Fr(1)] + [Fr(0)] * T
ZERO = [Fr(0)] * (T + 1)
# complex series = pairs
def cmul(A, B):
    return (sadd(smul(A[0], B[0]), smul(A[1], B[1]), -1), sadd(smul(A[0], B[1]), smul(A[1], B[0])))
def cinv(A):
    d = sinv(sadd(smul(A[0], A[0]), smul(A[1], A[1])))
    return (smul(A[0], d), sscale(smul(A[1], d), -1))

# ---------- background ----------
a1 = g0 / 2 - 2 * h0
pim = h0 - g0 / 2
a = [Fr(0), a1] + [Fr(random.randint(-9, 9), random.randint(1, 5)) for _ in range(T - 1)]
ms = ([Fr(1), Fr(-1)] + [Fr(0)] * (T - 1), [Fr(0), pim] + [Fr(0)] * (T - 1))          # m = 1 + p X
mu = (ONE, sscale(a, -1))                                                               # 1 - i a
ad = sder(a)
lam_a = cmul((ZERO, sscale(ad, -1)), cinv(mu))                                         # -i a'/(1 - i a)
pi = cmul((sder(ms[0]), sder(ms[1])), cinv(ms))
lam = (sadd(lam_a[0], pi[0], -1), sadd(lam_a[1], pi[1], -1))
k, h = lam
ka = smul(k, a)
num = sadd(sadd(sscale(sder(ka), 2), sscale(smul(k, h), 4)), sscale(smul(sadd(smul(k, k), smul(h, h)), a), -4))
ia2 = sinv(sadd(ONE, smul(a, a)))
g = smul(num, ia2)
print('background: h0 = %s, g0 = %s, a1 = %s, p_i = %s;  k(0) = %s, h(0) = %s, g(0) = %s' % (h0, g0, a1, pim, k[0], h[0], g[0]))
bg = {'k': k, 'h': h, 'a': a, 'g': g}
def jets(f, n):
    out = [f]
    for _ in range(n):
        out.append(sder(out[-1]))
    return out
J = {b: jets(bg[b], 4) for b in 'khag'}

# ---------- the polynomials ----------
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
EQ = {nm: ctx.from_dict(d['polys'][nm]) for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im')}
def toser(x):
    return fmpq_poly([fmpq(c.numerator, c.denominator) for c in x])
def trunc(pz, n=None):
    n = T if n is None else n
    co = pz.coeffs()[:n + 1]
    return fmpq_poly(co) if co else fmpq_poly([0])
bgser = {}
for b in 'khag':
    for i in range(5):
        bgser['%s%d' % (b, i)] = toser(J[b][i])
def eval_series(f):
    """value of the polynomial f at the background jets, as a truncated series (fmpq_poly)"""
    out = fmpq_poly([0])
    pw = {}
    for mon, co in f.to_dict().items():
        t = fmpq_poly([co])
        for v, e in zip(names, mon):
            if e:
                key = (v, e)
                if key not in pw:
                    base = bgser[v]
                    r = fmpq_poly([1])
                    for _ in range(e):
                        r = trunc(r * base)
                    pw[key] = r
                t = trunc(t * pw[key])
        out = out + t
    return out
t0 = time.time()
for nm, f in EQ.items():
    v = eval_series(f)
    co = v.coeffs()
    # the top derivative jets lose accuracy: jets of order i are exact to order T - i only
    print('  background check %-7s: first coefficients %s (exact through order ~T-4)' % (nm, [str(c) for c in co[:T - 4]]), flush=True)
print('background evaluated (%.1fs)' % (time.time() - t0), flush=True)

# ---------- linear forms with coefficients in Q[j] and j-series ----------
NU = 3 * (C + 1)                      # unknowns: sig_r, Re n_r, Im n_r
jv = fmpq_poly([0, 1])
def lzero():
    return {}
def ladd(A, B, sb=1):
    out = dict(A)
    for kx, v in B.items():
        out[kx] = out.get(kx, fmpq_poly([0])) + (v if sb == 1 else v * sb)
    return {kx: v for kx, v in out.items() if v != 0}
def lscale(A, c):
    return {kx: v * c for kx, v in A.items() if (v * c) != 0}
class JS:
    """sum_r L_r X^(j + e + r), r = 0..C, L_r linear forms in the unknowns over Q[j]"""
    def __init__(self, e, L):
        self.e = e; self.L = L
    def mulser(self, b):
        """multiply by a rational series b (list of Fraction)"""
        out = []
        for r in range(C + 1):
            acc = {}
            for t in range(r + 1):
                if t < len(b) and b[t] != 0:
                    acc = ladd(acc, lscale(self.L[r - t], fmpq(b[t].numerator, b[t].denominator)))
            out.append(acc)
        return JS(self.e, out)
    def der(self):
        return JS(self.e - 1, [lscale(self.L[r], jv + (self.e + r)) for r in range(C + 1)])
    def shift_to(self, e):
        """re-express with a smaller leading exponent e <= self.e (pads with zeros)"""
        dlt = self.e - e
        assert dlt >= 0
        return JS(e, ([{}] * dlt + self.L)[:C + 1])
def jadd(A, B, sb=1):
    e = min(A.e, B.e)
    A2, B2 = A.shift_to(e), B.shift_to(e)
    return JS(e, [ladd(A2.L[r], B2.L[r], sb) for r in range(C + 1)])
def unit(ix):
    return {ix: fmpq_poly([1])}
# N = sum n_r X^(j+2+r) (complex), sigma = sum sig_r X^(j+r)
Nre = JS(2, [unit(3 * r + 1) for r in range(C + 1)])
Nim = JS(2, [unit(3 * r + 2) for r in range(C + 1)])
sig = JS(0, [unit(3 * r) for r in range(C + 1)])
# delta pi = (N/m)' ;  1/m = minv (complex series)
minv = cinv(ms)
Qre = jadd(Nre.mulser(minv[0]), Nim.mulser(minv[1]), -1)
Qim = jadd(Nre.mulser(minv[1]), Nim.mulser(minv[0]))
dpi_re, dpi_im = Qre.der(), Qim.der()
dk = JS(dpi_re.e, [lscale(L, fmpq(-1)) for L in dpi_re.L])
dh = JS(dpi_im.e, [lscale(L, fmpq(-1)) for L in dpi_im.L])
# (1 + a^2) dg = 2 (a dk)' + 4 (h dk + k dh) - 8 (k dk + h dh) a - 4 k sigma
t1 = dk.mulser(a).der().mulser(sscale(ONE, 2))
t2 = jadd(dk.mulser(sscale(h, 4)), dh.mulser(sscale(k, 4)))
t3 = jadd(dk.mulser(sscale(smul(k, a), -8)), dh.mulser(sscale(smul(h, a), -8)))
t4 = sig.mulser(sscale(k, -4))
dg = jadd(jadd(jadd(t1, t2), t3), t4).mulser(ia2)
pert = {'k': dk, 'h': dh, 'g': dg}
def pjets(q, n):
    out = [q]
    for _ in range(n):
        out.append(out[-1].der())
    return out
PJ = {b: pjets(pert[b], 4) for b in 'khg'}
res = {}
for nm, f in EQ.items():
    tot = None
    for b in 'khg':
        for i in range(5):
            v = '%s%d' % (b, i)
            df = f.derivative(names.index(v))
            if df.is_zero():
                continue
            cs = eval_series(df)
            cl = [Fr(int(c.p), int(c.q)) for c in cs.coeffs()]
            term = PJ[b][i].mulser(cl)
            tot = term if tot is None else jadd(tot, term)
    res[nm] = tot
    print('%s: leading exponent j%+d' % (nm, tot.e))
    for r in range(C + 1):
        L = tot.L[r]
        print('   X^(j%+d):' % (tot.e + r), {('sig%d' % (ix // 3) if ix % 3 == 0 else ('nr%d' % (ix // 3) if ix % 3 == 1 else 'ni%d' % (ix // 3))): str(v) for ix, v in sorted(L.items())})
pickle.dump({'T': T, 'C': C, 'h0': str(h0), 'g0': str(g0), 'res': {nm: (q.e, [{ix: [str(c) for c in v.coeffs()] for ix, v in L.items()} for L in q.L]) for nm, q in res.items()}},
            open('swarm/M27/runs/fuchs_%s_%s_seed%d.pkl' % (str(h0).replace('/', 'o'), str(g0).replace('/', 'o'), seed), 'wb'))
print('done (%.1fs)' % (time.time() - t0))
