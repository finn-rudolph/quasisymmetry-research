"""Referee of M63 (2026-11-21): a copy of swarm/M63/e10_m52_match.py whose N17 check takes any g0 on h0 = 1, s0 = 0:
N17 = (g0 + 4) s1v + 16 nr2 - 2 g0 - 94 (M52 result.md Sec. 2, ratio chart) instead of the hard-coded g0 = 6 values.
Otherwise unchanged.  Original docstring:
M63 e10: (ii-a), s = 0.  M52's chart AN (stage-10 rows as functions on the 338 non-symmetric stage-9 jets) against
the five constant jet-side functionals of M40's engine at s = 0 (NOTES.md item 5):
   [x z^5], [x y z^4], [x^3 z^3], [x y^2 z^3], [x^3 y z^2] + [x y^3 z^2]   applied to Phi_6.
Both sides as polynomials in T = nr2 modulo its minimal polynomial over the fibre (degree 338).
Input: the chart file written by prior/chart_m52.py (labels in file order) and the JSON of e4_functions.py --c 0.
usage: swarm/sw run M63 swarm/M63/e10_m52_match.py swarm/M63/prior/work/an_1_6.ms F.json
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, json, subprocess, time
sys.path.insert(0, '.')
from qslib import msolve
from flint import nmod_mat

path = sys.argv[1]
D = json.load(open(sys.argv[2]))
labels = 'c0,c1,c3,c4,c5,c6,c8,c9,c10,c11,c13,c14,c15,c16,c18,c19,c20,c21,c22,c23,c24,c25,c26'.split(',')
P = msolve.parse_input(open(path).read())
p = P.char
assert p == D['p'] and D['c'] == 0
names = list(P.variables)
zt = names.index('zt')
inv = [f for f in P.polys if any(m[zt] for m in f)]
F = [f for f in P.polys if not any(m[zt] for m in f)]
assert len(inv) == 1 and len(F) == len(labels)
base = ['c0', 'c1', 'c3', 'c4', 'c5', 'c8', 'c9', 'c10', 'c11']
st10 = [l for l in labels if l not in base]


def stext(f):
    t = []
    for m, c in f.items():
        mon = '*'.join('%s^%d' % (names[i], e) if e > 1 else names[i] for i, e in enumerate(m) if e)
        t.append('%d*%s' % (c % p, mon) if mon else '%d' % (c % p))
    return ' + '.join(t) if t else '0'


Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(names)), 'option(redSB);', 'poly zinv = %s;' % stext(inv[0])]
for l, f in zip(labels, F):
    Ls.append('poly %s = %s;' % (l, stext(f)))
Ls += ['ideal G = std(ideal(%s, zinv));' % ','.join(base), 'print("VDIM " + string(vdim(G)));', 'ideal K = kbase(G);',
       'poly T = nr2;', 'ideal TK = T*K;', 'matrix MT = coeffs(reduce(TK, G), K);',
       'ideal S = 1,%s,s1v;' % ','.join(st10), 'matrix MS = coeffs(reduce(S, G), K);',
       'int i; int j; string s;',
       'for (j = 1; j <= ncols(MT); j++) { s = ""; for (i = 1; i <= nrows(MT); i++) { s = s + string(MT[i, j]) + " "; } print("MT " + s); }',
       'for (j = 1; j <= ncols(MS); j++) { s = ""; for (i = 1; i <= nrows(MS); i++) { s = s + string(MS[i, j]) + " "; } print("MS " + s); }',
       'quit;']
t0 = time.time()
r = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=3000)
out = r.stdout.splitlines()
print([l for l in out if l.startswith('VDIM')], 'Singular %.1f s, rc %s' % (time.time() - t0, r.returncode))
mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
ms = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MS')]
n = len(mt)
assert n == 338 and len(ms) == 2 + len(st10)
Mt = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)
pw = [nmod_mat(n, 1, ms[0], p)]
for k in range(n):
    pw.append(Mt * pw[-1])
PW = nmod_mat(n, n, [int(pw[k][i, 0]) for i in range(n) for k in range(n)], p)
assert PW.rank() == n, 'nr2 does not generate the algebra on the M52 side'


def in_T(col):
    sol = PW.solve(nmod_mat(n, 1, col, p))
    return [int(sol[i, 0]) for i in range(n)]


top = in_T([int(pw[n][i, 0]) for i in range(n)])
minC = [(-c) % p for c in top] + [1]
print('minimal polynomial of nr2 over the fibre: M52 chart = M40 engine: %s (degree %d)' % (minC == [c % p for c in D['minpoly']], n))
CF = {l: in_T(ms[1 + i]) for i, l in enumerate(st10)}
MF = [list(c) + [0] * (n - len(c)) for c in D['F']]


def rank(vs):
    vs = [x for x in vs if any(x)]
    return nmod_mat(len(vs), n, [c for x in vs for c in x], p).rank() if vs else 0


nz = [l for l in st10 if any(CF[l])]
SC = [CF[l] for l in nz]
print('M52: non-zero stage-10 normal forms %s, rank %d' % (nz, rank(SC)))
print('M40: rank of the five constant functionals on the 338 points: %d' % rank(MF))
print('rank(span M52 + span M40) = %d   (5 = the same space of functions)' % rank(SC + MF))
lab = ['[x z^5]', '[x y z^4]', '[x^3 z^3]', '[x y^2 z^3]', '[x^3 y z^2]+[x y^3 z^2]']
for k in range(5):
    print('   %s Phi_6 in span M52: %s' % (lab[k], rank(SC + [MF[k]]) == rank(SC)))
for l in nz:
    prop = [k for k in range(5) if rank([CF[l], MF[k]]) == 1]
    print('   %s: in span M40: %s; proportional to: %s' % (l, rank(MF + [CF[l]]) == rank(MF), [lab[k] for k in prop]))
# M52's chart divides by powers of nr2 (ratio rescaling; pivots const * nr2^k): test c_i in span{nr2^k F_j}
from flint import nmod_poly
mpol = nmod_poly(minC, p)
Tp = nmod_poly([0, 1], p)
g_, u_, v_ = Tp.xgcd(mpol)
Tinv = (u_ * nmod_poly([pow(int(g_[0]), -1, p)], p)) % mpol


def vec(P_):
    c = [int(a) for a in P_.coeffs()]
    return c + [0] * (n - len(c))


def tpow(k):
    b = Tp if k >= 0 else Tinv
    r_ = nmod_poly([1], p)
    for _ in range(abs(k)):
        r_ = (r_ * b) % mpol
    return r_


for lo, hi in ((0, 0), (-1, 1), (-2, 2), (-3, 3), (-4, 4), (-6, 6)):
    W = [vec((tpow(k) * nmod_poly(MF[j], p)) % mpol) for k in range(lo, hi + 1) for j in range(5)]
    rW = rank(W)
    ins = [l for l in nz if rank(W + [CF[l]]) == rW]
    print('span{nr2^k F_j, %d <= k <= %d} has rank %d; M52 rows inside: %s' % (lo, hi, rW, ins))
# the non-unit coefficient of the last stage-10 unknown: M52's N17 (a6v-coefficient of c17; on h0 = 1 with the ratio
# rescaling N17 = (g0 + 4) s1v - 2 g0 + 16 nr2 - 94) against Omega_0 of the jet side (NOTES item 5)
if D['hgs'][0] == '1' and D['hgs'][2] == '0' and 'extra' in D:
    g0_ = int(D['hgs'][1])
    s1v = nmod_poly(in_T(ms[-1]), p)
    N17 = ((g0_ + 4) * s1v + 16 * Tp + nmod_poly([(-2 * g0_ - 94) % p], p)) % mpol   # M52 result.md Sec. 2: on h0 = 1 with ratio
    F1 = nmod_poly(MF[0], p)
    g1, u1, v1 = F1.xgcd(mpol)
    F1inv = (u1 * nmod_poly([pow(int(g1[0]), -1, p)], p)) % mpol
    Om = (nmod_poly(D['extra'][0], p) * F1inv) % mpol
    print('Omega_0 and N17 have no zero on the 338 points: %s, %s' % (Om.gcd(mpol).degree() == 0, N17.gcd(mpol).degree() == 0))
    for k in range(-4, 5):
        if rank([vec((tpow(k) * N17) % mpol), vec(Om)]) == 1:
            print('N17 * nr2^%d is a constant multiple of Omega_0 on the 338 points' % k)
    W = [vec((tpow(k) * N17) % mpol) for k in range(-3, 4)]
    print('Omega_0 in span{nr2^k N17, |k| <= 3}: %s' % (rank(W + [vec(Om)]) == rank(W)))
    W = [vec((tpow(k) * Om) % mpol) for k in range(-3, 4)] + [vec(tpow(k)) for k in range(-3, 4)]
    print('N17 in span{nr2^k Omega_0, nr2^k, |k| <= 3}: %s' % (rank(W + [vec(N17)]) == rank(W)))
print('done (%.1fs)' % (time.time() - t0))
