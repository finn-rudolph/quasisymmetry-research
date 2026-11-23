"""Opus panelist, round-10 panel, light check for Route 1 (container curve E_T, lifted branch by branch).

Carry CORE10's stage-9 sheet along M70's Newton branch of E_T and evaluate CORE10's informative stage-10 rows on it.
Input: a branch pickle of swarm/M70/et_newton.py (keys p, P0 = (h0, g0, s0), K, X = coefficient lists of the series
e3_1, e3_2, e3_3, e4_2, e4_4, w0..w3, g, s in t = h - h0). Identification of the two engines (M70 REVIEW verdict 3):
nr2 = -e3_3 - 2 h s, ni2 = -e3_1.
 1. t = 0: solve core[0..4] with nr2, ni2 fixed (msolve through m40_point.solve_points): CORE10's jet at the E_T point.
 2. Newton in F_p[[t]] for (s1v, s2v, nr3) on three of core[0..4] whose 3x3 Jacobian is invertible at t = 0.
 3. Check that the other two of core[0..4] vanish mod t^K (the E_T branch lies on CORE10's stage-9 variety: a
    second-engine test along the curve, not only at the point).
 4. Evaluate core[5], core[6], core[8], core[9], core[17] along the branch (valuations, times).
Run from the root of a scratch copy (git archive) with PYTHONPATH there; writes only an msolve file in $OPUS_TMP.
usage: branch_core10.py PICKLE [K]
Last updated 2026-11-22 20:30 by the Opus panelist (Claude Opus 5.5)
"""
import sys, os, time, pickle, itertools
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
import m46lib
import m40_point as mp
from flint import nmod_poly, nmod_mpoly_ctx, Ordering, nmod_mat

t00 = time.time()
B = pickle.load(open(sys.argv[1], 'rb'))
p, (h0, g0, s0) = B['p'], B['P0']
K = int(sys.argv[2]) if len(sys.argv) > 2 else B['K']
ser = {n: nmod_poly(B['X'][n][:K], p) for n in B['X']}
hser = nmod_poly([h0, 1], p)
nr2 = -ser['e3_3'] - 2 * hser.mul_low(ser['s'], K)
ni2 = -ser['e3_1']
nr2 = nmod_poly(nr2.coeffs()[:K], p); ni2 = nmod_poly(ni2.coeffs()[:K], p)
core = m46lib.load_core('stage10')
XN = list(m46lib.X)                       # s1v, s2v, nr2, nr3, ni2
print('branch %s mod %d, K = %d; CORE10 loaded (%.1fs)' % ((h0, g0, s0), p, K, time.time() - t00), flush=True)


def c0(f):
    return int(f[0]) if f.degree() >= 0 else 0


# 1. CORE10's jet at t = 0
a0, b0 = c0(nr2), c0(ni2)
C = nmod_mpoly_ctx.get(tuple(XN), p, Ordering.degrevlex)
G = dict(zip(XN, C.gens()))


def at(q):
    d = {}
    for e, v in q.items():
        c = sum(cc * pow(h0, k[0], p) * pow(g0, k[1], p) * pow(s0, k[2], p) for k, cc in v.items()) % p
        if c:
            d[tuple(e)] = (d.get(tuple(e), 0) + c) % p
    return C.from_dict({k: v for k, v in d.items() if v})


st, orbits = mp.solve_points([at(q) for q in core[:5]] + [G['nr2'] - a0, G['ni2'] - b0], XN, p,
                             os.path.join(os.environ.get('OPUS_TMP', '/tmp'), 'opus_bc_%d.ms' % os.getpid()), threads=1)
rat = [ob for ob in orbits if ob.deg == 1]
print('CORE10 at t=0 with nr2=%d, ni2=%d: %s, %d point(s), rational %d (%.1fs)'
      % (a0, b0, st, sum(o.deg for o in orbits), len(rat), time.time() - t00), flush=True)
assert len(rat) == 1 and sum(o.deg for o in orbits) == 1, 'CORE10 jet not unique'
y0 = {n: int(str(rat[0].coords[n])) for n in XN}
print('  CORE10 jet:', y0, flush=True)


# series evaluator for CORE10 polynomials {x-exponent (5): {param-exponent (3): c}}
class Ev:
    def __init__(self, k, X):
        self.k, self.X, self.pw, self.pm, self.xm = k, X, {}, {}, {}

    def power(self, n, e):
        key = (n, e)
        if key not in self.pw:
            if e == 0:
                self.pw[key] = nmod_poly([1], p)
            elif e == 1:
                self.pw[key] = self.X[n]
            else:
                self.pw[key] = self.power(n, e // 2).mul_low(self.power(n, e - e // 2), self.k)
        return self.pw[key]

    def parmon(self, a):
        if a not in self.pm:
            self.pm[a] = self.power('h0', a[0]).mul_low(self.power('g0', a[1]), self.k).mul_low(self.power('s0', a[2]), self.k)
        return self.pm[a]

    def xmon(self, e):
        if e not in self.xm:
            acc = nmod_poly([1], p)
            for n, k_ in zip(XN, e):
                if k_:
                    acc = acc.mul_low(self.power(n, k_), self.k)
            self.xm[e] = acc
        return self.xm[e]

    def __call__(self, q):
        tot = nmod_poly([], p)
        for e, v in q.items():
            cf = nmod_poly([], p)
            for a, c in v.items():
                c = c % p
                if c:
                    cf += c * self.parmon(tuple(a))
            e = tuple(e)
            tot += cf.mul_low(self.xmon(e), self.k) if any(e) else cf
        return nmod_poly(tot.coeffs()[:self.k], p)


def deriv(q, i):
    out = {}
    for e, v in q.items():
        if e[i]:
            e2 = list(e); e2[i] -= 1
            out[tuple(e2)] = {a: c * e[i] for a, c in v.items()}
    return out


def inv_series(f, k):
    g = nmod_poly([pow(c0(f), -1, p)], p); n = 1; two = nmod_poly([2], p)
    while n < k:
        n = min(2 * n, k)
        g = g.mul_low(two - f.mul_low(g, n), n)
    return g


UNK = [0, 1, 3]                            # s1v, s2v, nr3
choice = None
for trip in itertools.combinations(range(5), 3):
    J = [[0] * 3 for _ in range(3)]
    for r, j in enumerate(trip):
        for c, i in enumerate(UNK):
            J[r][c] = at(deriv(core[j], i))
    vals = {n: y0[n] for n in XN}
    Jm = nmod_mat([[int(str(mp.eval_poly(J[r][c], XN, {n: rat[0].coords[n] for n in XN}, rat[0].K, {})))
                    for c in range(3)] for r in range(3)], p)
    if Jm.rank() == 3:
        choice = trip
        break
others = [j for j in range(5) if j not in choice]
print('Newton on core%s for (s1v, s2v, nr3); test core%s (%.1fs)' % (list(choice), others, time.time() - t00), flush=True)
dcore = {(j, i): deriv(core[j], i) for j in choice for i in UNK}

X = {'h0': hser, 'g0': ser['g'], 's0': ser['s'], 'nr2': nr2, 'ni2': ni2,
     's1v': nmod_poly([y0['s1v']], p), 's2v': nmod_poly([y0['s2v']], p), 'nr3': nmod_poly([y0['nr3']], p)}
k = 1
tn = time.time()
while k < K:
    k2 = min(2 * k, K)
    Xk = {n: nmod_poly(v.coeffs()[:k2], p) for n, v in X.items()}
    ev = Ev(k2, Xk)
    Fv = [ev(core[j]) for j in choice]
    Jm = [[ev(dcore[(j, i)]) for i in UNK] for j in choice]
    M = [Jm[r] + [-Fv[r]] for r in range(3)]
    for c in range(3):
        piv = next(r for r in range(c, 3) if M[r][c].degree() >= 0 and c0(M[r][c]) % p)
        M[c], M[piv] = M[piv], M[c]
        inv = inv_series(M[c][c], k2)
        M[c] = [x.mul_low(inv, k2) for x in M[c]]
        for r in range(3):
            if r != c and M[r][c].degree() >= 0:
                f = M[r][c]
                M[r] = [x - f.mul_low(y, k2) for x, y in zip(M[r], M[c])]
    for c, n in zip(range(3), ['s1v', 's2v', 'nr3']):
        X[n] = nmod_poly((X[n] + M[c][3]).coeffs()[:k2], p)
    k = k2
    if k >= 1024:
        print('  precision %d (%.1fs)' % (k, time.time() - tn), flush=True)
print('sheet lifted to t^%d in %.1fs' % (K, time.time() - tn), flush=True)
te = time.time()
ev = Ev(K, X)
res = {j: ev(core[j]) for j in range(5)}
for j in range(5):
    r = res[j]
    print('  core[%d] mod t^%d: %s' % (j, K, 'ZERO' if r.degree() < 0 else 'nonzero, valuation %d'
                                      % next(i for i, c in enumerate(r.coeffs()) if int(c))), flush=True)
print('stage-9 residuals evaluated (%.1fs)' % (time.time() - te), flush=True)
for j in (8, 5, 9, 6, 17):
    te = time.time()
    r = ev(core[j])
    nz = [i for i, c in enumerate(r.coeffs()) if int(c)]
    print('  core[%d] (%d terms) along the branch: valuation %s, value at t=0: %d (%.1fs)'
          % (j, sum(len(v) for v in core[j].values()), nz[0] if nz else 'inf', c0(r), time.time() - te), flush=True)
print('total %.1fs' % (time.time() - t00))
