"""Canonical fixed-support certificate of 1 in (chart B rows + guard*tt-1) on the line (h,g)=(h1+dh t, g1+dg t) mod P.
Support from Singular lift at a point (SUPP file).  Canonical solution: pivot columns of RREF at a random t*, non-pivot
unknowns = 0.  Evaluate at N points, reconstruct each coefficient as a rational function of t (EEA), report degrees.
usage: canon.py SUPPFILE h1 g1 dh dg N"""
import sys, json, random, time
from fractions import Fraction
from flint import nmod_mat, nmod_poly, nmod
P = 2147483647
t0 = time.time()
S = '/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M53/'
D = json.load(open(S + 'planeB_Q.json'))
V = D['vars']                      # h0 g0 a6v s1v s2v s5v nr3
supf, h1, g1, dh, dg, N = sys.argv[1], *map(int, sys.argv[2:7])
def red(c):
    f = Fraction(c); return f.numerator * pow(f.denominator, -1, P) % P
# rows: list of dict jetmono(6-tuple incl tt) -> list of (a,b,coef)
rows = []
for r in D['rows'] + [None]:
    terms = r['terms'] if r else D['guard']
    d = {}
    for e, c in terms.items():
        e = list(map(int, e.split(',')))
        jm = tuple(e[2:]) + ((1,) if r is None else (0,))
        d.setdefault(jm, []).append((e[0], e[1], red(c)))
    if r is None:
        d[(0,)*6] = [(0, 0, P - 1)]
    rows.append(d)
supp = [[] for _ in rows]
for l in open(supf):
    if l.startswith('SUPP'):
        _, i, e = l.split(None, 2)
        supp[int(i) - 1].append(tuple(int(v) for v in e.split(',')))
cols = [(i, m) for i in range(len(rows)) for m in supp[i]]
import os
ORD = os.environ.get('ORD', 'nat')
if ORD == 'rev': cols = cols[::-1]
elif ORD == 'degdesc': cols.sort(key=lambda c: -sum(c[1]))
elif ORD == 'degasc': cols.sort(key=lambda c: sum(c[1]))
elif ORD.startswith('rand'): random.Random(int(ORD[4:])).shuffle(cols)
print('order', ORD)
print('unknowns', len(cols), 'per cofactor', [len(s) for s in supp])
rowidx = {}
pattern = []          # per column: list of (rowmono, jm) to evaluate
for c, (i, m) in enumerate(cols):
    lst = []
    for jm in rows[i]:
        mono = tuple(a + b for a, b in zip(m, jm))
        if mono not in rowidx: rowidx[mono] = len(rowidx)
        lst.append((rowidx[mono], jm))
    pattern.append(lst)
nr = len(rowidx); one = rowidx.get((0,)*6)
print('equations', nr, 'nonzeros', sum(len(l) for l in pattern))
def evalrows(t):
    h = (h1 + dh * t) % P; g = (g1 + dg * t) % P
    hp = [1]; gp = [1]
    for _ in range(40): hp.append(hp[-1] * h % P); gp.append(gp[-1] * g % P)
    return [{jm: sum(c * hp[a] * gp[b] for a, b, c in lst) % P for jm, lst in d.items()} for d in rows]
def matrix(t):
    ev = evalrows(t)
    A = [[0] * len(cols) for _ in range(nr)]
    for c, (i, m) in enumerate(cols):
        for ri, jm in pattern[c]:
            A[ri][c] = ev[i][jm]
    return A
ts = random.Random(1).randrange(P)
A = matrix(ts)
M = nmod_mat([row + [1 if k == one else 0] for k, row in enumerate(A)], P)
R, rk = M.rref()
piv = []
r = 0
for c in range(len(cols) + 1):
    if r < rk and int(R[r, c]) == 1 and all(int(R[k, c]) == 0 for k in range(rk) if k != r):
        piv.append(c); r += 1
assert len(cols) not in piv, 'inconsistent at t*'
print('rank', rk, 'pivot cols', len(piv), 'time', round(time.time() - t0, 1))
# choose rows: rref of transpose of A[:, piv]
At = nmod_mat([[A[k][c] for k in range(nr)] for c in piv], P)
Rt, rk2 = At.rref()
prow = []; r = 0
for k in range(nr):
    if r < rk2 and int(Rt[r, k]) == 1:
        prow.append(k); r += 1
assert rk2 == len(piv)
print('square system', len(prow))
vals = []; pts = []
rng = random.Random(7)
for k in range(N):
    t = rng.randrange(P)
    A = matrix(t)
    Ms = nmod_mat([[A[i][c] for c in piv] for i in prow], P)
    b = nmod_mat([[1 if i == one else 0] for i in prow], P)
    try:
        x = Ms.solve(b)
    except Exception:
        continue
    pts.append(t); vals.append([int(x[j, 0]) for j in range(len(piv))])
print('solved at', len(pts), 'points; time', round(time.time() - t0, 1))
# rational reconstruction per coefficient
from flint import nmod_poly
X = nmod_poly([0, 1], P)
mod = nmod_poly([1], P)
for t in pts: mod = mod * (X - t)
def interp(ys):
    # Lagrange via flint: use nmod_poly interpolation by Newton (O(N^2))
    n = len(pts); coef = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * pow(pts[i] - pts[i - j], -1, P) % P
    poly = nmod_poly([coef[-1]], P)
    for i in range(n - 2, -1, -1):
        poly = poly * (X - pts[i]) + coef[i]
    return poly
def ratrec(f, m, nd):
    r0, r1 = m, f; s0, s1 = nmod_poly([0], P), nmod_poly([1], P)
    while r1.degree() >= nd:
        q, rr = divmod(r0, r1)
        r0, r1 = r1, rr; s0, s1 = s1, s0 - q * s1
    return r1, s1
import pickle
0 and pickle.dump((pts, vals, [cols[c] for c in piv]), open(S + 'vals_%d_%d_%d_%d_%d.pkl' % (h1, g1, dh, dg, N), 'wb'))
rw = random.Random(11)
w = [rw.randrange(P) for _ in piv]
nz = sum(1 for j in range(len(piv)) if any(v[j] for v in vals[:3]))
print('pivot coefficients nonzero (at 3 points)', nz)
f = interp([sum(a * b for a, b in zip(w, v)) % P for v in vals])
num, den = ratrec(f, mod, len(pts) // 2)
print('random combination: num deg', num.degree(), 'den deg', den.degree())
den = den * pow(int(den.coeffs()[-1]), -1, P)
import json as _j; _j.dump([int(c) for c in den.coeffs()], open(S + 'den_%s.json' % ORD, 'w'))
fac = den.factor()
print('den factor degrees', sorted([(q.degree(), e) for q, e in fac[1]], key=lambda x: -x[0]*x[1]))
hh = nmod_poly([h1, dh], P); gg = nmod_poly([g1, dg], P)
for name, q in [('h', hh), ('g', gg), ('16h+g', 16*hh+gg), ('8h+g', 8*hh+gg)]:
    if q.degree() < 1: continue
    q = q * pow(int(q.coeffs()[-1]), -1, P)
    e = 0; d = den
    while True:
        qq, rr = divmod(d, q)
        if rr.degree() >= 0: break
        d = qq; e += 1
    print('guard', name, 'multiplicity', e)
print('total time', round(time.time() - t0, 1))
