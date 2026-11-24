# Last updated 2026-11-24 14:02 by M85 (Claude Fable 5.2)
"""M85: the triple corner point q_t = (T, U, Y, R, V) = (0, 0, 0, 0, -2/(3t)) of the chart Z2.
 (E2, exact) over Q[t]: every row of the chart, restricted to T = 0, vanishes at q_t identically in t (exact rows;
     the value is a Laurent polynomial in t after V = -2/(3t)); so q_t is a point of V(J_1) over Q(t).
 (E1, mod q) at given residues t0: the rows restricted to T = 0 vanish at q_t0 and their Jacobian in (U, Y, V, R) has
     rank 4 there: q_t0 is a reduced isolated point of the fibre of J_1 = I + T (unramified over the base).
usage: z2_corner.py ROWS_Q.json SYS_modq.json Q0 SPEC QS(,) t0 [t0 ...]"""
import sys, json
from fractions import Fraction
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform
from flint import nmod_mat
rowfile, sysfile, q0, spec = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
QS = [int(x) for x in sys.argv[5].split(',')]; t0s = sys.argv[6:]
V, bd, A = toric_setup(spec); assert V == ['T', 'U', 'Y', 'V', 'R']
S0 = json.load(open(sysfile)); rows0 = []
for p_ in S0['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, cc in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(cc)) % q0
    rows0.append({a: v for a, v in d.items() if v})
_, mins = toric_transform(rows0, V, bd, A, 1, ['T'], ret_mins=True)
Rf = json.load(open(rowfile)); RQ = [dict() for _ in Rf['rows']]
for i, r in enumerate(Rf['rows']):
    for kk, e, co in r['terms']: RQ[i][(int(kk), tuple(e))] = Fraction(co)
TQ = [r for r in toric_transform(RQ, V, bd, A, 1, ['T'], mins=mins) if r]       # rows modulo T, keys (kt, T, U, Y, V, R)
# exact: value at U = Y = R = 0, V = -2/(3t): sum over terms t^kt V^c -> coefficient of t^(kt - c)
bad = 0; nz = 0
for r in TQ:
    val = {}
    for (kt, eT, eU, eY, eV, eR), c in r.items():
        assert eT == 0
        if eU or eY or eR: continue
        val[kt - eV] = val.get(kt - eV, 0) + c * Fraction(-2, 3) ** eV
    nz += sum(1 for (kt, eT, eU, eY, eV, eR) in r if not (eU or eY or eR))
    if any(v != 0 for v in val.values()): bad += 1
print('chart Z2, rows restricted to T = 0 (%d rows over Q[t]): rows NOT vanishing identically in t at (U, Y, R, V) = (0, 0, 0, -2/(3t)): %d of %d (terms contributing: %d)   [exact; 0 = the triple corner point is a zero of J_1 = I + T over Q(t)]' % (len(TQ), bad, len(TQ), nz))
for q in QS:
    res = []
    for a_ in t0s:
        num, _, den = a_.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, q) % q
        v0 = (-2 * pow(3 * t0, -1, q)) % q
        M = nmod_mat(len(TQ), 4, q); vals = 0
        for i, r in enumerate(TQ):
            val = 0; g = [0, 0, 0, 0]
            for (kt, eT, eU, eY, eV, eR), c in r.items():
                cc = int(c.numerator) * pow(int(c.denominator), -1, q) * pow(t0, kt, q) % q
                if (eU, eY, eR) == (0, 0, 0):
                    val = (val + cc * pow(v0, eV, q)) % q
                    if eV: g[2] = (g[2] + cc * eV * pow(v0, eV - 1, q)) % q
                elif (eU, eY, eR) == (1, 0, 0): g[0] = (g[0] + cc * pow(v0, eV, q)) % q
                elif (eU, eY, eR) == (0, 1, 0): g[1] = (g[1] + cc * pow(v0, eV, q)) % q
                elif (eU, eY, eR) == (0, 0, 1): g[3] = (g[3] + cc * pow(v0, eV, q)) % q
            vals += val != 0
            for j in range(4): M[i, j] = g[j]
        res.append('%s: %d/%d' % (a_, vals, M.rank()))
    print('   q = %d, per t0: rows not vanishing at the point / rank of the Jacobian in (U, Y, V, R) (4 = reduced isolated point of the fibre of J_1): %s' % (q, ';  '.join(res)))
