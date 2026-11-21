# Last updated 2026-11-21 14:10 by X39 (Codex)
"""Distinguish spans of all lifts from spans of admissible lifts.

Run: swarm/sw run X39 swarm/X39/check_admissible.py [maxstage]
Exact rational point experiments; CLAIM for general parameters.
This uses the prior test's matrix construction, not an independent PDE engine.
"""
from pathlib import Path
import sys
import random

source = Path('swarm/X39/prior/p1_line_derivative.py').read_text()
ns = {'__name__': 'prior_definitions'}
saved_argv = sys.argv[:]
sys.argv = [sys.argv[0]]
exec(compile(source.split("print('engine head executed")[0], 'prior_definitions', 'exec'), ns)
sys.argv = saved_argv
E = type('Prior', (), ns)
Q, Mat = E.fmpq, E.fmpq_mat
Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 16

def mat(vecs, width):
    return Mat(len(vecs), width, [a for v in vecs for a in v])

def basis(vecs, width):
    if not vecs:
        return []
    r, rank = mat(vecs, width).rref()
    return [[r[i, j] for j in range(width)] for i in range(rank)]

def valid(vecs, M):
    if not vecs:
        return []
    B = mat(basis(vecs, M.nrows()), M.nrows())
    N = E.nullspace_rows((B * M).transpose())
    if not N:
        return []
    R = mat(N, B.nrows()) * B
    return basis([[R[i,j] for j in range(R.ncols())] for i in range(R.nrows())], R.ncols())

cols = {L: E.columns(L) for L in range(7, Lmax+1)}
print('Columns built through', Lmax, flush=True)
for tag in ['generic', 's0', 'h0', '2h+s0', 's0omega0']:
    rng = random.Random(111)
    vals = [Q(rng.randint(1, 7), rng.randint(1, 5)) for _ in range(E.NV - 3)]
    vals[:3] = [Q(2), Q(3), Q(5)]
    if tag.startswith('s0'): vals[2] = Q(0)
    if tag == 'h0': vals[0] = Q(0)
    if tag == '2h+s0': vals[2] = -2 * vals[0]
    # Omega0 = -6720*h*(2*a1 - 6*a2 + 40*h*a3).
    if tag == 's0omega0': vals[4] = 3 * vals[5] - 20 * vals[0] * vals[6]
    ev = E.evaluator(vals)
    M = {L: E.colmat(*cols[L], ev) for L in cols}
    K = {L: E.left_kernel(M[L]) for L in cols}
    print('STRATUM',tag,'hgs',list(map(str,vals[:3])),flush=True)
    for L in range(9, Lmax+1):
        families = [(L-1, 'x'), (L-2, 'xx'), (L-2, 'yy'), (L-2, 'yz'), (L-2, 'zz')]
        raw, admissible = [], []
        part = []
        for lo, op in families:
            vs = [E.lift(v, cols[lo][1], cols[L][1], op) for v in K[lo]]
            good = valid(vs, M[L])
            raw.extend(vs)
            admissible.extend(good)
            part.append(op+':'+str(len(good)))
        width = M[L].nrows()
        all_inter = len(valid(raw, M[L]))
        good_span = len(basis(admissible, width))
        # Every accepted vector is directly checked against the full matrix.
        assert all(E.annihilates(v, M[L]) for v in admissible)
        print('L',L,'rank',M[L].rank(),'K',len(K[L]),'all_inter',all_inter,
              'admissible_span',good_span,'new_valid',len(K[L])-good_span,'parts',','.join(part),flush=True)
print('DONE',flush=True)
