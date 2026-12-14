"""M232. Cross-check of the rows of 14 between two independent transcriptions:
lean-pressure/gen/rank_mixed_rows.py (from the Lean definitions RankOneRows/RankOneSources) and
swarm/X157/disk.py (the recurrence used by X157/lflow, lproject, lsurface, lcurve).

Both are evaluated at random rational free jets in L with e != 0 (h = 1, b = j = d3 = 0), after the
prescriptions of Df2, Df3 by R20 = R30 = 0. disk.py has the extra source constants P2, A2 (set to 0; they
enter only at degree >= 4 of Lambda, which no row through degree 4 reads).
Run from the repository root: swarm/sw run M232 swarm/M232/xcheck_disk.py
"""
import os
import random
import sys

from flint import fmpq

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'lean-pressure', 'gen'))
sys.path.insert(0, os.path.join(here, '..', 'X157'))

import rank_mixed_rows as M  # noqa: E402
from disk import Disk  # noqa: E402

out, fd2, fd3 = M.pivots()
Dk = Disk('L', 4)
Dk.run()


def rnd(rng):
    return fmpq(rng.randint(-40, 40), rng.randint(1, 13))


for seed in range(3):
    rng = random.Random(seed)
    val = {}
    for n in M.names:
        val[n] = rnd(rng)
    while val['k0'] == 0:
        val['k0'] = rnd(rng)
    val['ik'] = 1 / val['k0']
    val.update(h=fmpq(1), b=fmpq(0), j=fmpq(0), d3=fmpq(0))

    def ev(A):
        return A(*[val[n] for n in M.names])

    # jets of p0 = Dk/k and t0 = tau - I in the free k, T jets
    pj = [M.L0]
    for _ in range(9):
        pj.append(M.Dc(pj[-1]))
    dv = {}
    for n in Dk.names:
        dv[n] = fmpq(0)
    dv.update(K=val['k0'] ** 2, r=1 / val['k0'] ** 2, s=val['s'], h=fmpq(1), I=val['I'], P=val['P'],
              P1=val['P1'], A1=val['A1'], a=val['a3'], e=val['e'])
    for n in Dk.names:
        if n.startswith('H') and n in val:
            dv[n] = val[n]
    for i in range(10):
        dv[f'p{i}'] = ev(pj[i])
        dv[f't{i}'] = val[f'T{i}'] - (val['I'] if i == 0 else 0)
    dv['f2'], dv['f3'], dv['f4'] = val['f2_0'], val['f3_0'], val['f4_0']

    def evd(A):
        return A(*[dv[n] for n in Dk.names])

    a, b = ev(fd2), evd(Dk.der['f2'])
    print(seed, 'Df2', 'OK' if a == b else ('DIFF', a, b))
    assert a == b
    for key in [(3, 1), (3, 2), (4, 2), (4, 3)]:
        a, b = ev(out[key]), evd(Dk.rows[key])
        print(seed, 'row', key, 'OK' if a == b else ('DIFF', a, b, a / b if b else None))
        assert a == b
print('rows R31, R32, R42, R43 and Df2 of the Lean transcription agree with X157/disk.py: OK')
