"""Independent radial and angular grids of the sheared branch.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/compare_shear.py
"""
import sys
import time

import numpy as np
from leaves import SurfaceSamples, residuals
from meridian import dot, maxabs, rot
from sheared_example import ShearedExample, LAST, SAMPLES


def geometry(L, elongation=1.5):
    """Jacobian for the angular map to Kepler eccentric and toroidal angles."""
    x = L.X
    r = np.sqrt(dot(x,x))
    a = r-1
    z = -x[...,2:]/elongation
    R = np.sum(x[...,:2]**2,axis=-1,keepdims=True)
    e = np.sqrt(a*a+z*z)
    def angular(d):
        return ((-a*d[...,2:]/elongation-z*dot(x,d)/r)/(e*e), dot(rot(x),d)/R)
    t, u = angular(L.T)
    v, w = angular(L.Xa)
    jac = t*w-u*v
    det = dot(L.Xs, np.cross(L.T,L.Xa))
    es = det/(elongation*r*e*jac)
    return np.array([np.sqrt(R).min(),jac.min(),det.min(),es.min()])


def run(solver=ShearedExample, samples=SAMPLES, last=LAST, na=32, nt=256):
    data = [SurfaceSamples(solver(level).time_grid(nt), na)
            for level in ('stable','compare')]
    labels = sorted(set(samples+tuple(np.linspace(0.,last,15))))
    results = []
    print(f"Both evaluated at {na} line labels per period and {nt} times")
    print("s    min(rho) minJ_ang min_det min_de/ds  max|delta X|  max|delta B|"
          " max|delta Xs|  diff W1  max force   max div")
    for s in labels:
        a,b = [d.leaf(s) for d in data]
        def field(L):
            U = rot(L.X)
            return L.b*(L.T+L.cp*U/dot(U,U))
        g = np.minimum(geometry(a,data[0].src.ref.elongation),
                       geometry(b,data[1].src.ref.elongation))
        A,B = residuals(a), residuals(b)
        row = np.r_[g,maxabs(a.X-b.X),maxabs(field(a)-field(b)),maxabs(a.Xs-b.Xs),
                    abs(A['W1']-B['W1']),max(A['force'],B['force']),max(A['div'],B['div'])]
        print(f"{s: .6f} "+" ".join(f"{x:.5f}" for x in row[:4])+" "
              +" ".join(f"{x:.3e}" for x in row[4:]),flush=True)
        results.append(row)
    result = np.stack(results)
    low, high = result[:,:4].min(axis=0), result[:,4:].max(axis=0)
    print("Minima",low, "maxima", high)
    if (not np.isfinite(result).all() or low.min() <= 0 or high[0] > 1e-6
            or high[1] > 1e-6 or high[-2:].max() > 1e-8):
        print("Geometric or numerical consistency test failed")
        sys.exit(3)
    print("Grid comparison complete. This is a sampling test.")


if __name__ == '__main__':
    start = time.monotonic()
    run()
    print(f"Completed in {time.monotonic()-start:.1f} s")
