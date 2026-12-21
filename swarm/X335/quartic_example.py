"""Numerical evaluation of the equilibrium equations in quartic.md.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/quartic_example.py
Use --check for the qslib pass on the cached grid, --compare for the grid comparison.
"""
import argparse
import sys
import time

import numpy as np
from compare_shear import run as compare
from elongated import ShearGraph
from meridian import maxabs
from sheared_example import generate, ShearedExample

L = 1/12
DELTA = L/4
C = 2400
A = 24
AMPLITUDE = 64
M = 6
LAST = .90*DELTA
SAMPLES = (-.070, -.043, -.023, -.018, -.015, -.013, -.011, -.008, -.004,
           0., .002, .004, .008, .010, .013, .016, LAST)
LEVELS = {
    # panels, Gauss order, geometric ratio, n_alpha, angular cut, n_t, time cut,
    # iterations and damping. n_alpha counts a single period.
    'trial': (6, 10, 1.80, 24, 8, 144, 52, 80, .70),
    'stable': (8, 12, 1.67, 30, 10, 176, 68, 120, .70),
    'compare': (9, 14, 1.56, 32, 11, 192, 64, 120, .68),
}


def reference(nt):
    return ShearGraph(delta=DELTA, a=A, c=C, quadratic=-.25, power=4,
                      n=nt, modes=68, ntheta=256).solve(DELTA*1.12)


class QuarticExample(ShearedExample):
    def __init__(self, level='stable', force=False):
        print(f"Quartic D. delta={DELTA}, a={A}, c={C}, A_b={AMPLITUDE}, m={M}", flush=True)
        file = generate(level, force, reference, DELTA, AMPLITUDE*DELTA**3,
                        M, LEVELS, 'data_quartic_')
        self.load(file, reference)
        if self.vlast.min() <= LAST:
            print("Requested flux torus extends beyond the calculation")
            sys.exit(3)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', default='stable', choices=LEVELS)
    parser.add_argument('--fresh', action='store_true')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--check', action='store_true')
    group.add_argument('--compare', action='store_true')
    args = parser.parse_args()
    start = time.monotonic()
    if args.compare:
        compare(QuarticExample, SAMPLES, LAST)
    else:
        e = QuarticExample(args.level, force=args.fresh or not args.check)
        if args.check:
            from check_volume import check_samples
            check_samples(e.time_grid(320), 48, 20, SAMPLES, L)
        else:
            for s in SAMPLES:
                if s < 0:
                    continue
                alpha, v, u, h = e.coordinates(s, 64)
                print(f"s={s:.6f} v-range {v.min():.10f} {v.max():.10f} "
                      f"max |u|={maxabs(u):.4e}, s_v min={np.min(1+h):.8f}")
    print(f"Completed in {time.monotonic()-start:.1f} s")

