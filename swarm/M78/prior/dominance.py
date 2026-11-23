# Last updated 2026-11-23 08:06 by the prior-art checker of M78 (Claude Opus 5.5)
"""M78 prior-art test 1: can the quadratic (and higher) terms N of the stage-L conditions enter a generator-level
leading system along the symmetric family L at all, for arcs that approach L (s0 -> 0, every normal -> 0)?

Raw conditions F_i(h0, g0, s0, x', a) of qexp (stage <= L, s0 an unknown). Split F_i = F_i1 + F_i2 + ... by total degree
k in the normals x = (s0, s_j, nr_j, ni_j) (k = 0 is absent: every condition vanishes on L). Blow-up x' = s0 xi:
F_i / s0 = f_i(a, xi) + s0 N_i(a, xi, s0), f_i = F_i1 / s0 (the face row, X41's J(y)(1, xi)).
Growth weights (arc ~ lambda^w, lambda -> infinity): s0 ~ lambda^-sigma, xi_j ~ lambda^w_j, a_n ~ lambda^alpha_n.
Admissible: sigma > 0 and w_j < sigma for every j (x' = s0 xi -> 0); backgrounds alpha_n >= 0 (bounded or growing)
in the main test.

Domination. A monomial c a^A x^B of F_ik (k >= 2) is dominated if F_i1 has a monomial a^A' x_j with A' >= A
componentwise and x_j in the support of B (x_j = s0 allowed when B contains s0). Then, for every admissible weight
with alpha >= 0, the blown-up N-monomial has strictly smaller weight than that face monomial (proof in PRIOR_ART.md),
so it is not in the initial form of the row. If every N-monomial of every row is dominated, the generator-level
leading system WITH the quadratic terms equals the face leading system for every admissible weight (alpha >= 0).
Undominated monomials are then tested by an LP: is there an admissible weight (sigma = 1, w_j <= 1 - 1e-3,
alpha_n in [0, B]) at which the monomial is at least every face monomial of its row?

usage: dominance.py L h0 g0 [lp]      (h0, g0 rational strings or 'sym')
"""
import sys, os, time, json
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp

L = int(sys.argv[1]); H0 = sys.argv[2]; G0 = sys.argv[3]
DO_LP = len(sys.argv) > 4 and sys.argv[4] == 'lp'
t0 = time.time()
E = qexp.QEng(L, H0, G0, 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
def is_normal(n):
    return n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
occ = set(n for st, lab, f in E.conditions for i, n in enumerate(names) if f.degrees()[i])
NX = [i for i, n in enumerate(names) if is_normal(n) and names[i] in occ]
NA = [i for i, n in enumerate(names) if n.startswith('a') and n.endswith('v') and names[i] in occ]
NP = [i for i, n in enumerate(names) if names[i] in occ and i not in NX and i not in NA]
print('L=%d (h0, g0) = (%s, %s): built %.1fs; %d conditions; normals %s; backgrounds %s; other %s' % (
    L, H0, G0, time.time() - t0, len(E.conditions), [names[i] for i in NX], [names[i] for i in NA],
    [names[i] for i in NP]), flush=True)
is0 = names.index('s0')
xpos = {i: k for k, i in enumerate(NX)}

tot = dict(rows=0, face_zero=0, nmon=0, undom=0, undom_exact=0)
per_row = []
undominated = []   # (row index, A, B) for the LP
for ri, (st, lab, f) in enumerate(E.conditions):
    d = f.to_dict()
    face = {}      # normal index j -> list of background exponent vectors A'
    face_full = [] # (A', j)
    nl = []        # (A, B (normal exponents), k)
    kmin = 99
    for mon, co in d.items():
        B = tuple(int(mon[i]) for i in NX); k = sum(B); A = tuple(int(mon[i]) for i in NA)
        kmin = min(kmin, k)
        if k == 1:
            j = [t for t, b in enumerate(B) if b][0]
            face.setdefault(j, set()).add(A)
            face_full.append((A, j))
        elif k >= 2:
            nl.append((A, B, k))
    assert kmin >= 1, (lab, 'term of normal degree 0')
    faceA = {j: np.array(sorted(v), dtype=np.int64).reshape(-1, len(NA)) for j, v in face.items()}
    und = und_exact = 0
    for A, B, k in nl:
        a = np.array(A, dtype=np.int64)
        ok = ok_exact = False
        for j, b in enumerate(B):
            if b and j in faceA:
                M = faceA[j]
                ge = np.all(M >= a, axis=1)
                if ge.any():
                    ok = True
                    if np.any(np.all(M == a, axis=1)):
                        ok_exact = True
                if ok and ok_exact:
                    break
        if not ok:
            und += 1
            undominated.append((ri, A, B, k))
        if not ok_exact:
            und_exact += 1
    tot['rows'] += 1; tot['nmon'] += len(nl); tot['undom'] += und; tot['undom_exact'] += und_exact
    if not face_full:
        tot['face_zero'] += 1
    per_row.append((st, lab, len(face_full), len(nl), und, und_exact, max([k for A, B, k in nl], default=0)))
print('rows %d; rows with zero face part: %d; nonlinear monomials %d; undominated (alpha >= 0): %d; '
      'without an exact-background dominator (needed for alpha of any sign): %d' % (
          tot['rows'], tot['face_zero'], tot['nmon'], tot['undom'], tot['undom_exact']), flush=True)
print('per stage: rows, face monomials, nonlinear monomials, undominated, no exact dominator, max normal degree')
for w in range(5, L + 1):
    R = [r for r in per_row if r[0] == w]
    print('  stage %2d: %2d rows, %7d face, %8d nonlinear, %6d undominated, %7d no exact dominator, max k %d' % (
        w, len(R), sum(r[2] for r in R), sum(r[3] for r in R), sum(r[4] for r in R), sum(r[5] for r in R),
        max([r[6] for r in R], default=0)))
# which backgrounds carry the excess in undominated monomials
if undominated:
    ex = {}
    for ri, A, B, k in undominated:
        key = (k, tuple(names[NX[t]] for t, b in enumerate(B) for _ in range(b)), A)
        ex[key] = ex.get(key, 0) + 1
    print('first undominated monomials (k, normals, background exponents on %s):' % [names[i] for i in NA])
    for key in sorted(ex)[:25]:
        print('   ', key)
print('time %.1fs' % (time.time() - t0), flush=True)

if DO_LP and undominated:
    from scipy.optimize import linprog
    nx, na = len(NX), len(NA)
    # variables: w_j (normals other than s0: blown-up xi), alpha_n; sigma = 1 fixed
    xi_idx = [t for t in range(nx) if NX[t] != is0]
    nv = len(xi_idx) + na
    def wvec(A, j_or_B, kind):
        """weight of a blown-up monomial as (coefficient vector on (w_xi, alpha), constant in sigma)"""
        v = np.zeros(nv); c = 0.0
        if kind == 'face':
            A_, j = A, j_or_B
            if NX[j] != is0:
                v[xi_idx.index(j)] += 1
        else:
            A_, B = A, j_or_B
            k = sum(B)
            c -= (k - 1)
            for t, b in enumerate(B):
                if b and NX[t] != is0:
                    v[xi_idx.index(t)] += b
        v[len(xi_idx):] += np.array(A_, dtype=float)
        return v, c
    rows_face = {}
    for ri, (st, lab, f) in enumerate(E.conditions):
        pass
    feas = 0; tested = 0; examples = []
    BIG = 50.0
    for ri, A, B, k in undominated:
        st, lab, f = E.conditions[ri]
        if ri not in rows_face:
            fl = []
            for mon, co in f.to_dict().items():
                Bm = tuple(int(mon[i]) for i in NX)
                if sum(Bm) == 1:
                    j = [t for t, b in enumerate(Bm) if b][0]
                    fl.append(wvec(tuple(int(mon[i]) for i in NA), j, 'face'))
            rows_face[ri] = fl
        vN, cN = wvec(A, B, 'nl')
        # constraints: vF.w + cF <= vN.w + cN  ->  (vF - vN).w <= cN - cF
        Aub = np.array([vF - vN for vF, cF in rows_face[ri]]); bub = np.array([cN - cF for vF, cF in rows_face[ri]])
        bounds = [(-BIG, 1 - 1e-3)] * len(xi_idx) + [(0, BIG)] * na
        res = linprog(np.zeros(nv), A_ub=Aub, b_ub=bub, bounds=bounds, method='highs')
        tested += 1
        if res.status == 0:
            feas += 1
            if len(examples) < 8:
                examples.append((lab, k, [names[NX[t]] for t, b in enumerate(B) for _ in range(b)], A,
                                 [round(x, 3) for x in res.x]))
    print('LP: %d undominated monomials tested, %d can lead their row at some admissible weight (alpha >= 0)' % (
        tested, feas))
    for e in examples:
        print('   ', e)
    print('time %.1fs' % (time.time() - t0), flush=True)
