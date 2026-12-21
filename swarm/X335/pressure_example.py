"""Higher pressure realization of the same single-series example, quartic.md.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/pressure_example.py --level compare
Use --check for the qslib pass on the cached grid, --compare for the grid comparison.
"""
import argparse
import sys
import time

from compare_shear import run as compare
from elongated import ShearGraph
from quartic_example import DELTA, L, LAST, M, SAMPLES
from sheared_example import generate, ShearedExample

A, C, AMPLITUDE = 72, 48000, 96
LEVELS = {
    # panels, Gauss order, geometric ratio, n_alpha, angular cut, n_t, time cut,
    # iterations and damping. n_alpha counts a single period.
    'stable': (8, 12, 1.63, 30, 11, 176, 68, 160, .54),
    'compare': (8, 14, 1.60, 34, 12, 192, 72, 180, .50),
}


def reference(nt):
    return ShearGraph(delta=DELTA, a=A, c=C, quadratic=-.2, power=4,
                      n=nt, modes=64, ntheta=256).solve(DELTA*1.12)


class PressureExample(ShearedExample):
    def __init__(self, level='stable', force=False):
        print(f"Quartic D. delta={DELTA}, a={A}, c={C}, A_b={AMPLITUDE}, m={M}", flush=True)
        file = generate(level, force, reference, DELTA, AMPLITUDE*DELTA**3,
                        M, LEVELS, 'data_pressure_')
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
        compare(PressureExample, SAMPLES, LAST)
    else:
        e = PressureExample(args.level, force=args.fresh or not args.check)
        if args.check:
            from check_volume import check_samples
            check_samples(e.time_grid(320), 48, 20, SAMPLES, L)
    print(f"Completed in {time.monotonic()-start:.1f} s")
