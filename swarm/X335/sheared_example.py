"""Finite sheared example of shear.md in the fixed-volume representation.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/sheared_example.py
Add --check for the qslib pass on the cached grid, or --fresh to force regeneration.
"""
import argparse
import sys
import time
import numpy as np
from diagnose import check
from elongated import ShearGraph
from example import Example, SCRATCH, digest
from meridian import maxabs
from volume import Collar
from scipy.signal import resample

L = 1/12
END = 3*L/10
OUTER = L/100
LAST = .0225
PERIODS = 4
SAMPLES = (-.070, -.043, -.023, -.018, -.015, -.013, -.011, -.008, -.004,
           0., .002, .004, .008, .012, .016, .020, LAST)
LEVELS = {
    # panels, Gauss order, geometric ratio, n_alpha, angular cut, n_t, time cut,
    # iterations and damping. n_alpha counts a single period.
    'trial': (7, 10, 1.90, 24, 8, 144, 52, 94, .70),
    'stable': (9, 12, 1.72, 30, 10, 176, 68, 120, .70),
    'compare': (10, 14, 1.63, 32, 11, 192, 64, 120, .68),
}


def reference(nt):
    return ShearGraph(delta=L/4, a=24, c=144000, quadratic=-.25,
                      n=nt, modes=68, ntheta=256).solve(END*1.12)


def generate(level, force, resolve, end, outer, periods, levels, prefix):
    panels, deg, ratio, na, ka, nt, kt, its, relax = levels[level]
    SCRATCH.mkdir(exist_ok=True)
    file = SCRATCH/(prefix+level+'.npz')
    print("Selected", level, levels[level], "terminal v", end, "amplitude", outer, flush=True)
    if not force and file.exists():
        print("Using", file.name, digest(file), flush=True)
        return file
    ref = resolve(nt)
    ref.audit(16)
    model = Collar(ref, end=end, periods=periods, na=na, ka=ka, kt=kt,
                   panels=panels, deg=deg, ratio=ratio)
    model.solve(outer, its, relax, verbose=10)
    check(model)
    if model.last_change > 5.e-9 or np.min(1+model.h) < .6:
        print("Insufficient convergence or failure of monotonicity")
        sys.exit(3)
    np.savez(file, h=model.h[:,:,0,0], rhs=model.rhs,
             grid=[end, panels, deg, ratio, periods, kt, ka])
    print("Saved", file.name, digest(file), flush=True)
    return file


def make(level='stable', force=False):
    return generate(level, force, reference, END, OUTER, PERIODS, LEVELS, 'data_shear_')


class ShearedExample(Example):
    def __init__(self, level='stable', force=False):
        self.load(make(level, force), reference)
        if self.vlast.min() <= LAST:
            print("Requested flux torus extends beyond the calculation")
            sys.exit(3)

    def time_grid(self, n):
        """Evaluate the Kepler graph directly on a finer time mesh.

        For z_v keep precisely the same trigonometric polynomial. The
        rotational X0 and the small column P are resampled from the graph.
        """
        if n < self.nt:
            raise ValueError("This pass is only for oversampling")
        self.rhs = resample(self.rhs, n, axis=2)
        self.nt = self.ref.n = n
        self.ref.t = (2*np.arccos(np.longdouble(-1))/n)*np.arange(n)
        print("Time grid for checking", n, flush=True)
        return self


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', default='stable', choices=LEVELS)
    parser.add_argument('--fresh', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    start = time.monotonic()
    e = ShearedExample(args.level, force=args.fresh or not args.check)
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
