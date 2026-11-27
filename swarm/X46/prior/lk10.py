"""X46 prior-art check: where the profile tails enter the stage-L obstruction space of (AX_p)(i).

For stage L (default 10, 11) take the new rows of stage L of pcross's line system (M35's engine, run over M100's dual
numbers at a random point of the coordinate space; `swarm/M100/pcounts.py`, unchanged) and compute
  - r_new: the rank of these rows on the unknowns that first occur at stage L (vacuum: a, s, nr, ni of that stage;
    pressure: also the tails p, l of that stage);
  - the dimension of their left kernel, 'LK' = (new rows) - r_new: the space of stage-L obstruction functionals at
    fixed lower unknowns (vacuum stage 10: M63's l1..l5, dimension 5);
  - r_tail: the rank added by the profile tails of lower stages (p1, l1, p2, l2, ...), which are free directions of
    the stage-(L-1) fibre with pressure (M100: fibre 5 at stage 9 = 4 tails + 1 idle).
Exact mod p at random points (one engine): CLAIM-level measurements; the reading is heuristic.

usage: lk10.py p seed [L ...]
"""
import os
import random
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M100'))
import pcounts  # noqa: E402


def stage_block(names, J, labels, L, vac):
    rows = [i for i, lab in enumerate(labels) if lab[0] == L]
    lower = [i for i, lab in enumerate(labels) if lab[0] < L]
    npar = len(pcounts.PARS)
    occ_lower = {j for j in range(npar, len(names)) if J[np.ix_(lower, [j])].any()} if lower else set()
    occ_L = {j for j in range(npar, len(names)) if J[np.ix_(rows, [j])].any()}
    new = sorted(occ_L - occ_lower)
    tails_low = sorted(j for j in occ_lower if names[j][0] in 'pl' and names[j] not in ('p0', 'l0'))
    lowv = sorted(j for j in occ_lower if j not in tails_low)
    return rows, new, tails_low, lowv


def main():
    p = int(sys.argv[1])
    seed = int(sys.argv[2])
    stages = [int(a) for a in sys.argv[3:]] or [10, 11]
    pcounts.P = p
    LTOP = max(stages)
    for vac in (True, False):
        forms = [('prof', (1, 0)), ('prof', (0, 1))] if vac else []
        rng = random.Random(7919 * seed + LTOP)
        names, J, labels, pv, tang = pcounts.build(LTOP, vac, False, False, rng, forms)
        print('%s: p = %d, seed %d, params (h0, g0, s0, p0, l0) = %s' % ('VACUUM' if vac else 'pressure', p, seed, pv))
        for L in stages:
            rows, new, tails_low, lowv = stage_block(names, J, labels, L, vac)
            A = J[np.ix_(rows, new)] % p
            r_new = pcounts.rank(A)
            r_tail = pcounts.rank(np.hstack([A, J[np.ix_(rows, tails_low)] % p])) if tails_low else r_new
            r_all = pcounts.rank(np.hstack([A, J[np.ix_(rows, tails_low + lowv)] % p]))
            print('  stage %d: %d new rows; new unknowns %s: rank %d -> LK dim %d; + lower tails %s: rank %d; '
                  '+ all lower unknowns: rank %d'
                  % (L, len(rows), ','.join(names[j] for j in new), r_new, len(rows) - r_new,
                     ','.join(names[j] for j in tails_low) or '-', r_tail, r_all))
            # the obstruction space at a point of the stage-(L-1) fibre: the stage-L rows on the new unknowns and on
            # the fibre directions ker J_(<L) (stage-(L-1) unknowns), with the lower tails (a) fixed, (b) free
            low_rows = [i for i, lab in enumerate(labels) if lab[0] < L]
            for tag, cols in (('tails fixed', lowv), ('tails free', lowv + tails_low)):
                Jl = J[np.ix_(low_rows, cols)] % p
                N = np.array(pcounts.nullspace_mod(Jl.tolist()), dtype=np.int64).reshape(-1, len(cols))
                fib = (J[np.ix_(rows, cols)] % p) @ N.T % p if len(N) else np.zeros((len(rows), 0), dtype=np.int64)
                rr = pcounts.rank(np.hstack([A, fib]))
                print('    fibre of stage %d (%s): dim %d; stage-%d rows on new unknowns + fibre: rank %d -> '
                      'obstruction space dim %d' % (L - 1, tag, len(N), L, rr, len(rows) - rr))
            # the tails' own columns: are they independent of the vacuum-type new columns?
            tnew = [j for j in new if names[j][0] in 'pl']
            if tnew:
                vnew = [j for j in new if j not in tnew]
                rv = pcounts.rank(J[np.ix_(rows, vnew)] % p)
                print('    vacuum-type new unknowns alone: rank %d; the tails %s add %d'
                      % (rv, ','.join(names[j] for j in tnew), r_new - rv))
    print('EXIT 0')


if __name__ == '__main__':
    main()
