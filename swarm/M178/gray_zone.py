"""Gray zone: near misses below the float64 budget. X31 rho = 1/5, three periods, with A shifted by a relative
delta (data otherwise exact, built at 60 digits). float64 closure() cannot resolve a miss below ~1e-12 (verdict
'returns' or 'undecided'); closure_mp at 40 digits resolves it as a MISMATCH, while delta = 0 drops to ~1e-31.
Run from the repository root:  swarm/M178/run.sh swarm/M178/gray_zone.py   (or swarm/sw run M178 ...)
Writes swarm/M178/runs/gray_zone.json.
"""
import json
import math
import sys
import time
from pathlib import Path

import mpmath
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closure import closure, closure_mp  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / 'runs'


def main():
    ex = json.loads((ROOT / 'swarm/X31/runs/closure_mp.json').read_text())[1]
    rows = []
    for delta in ('0', '1e-10', '1e-12', '1e-13'):
        with mpmath.workdps(60):
            mp = mpmath.mp
            Am = mp.mpf(ex['A']) * (1 + mp.mpf(delta))
            num, I2m = mp.mpf(ex['nu']), mp.mpf(ex['I2'])
            Bm = mp.sqrt(Am * Am - 1)
            Tm = 3 * mp.pi / num
        A, B, nu, I2 = float(Am), float(Bm), float(num), float(I2m)
        r = closure(lambda s: np.sqrt(A + B * np.cos(2 * nu * s)), lambda s: I2 - nu / (A + B * np.cos(2 * nu * s)),
                    3 * math.pi / nu)
        t0 = time.time()
        mp = mpmath.mp
        o = closure_mp(lambda s: mp.sqrt(Am + Bm * mp.cos(2 * num * s)),
                       lambda s: I2m - num / (Am + Bm * mp.cos(2 * num * s)), Tm, dps=40, N=72, stages=12)
        row = dict(delta=delta, float_pos=r.pos, float_theta=r.theta,
                   float_budget_pos=r.err['position']['budget'], float_budget_theta=r.err['frame']['budget'],
                   float_verdict=r.verdict, mp_pos=mpmath.nstr(o['pos'], 6), mp_theta=mpmath.nstr(o['theta'], 6),
                   mp_change_pos=mpmath.nstr(o['change_pos'], 3), mp_change_theta=mpmath.nstr(o['change_theta'], 3),
                   mp_verdict=dict(position=o['verdict_position'], frame=o['verdict_frame']),
                   mp_seconds=round(time.time() - t0, 1))
        print(json.dumps(row), flush=True)
        rows.append(row)
    OUT.mkdir(exist_ok=True)
    (OUT / 'gray_zone.json').write_text(json.dumps(rows, indent=1) + '\n')
    print('DONE')


if __name__ == '__main__':
    main()
