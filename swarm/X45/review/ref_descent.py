# Last updated 2026-11-27 02:37 by the referee of X45 (Claude Opus 5.5)
"""Referee check of theorem.md's descent to the free-zero section (the K45 section).

At random rational points (low jet, h, g, s) with g != 0 (and a few with g = 0), using the lane's rational rows
(scratch/rowsQ.pkl, sha256 b657716b..., rebuilt by the referee with rows_q.py):
  (1) rank of the 28 x 19 stage-5..9 matrix in all level 6-8 coordinates = rank of its 14 non-free columns
      (so every free column lies in the span of the 14 others: the five compensated fibre vectors exist);
  (2) the kernel projects onto the five free coordinates (rank 5);
  (3) dF_i . phi = 0 for every kernel vector phi, i = 1..5 (F5 in the lane's normalisation H = 2240 h s l - Omega R);
  (4) none of F1..F5 involves a level-9 coordinate.
Evidence: exact rational linear algebra at sample points (python-flint); a point test, not a polynomial identity.
"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from flint import fmpq, fmpq_mat
from audit import load, parts, FREE

names, ctx, rows, om = load()
v, F, kap, p3, p5, k0dg, k1d, cf = parts(names, ctx, rows, om)
high = [n for n in names if n.startswith('e') and 6 <= int(n[1]) <= 8]
assert len(high) == 19
ys = [n for n in high if n not in FREE]
low = [n for n in names if n.startswith('e') and int(n[1]) <= 5]
r9 = [f for (st, m), f in sorted(rows.items()) if st < 10]
assert len(r9) == 28
for f in F:
    assert not any(f.degrees()[names.index(n)] for n in names if n.startswith('e9_'))
dF = [[f.derivative(names.index(n)) for n in high] for f in F]
dA = [[f.derivative(names.index(n)) for n in high] for f in r9]


def ev(poly, pt):
    return poly(*[pt[n] for n in names])


rng = random.Random(20261127)
for trial in range(8):
    pt = {n: fmpq(rng.randint(-9, 9), rng.randint(1, 5)) for n in names}
    pt['pg'] = fmpq(0) if trial >= 6 else fmpq(rng.choice([-3, -2, -1, 1, 2, 3]), rng.randint(1, 7))
    pt['ph'] = fmpq(rng.choice([-5, -3, 2, 4, 7]), rng.randint(1, 3))
    pt['ps'] = fmpq(rng.choice([-7, -2, 3, 5, 6]), rng.randint(1, 3))
    A = fmpq_mat([[ev(c, pt) for c in row] for row in dA])
    Ay = fmpq_mat([[A[i, high.index(n)] for n in ys] for i in range(28)])
    rA, rAy = A.rank(), Ay.rank()
    # kernel of A (19 columns): rref and read the null space
    R, rank = A.rref()
    piv = []
    for i in range(rank):
        piv.append(next(j for j in range(19) if R[i, j] != 0))
    freec = [j for j in range(19) if j not in piv]
    kern = []
    for fc in freec:
        vec = [fmpq(0)] * 19
        vec[fc] = fmpq(1)
        for i, pj in enumerate(piv):
            vec[pj] = -R[i, fc] / R[i, pj]
        kern.append(vec)
    for vec in kern:
        assert all(sum(A[i, j] * vec[j] for j in range(19)) == 0 for i in range(28))
    proj = fmpq_mat([[vec[high.index(n)] for n in FREE] for vec in kern]) if kern else fmpq_mat(0, 5)
    dvals = [[sum(ev(row[j], pt) * vec[j] for j in range(19)) for vec in kern] for row in dF]
    allzero = all(x == 0 for r in dvals for x in r)
    print('trial', trial, 'g', pt['pg'], 'rank A_full', rA, 'rank A_y', rAy, 'kernel dim', len(kern),
          'rank of kernel on free coords', proj.rank(), 'dF_i . kernel all zero', allzero, flush=True)
    if pt['pg'] != 0:
        assert rA == rAy == 14 and len(kern) == 5 and proj.rank() == 5 and allzero
print('descent check passed at the sample points with g != 0')
