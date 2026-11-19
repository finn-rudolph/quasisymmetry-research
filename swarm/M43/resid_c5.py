"""M43: first residuals of the stage-9 core along the boundary component C5 (exact for all p, M42 2.2(b)), at a
rational p, chart nr2 = 1: C5 = {N3 = 0, S1 = -I2, S2 = (3 g0 I2^2 - 96 I2)/(4 g0 s0)}.  J = d(B-faces)/d(S1,S2,N3,I2)
along C5 (5x4), its left kernel c(I2) (dim 5 - rank), residuals rho = c^T L1 (L1 = next B-layer).  A point z of C5
with rank J(z) = 3 and rho(z) != 0 is not in the closure Z9 (local lemma, theorem.md Sec. 3).  Prints the rank, the
gcd of the residuals (bad points) and the rank-drop locus.  usage: resid_c5.py h,g,s"""
import sys, os, time
from fractions import Fraction
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M42'))
from m42lib import load_sym, specialise
B = (2, 4, 1, 3, 2)
t0 = time.time()
pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
h0, g0, s0 = [sp.Rational(v.numerator, v.denominator) for v in pt]
S1, S2, N3, I2 = sp.symbols('S1 S2 N3 I2')
Y = (S1, S2, N3, I2)
spec = specialise(load_sym(), pt)
L0, L1 = [], []
for q in spec:
    m = max(sum(w * e for w, e in zip(B, ee)) for ee in q)
    lay = {0: 0, 1: 0}
    for e, c in q.items():
        k = m - sum(w * x for w, x in zip(B, e))
        if k in lay:
            lay[k] += sp.Rational(c.numerator, c.denominator) * S1**e[0] * S2**e[1] * N3**e[3] * I2**e[4]
    L0.append(sp.expand(lay[0])); L1.append(sp.expand(lay[1]))
c5 = {S1: -I2, N3: 0, S2: (3 * g0 * I2**2 - 96 * I2) / (4 * g0 * s0)}
print('B-faces on C5 (must be 0):', [sp.simplify(f.subs(c5)) for f in L0])
J = sp.Matrix([[sp.expand(sp.diff(f, v).subs(c5)) for v in Y] for f in L0])
l1 = sp.Matrix([sp.expand(f.subs(c5)) for f in L1])
r = J.rank()
print('generic rank of J along C5:', r, '%.1fs' % (time.time() - t0))
C = J.T.nullspace()
C = [sp.Matrix([sp.together(x) for x in c]) for c in C]
rho = []
for c in C:
    den = sp.lcm([sp.fraction(sp.together(x))[1] for x in c])
    cc = (c * den).applyfunc(sp.expand)
    rho.append(sp.factor(sp.expand((cc.T * l1)[0])))
print('residuals rho_k(I2):', [sp.factor(x) if len(str(x)) < 300 else '%d chars' % len(str(x)) for x in rho])
g = rho[0]
for x in rho[1:]:
    g = sp.gcd(g, x)
print('gcd of residuals (bad points on C5):', sp.factor(g))
# rank drops: gcd of 3x3 minors
from itertools import combinations
mins = []
for rows in combinations(range(5), 3):
    for cols in combinations(range(4), 3):
        d = sp.expand(J.extract(list(rows), list(cols)).det())
        if d != 0:
            mins.append(d)
gm = mins[0]
for d in mins[1:]:
    gm = sp.gcd(gm, d)
    if gm.is_number:
        break
print('gcd of 3x3 minors (rank drops on C5):', sp.factor(gm), ' O* at I2 =', 32 / g0, ' %.1fs' % (time.time() - t0))
