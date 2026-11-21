"""M63 e5: CORE10's stage-10 functions against the five jet-side functions F1..F5 (e4_functions.py), at one fibre.
Both sides are written as polynomials in T = nr2 + c ni2 modulo its minimal polynomial over the fibre (degree 536):
  CORE10 side: Singular gives the matrix of multiplication by T and the normal forms of core[5..18] in k[w]/I_9
               (text written from python-flint, as in prior/span_i.py); the powers of T give the change of basis.
  M40 side:    the JSON written by e4_functions.py --save.
Compared: the minimal polynomials of T (identifies the 536 jets of the two engines through nr2 and ni2), and the
k-spans of the functions on the 536 points.
usage: swarm/sw run M63 swarm/M63/e5_core10_match.py F.json        (p, the point and c are read from the JSON)
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, json, subprocess, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from fractions import Fraction
from flint import nmod_mpoly_ctx, nmod_mat

D = json.load(open(sys.argv[1]))
p, cT = D['p'], D['c']
pt = [int(Fraction(a).numerator * pow(Fraction(a).denominator, -1, p)) % p for a in D['hgs']]
core = m46lib.load_core('stage10')
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')


def at(f):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


F = [at(f) for f in core]
Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
for i, f in enumerate(F):
    Ls.append('poly f%d = %s;' % (i, str(f).replace('**', '^')))
Ls += ['ideal I9 = f0,f1,f2,f3,f4;', 'ideal G = std(I9);', 'print("VDIM " + string(vdim(G)));', 'ideal K = kbase(G);',
       'poly T = nr2 + %d*ni2;' % cT, 'ideal TK = T*K;', 'matrix MT = coeffs(reduce(TK, G), K);',
       'ideal S = 1,%s;' % ','.join('f%d' % i for i in range(5, 19)), 'matrix MS = coeffs(reduce(S, G), K);',
       'print("SHAPE " + string(nrows(MT)) + " " + string(ncols(MT)) + " " + string(nrows(MS)) + " " + string(ncols(MS)));',
       'int i; int j; string s;',
       'for (j = 1; j <= ncols(MT); j++) { s = ""; for (i = 1; i <= nrows(MT); i++) { s = s + string(MT[i, j]) + " "; } print("MT " + s); }',
       'for (j = 1; j <= ncols(MS); j++) { s = ""; for (i = 1; i <= nrows(MS); i++) { s = s + string(MS[i, j]) + " "; } print("MS " + s); }',
       'quit;']
t0 = time.time()
r = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=3000)
out = r.stdout.splitlines()
if r.returncode or not any(l.startswith('SHAPE') for l in out):
    print('SINGULAR rc', r.returncode, r.stderr[-500:], out[-5:])
    sys.exit(1)
for l in out:
    if l.startswith(('VDIM', 'SHAPE')) or 'error' in l.lower() or l.startswith('   ?'):
        print(l)
mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
ms = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MS')]
n = len(mt)
assert n == 536 and all(len(c) == n for c in mt) and len(ms) == 15 and all(len(c) == n for c in ms)
print('point (h0,g0,s0) = %s mod %d; T = nr2 + %d ni2; Singular %.1f s' % (pt, p, cT, time.time() - t0))
Mt = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)          # column j = NF(T K_j)
v = nmod_mat(n, 1, ms[0], p)
pw = [v]
for k in range(n):
    pw.append(Mt * pw[-1])
PW = nmod_mat(n, n, [int(pw[k][i, 0]) for i in range(n) for k in range(n)], p)   # column k = NF(T^k)
assert PW.rank() == n, 'T does not generate the algebra on the CORE10 side'


def in_T(col):
    sol = PW.solve(nmod_mat(n, 1, col, p))
    return [int(sol[i, 0]) for i in range(n)]


top = in_T([int(pw[n][i, 0]) for i in range(n)])
minC = [(-c) % p for c in top] + [1]
minM = [c % p for c in D['minpoly']]
print('minimal polynomial of T over the fibre: CORE10 side = M40 side: %s (degree %d)' % (minC == minM, n))
CF = {i: in_T(ms[i - 4]) for i in range(5, 19)}
MF = [list(c) + [0] * (n - len(c)) for c in D['F']]


def rank(vs):
    vs = [x for x in vs if any(x)]
    if not vs:
        return 0
    return nmod_mat(len(vs), n, [c for x in vs for c in x], p).rank()


nzC = [i for i in CF if any(CF[i])]
SC = [CF[i] for i in nzC]
print('CORE10: non-zero normal forms %s, rank %d' % (nzC, rank(SC)))
print('M40:    rank of F1..F5 = %d' % rank(MF))
print('rank(span CORE10 + span F1..F5) = %d   (5 means: the same 5-dimensional space of functions on the 536 points)'
      % rank(SC + MF))
for k in range(5):
    print('   F%d in span CORE10: %s' % (k + 1, rank(SC + [MF[k]]) == rank(SC)))
print('rank(span CORE10 + span F1..F4) = %d' % rank(SC + MF[:4]))
# F1..F4 in the basis of five independent core functions
bas = []
for i in nzC:
    if rank([CF[j] for j in bas] + [CF[i]]) > len(bas):
        bas.append(i)
print('basis of span CORE10: core%s' % bas)
Bm = nmod_mat(n, len(bas), [CF[j][i] for i in range(n) for j in bas], p)
R_, rk_ = Bm.transpose().rref()
pivs = []
r_ = 0
for c_ in range(n):
    if r_ < len(bas) and int(R_[r_, c_]) != 0:
        pivs.append(c_); r_ += 1
sub = nmod_mat(len(bas), len(bas), [CF[j][c_] for c_ in pivs for j in bas], p)


def in_core(vec):
    x = sub.solve(nmod_mat(len(bas), 1, [vec[c_] for c_ in pivs], p))
    co = [int(x[k, 0]) for k in range(len(bas))]
    ok = all((sum(co[k] * CF[bas[k]][j] for k in range(len(bas))) - vec[j]) % p == 0 for j in range(n))
    return [m46lib_sym(c) for c in co], ok


def m46lib_sym(c):
    return c if c <= p // 2 else c - p


for k in range(4):
    co, ok = in_core(MF[k])
    print('   F%d = %s . core%s  (verified %s)' % (k + 1, co, bas, ok))
if 'extra' in D:
    EX = [list(c) + [0] * (n - len(c)) for c in D['extra']]
    W = SC + [MF[4]]
    print('candidates for the fifth CORE10 function: rank(span CORE10 + F5) = %d' % rank(W))
    print('   rank(CORE10 + F5 + Om*F1..Om*F4) = %d (9 or less means a combination F5 + Om * sum c_i F_i is in span CORE10)'
          % rank(W + EX[:4]))
    for nm, v in zip(D['extra_names'], EX):
        print('   %s in span(CORE10, F5): %s;  in span CORE10 alone: %s'
              % (nm, rank(W + [v]) == rank(W), rank(SC + [v]) == rank(SC)))
    print('   rank(CORE10 + F1..F5 + all extras) = %d of %d + %d' % (rank(SC + MF + EX), rank(SC + MF), len(EX)))
# each non-zero core function in terms of F1..F5 (when the spans agree)
if rank(SC + MF) == rank(MF) == 5:
    Fm = nmod_mat(n, 5, [MF[k][i] for i in range(n) for k in range(5)], p)
    for i in nzC:
        # least-squares-free: solve on 5 independent rows
        sol = None
        rows = []
        import itertools
        Ft = Fm.transpose()
        R, rk = Ft.rref()
        pivs = []
        r_ = 0
        for c_ in range(n):
            if r_ < 5 and int(R[r_, c_]) == 1 and all(int(R[k_, c_]) == 0 for k_ in range(5) if k_ != r_):
                pivs.append(c_); r_ += 1
        sub = nmod_mat(5, 5, [MF[k][c_] for c_ in pivs for k in range(5)], p)
        rhs = nmod_mat(5, 1, [CF[i][c_] for c_ in pivs], p)
        x = sub.solve(rhs)
        co = [int(x[k, 0]) for k in range(5)]
        chk = all((sum(co[k] * MF[k][j] for k in range(5)) - CF[i][j]) % p == 0 for j in range(n))
        print('   core[%d] = %s . (F1..F5): verified %s' % (i, [c if c <= p // 2 else c - p for c in co], chk))
print('done (%.1fs)' % (time.time() - t0))
