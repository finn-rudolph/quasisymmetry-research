"""Structure of the level-5 conditions (nominal stage 9) on a generic slice as polynomials in the stage-5 jets (k3, g2):
rank of their quadratic parts, etc."""
import sys, random
from slice import *
from flint import nmod_mat
p = 65521
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
h0, a0, g0, s0 = [random.randrange(2, 30) for _ in range(4)]
E = setup(p, 9, h0, a0, g0, s0, verbose=False)
for w in range(5, 10):
    E.solve_stage(w); E.solve_core_linear(); E.conditions = dedupe(E.conditions, p)
conds = [f for st, f in E.conditions]
ik, ig = E.ix['k3'], E.ix['g2']
def coeff(f, a, b):
    """coefficient of k3^a g2^b (a polynomial in the other variables)"""
    d = {}
    for m, c in f.to_dict().items():
        if m[ik] == a and m[ig] == b:
            mm = list(m); mm[ik] = 0; mm[ig] = 0
            d[tuple(mm)] = c
    return E.ctx.from_dict(d)
parts = {}
for (a, b) in [(2, 0), (1, 1), (0, 2), (1, 0), (0, 1), (0, 0)]:
    parts[(a, b)] = [coeff(f, a, b) for f in conds]
    print('k3^%d g2^%d coefficients: terms %s' % (a, b, [len(q) for q in parts[(a, b)]]))
# linear rank (over F_p) of the vectors of quadratic parts (as polynomial vectors: concatenate monomial coefficients)
def polyrank(rows):
    mons = sorted(set((j, m) for row in rows for j, q in enumerate(row) for m in q.monoms()))
    ix = {mm: i for i, mm in enumerate(mons)}
    if not mons: return 0
    M = nmod_mat(len(rows), len(mons), p)
    for r, row in enumerate(rows):
        for j, q in enumerate(row):
            for m, c in q.to_dict().items():
                M[r, ix[(j, m)]] = int(c)
    return M.rank()
quad = [[parts[(2, 0)][i], parts[(1, 1)][i], parts[(0, 2)][i]] for i in range(len(conds))]
print('F_p-linear rank of the quadratic parts of the %d conditions: %d' % (len(conds), polyrank(quad)))
for (a, b) in [(2, 0), (1, 1), (0, 2)]:
    qs = parts[(a, b)]
    nz = [q for q in qs if not q.is_zero()]
    if nz:
        print('k3^%d g2^%d: factorisation of the first nonzero coefficient: %s' % (a, b, [(str(q) if len(q) < 8 else '%d terms' % len(q), e) for q, e in nz[0].factor()[1]]))
        # are all proportional to the first (over F_p)?
        print('    all F_p-proportional to it:', all((q * int(nz[0].leading_coefficient()) == nz[0] * int(q.leading_coefficient())) for q in nz))
