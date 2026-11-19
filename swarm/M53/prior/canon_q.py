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
from flint import fmpq_mat, fmpq
def exact_rows(h, g):
    out = []
    for r in D['rows'] + [None]:
        terms = r['terms'] if r else D['guard']
        d = {}
        for e, c in terms.items():
            e = list(map(int, e.split(',')))
            jm = tuple(e[2:]) + ((1,) if r is None else (0,))
            d[jm] = d.get(jm, 0) + Fraction(c) * Fraction(h) ** e[0] * Fraction(g) ** e[1]
        if r is None: d[(0,)*6] = Fraction(-1)
        out.append(d)
    return out
for (h, g) in [(1, 1), (1, -1), (3, -7), (Fraction(1, 2), Fraction(1, 3))]:
    ev = exact_rows(h, g)
    A = [[0] * len(cols) for _ in range(nr)]
    for c, (i, m) in enumerate(cols):
        for ri, jm in pattern[c]:
            A[ri][c] = ev[i].get(jm, 0)
    Ms = fmpq_mat(len(prow), len(piv), [fmpq(x.numerator, x.denominator) for i in prow for x in (Fraction(A[i][c]) for c in piv)])
    b = fmpq_mat(len(prow), 1, [fmpq(1 if i == one else 0) for i in prow])
    t1 = time.time()
    x = Ms.solve(b)
    xs = [x[j, 0] for j in range(len(piv))]
    nzx = [q for q in xs if q != 0]
    bits = [max(abs(int(q.p)).bit_length(), int(q.q).bit_length()) for q in nzx]
    # check identity exactly
    ok = all(sum(Fraction(A[k][piv[j]]) * Fraction(int(xs[j].p), int(xs[j].q)) for j in range(len(piv))) == (1 if k == one else 0) for k in range(nr))
    print('point', h, g, 'nonzero', len(nzx), 'max bits', max(bits), 'median bits', sorted(bits)[len(bits)//2], 'identity on all rows', ok, 'solve s', round(time.time() - t1, 2), flush=True)
raise SystemExit
