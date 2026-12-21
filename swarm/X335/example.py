"""Reproducible spectral example with four field periods.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/example.py --level fine

Scratch files are regenerable. See numeric.md for numerical status.
"""
import argparse
import hashlib
from pathlib import Path
import sys
import time

import numpy as np
from scipy import fft
from scipy.signal import resample

from diagnose import check
from eccentric import SpectralGraph
from meridian import maxabs
from volume import Collar, Panels

L = 1/18
END = 2*L/5
OUTER = L/40
LAST = 9*L/25
PERIODS = 4
ROOT = Path(__file__).resolve().parent
SCRATCH = ROOT/'scratch'

# panels, Gauss order, geometric ratio, n_alpha, angular cut, n_t, time cut,
# maximum iteration count and damping. n_alpha counts a single field period.
LEVELS = {
    'quick': (6, 9, 2., 24, 7, 112, 34, 68, .74),
    'medium': (7, 12, 2., 40, 13, 192, 62, 94, .72),
    'fine': (8, 15, 1.85, 48, 16, 192, 72, 132, .68),
    'stable': (10, 13, 1.65, 40, 14, 192, 64, 112, .70),
}


def reference(nt):
    return SpectralGraph(delta=L/4, a=3, c=3/L**4, n=nt, modes=48).solve(END*1.12)


def digest(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def make(level='fine', force=False):
    panels, deg, ratio, na, ka, nt, kt, its, relax = LEVELS[level]
    SCRATCH.mkdir(exist_ok=True)
    file = SCRATCH/('data_'+level+'.npz')
    print("Selected", level, LEVELS[level], flush=True)
    if not force and file.exists():
        print("Using", file.name, digest(file), flush=True)
        return file
    ref = reference(nt)
    ref.residuals((-.011, -.008, -.005, 0., .01, LAST))
    model = Collar(ref, end=END, periods=PERIODS, na=na, ka=ka, kt=kt,
                   panels=panels, deg=deg, ratio=ratio)
    model.solve(OUTER, its, relax, verbose=10)
    check(model)
    if model.last_change > 5.e-9 or np.min(1+model.h) < .6:
        print("Insufficient convergence or failure of monotonicity")
        sys.exit(3)
    np.savez(file, h=model.h[:,:,0,0], rhs=model.rhs,
             grid=[END, panels, deg, ratio, PERIODS, kt, ka])
    print("Saved", file.name, digest(file), flush=True)
    return file


class Example:
    """Reconstruct constant-s surfaces from the volume-coordinate data."""
    def __init__(self, level='fine', force=False):
        file = make(level, force)
        self.load(file, reference)

    def load(self, file, reference):
        with np.load(file) as data:
            self.h, self.rhs = data['h'], data['rhs']
            end, panels, deg, ratio, periods, kt, ka = data['grid']
        self.rad = Panels(end, int(panels), int(deg), ratio)
        self.periods, self.kt, self.ka = int(periods), int(kt), int(ka)
        self.nt = self.rhs.shape[-2]
        self.ref = reference(self.nt)
        self.a_range = 2*np.pi/self.periods
        self.vmax = end
        self.den = np.min(1+self.h)
        self.vlast = end+self.rad.last@self.h
        print(f"min s_v on grid = {self.den:.9f}; end s = "
              f"[{np.min(self.vlast):.9f}, {np.max(self.vlast):.9f}]", flush=True)

    def coordinates(self, s, na):
        alpha = (self.a_range/na)*np.arange(na)
        h = resample(self.h, na, axis=1)
        v = np.full(na, s, dtype=float)
        if s <= self.rad.bounds[0]:
            return alpha, v, v*0, v*0
        for _ in range(10):
            U = self.rad.matrix(v, True)
            u = np.einsum('ij,ji->i', U, h)
            H = self.rad.matrix(v, False)
            g = np.einsum('ij,ji->i', H, h)
            err = v+u-s
            if maxabs(err) < 1.e-16:
                break
            v = v-err/(1+g)
        if maxabs(err) > 2.e-15 or v.max() > self.vmax+1.e-14:
            print("Label inversion failed", maxabs(err), v.max(), s, flush=True)
            sys.exit(3)
        return alpha, v, u, g


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', default='fine', choices=LEVELS)
    parser.add_argument('--cache', action='store_true', help="reuse a precomputed sample")
    args = parser.parse_args()
    start = time.monotonic()
    e = Example(args.level, force=not args.cache)
    for s in (0., .003, .006, .01, .014, .018, LAST):
        alpha, v, u, h = e.coordinates(s, 64)
        print(f"s={s:.6f} v-range {v.min():.10f} {v.max():.10f} "
              f"max |u|={maxabs(u):.4e}, s_v min={np.min(1+h):.8f}")
    print(f"Completed in {time.monotonic()-start:.1f} s")
