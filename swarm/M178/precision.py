"""Precision tracking on the exact controls: residuals that are at the integration/rounding level fall with the working
precision; resolved mismatches keep their digits. Run from the repository root:
    swarm/M178/run.sh swarm/M178/precision.py          (or swarm/sw run M178 swarm/M178/precision.py)
Writes swarm/M178/runs/precision.json.

Controls (all constants built at the working precision; see closure_mp's pitfall note):
  helix k = tau = 1, one full turn L = 2 pi/sqrt 2: frame returns, |dX| = pi exactly, along (1, 0, 1)/sqrt 2;
  planar control, theta in [0, 3 pi], speed 1 - (5/9) cos(2 theta/3): dX = 0, half-turn; two periods close.
"""
import json
import sys
import time
from pathlib import Path

import mpmath

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closure import closure_mp  # noqa: E402

OUT = Path(__file__).resolve().parent / 'runs'


def main():
    res = []
    for dps in (25, 40):
        with mpmath.workdps(dps + 10):
            mp = mpmath.mp
            Lh = 2 * mp.pi / mp.sqrt(2)
            T1, T2 = 3 * mp.pi, 6 * mp.pi
            pi_ref = +mp.pi
        mp = mpmath.mp
        g = lambda th: 1 - mp.mpf(5) / 9 * mp.cos(2 * th / 3)
        cases = [('helix full turn', dict(k=1, tau=1, T=Lh), 'pos - pi/L', lambda o: abs(mp.norm(o['dX']) - pi_ref)
                  / o['L'], 'theta'),
                 ('planar 1 period', dict(k=lambda th: 1 / g(th), tau=0, T=T1, speed=g), 'pos', None,
                  'pi - theta'),
                 ('planar 2 periods', dict(k=lambda th: 1 / g(th), tau=0, T=T2, speed=g), 'pos', None, 'theta')]
        for name, kw, plabel, pfun, tlabel in cases:
            t0 = time.time()
            o = closure_mp(dps=dps, N=16, stages=12, **kw)
            with mpmath.workdps(dps):
                pv = pfun(o) if pfun else o['pos']
                tv = (mp.pi - o['theta']) if tlabel == 'pi - theta' else o['theta']
                if name.startswith('helix'):
                    dirn = mp.norm(mp.matrix(o['dX']) / mp.norm(o['dX']) - mp.matrix([1, 0, 1]) / mp.sqrt(2))
                else:
                    dirn = mp.mpf(0)
            row = dict(case=name, dps=dps, N=o['N'], stages=o['stages'], position_label=plabel,
                       position=mpmath.nstr(pv, 5), frame_label=tlabel, frame=mpmath.nstr(tv, 5),
                       direction_error=mpmath.nstr(dirn, 5), change_pos=mpmath.nstr(o['change_pos'], 3),
                       change_theta=mpmath.nstr(o['change_theta'], 3), seconds=round(time.time() - t0, 1))
            print(row, flush=True)
            res.append(row)
    OUT.mkdir(exist_ok=True)
    (OUT / 'precision.json').write_text(json.dumps(res, indent=1) + '\n')
    print('DONE')


if __name__ == '__main__':
    main()
