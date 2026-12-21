"""qslib tests on the *numerical* volume-gauge reconstruction.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_volume.py

The input jets come from interpolation of the numerical X and b, never from
solving for a derivative by the target force or divergence equation.
"""
import argparse
import sys
import time

import jax
jax.config.update('jax_enable_x64', True)
import jax.numpy as j
import numpy as np
from scipy import fft
from qslib.acceptance import (force_residual, killing_defect, make_diag_map,
                              qs_surface_metrics)
from example import L, LEVELS, Example
from leaves import SAMPLES, SurfaceSamples, da, residuals
from meridian import diff, maxabs, rot


def prepare(samples, labels):
    coeffs, profiles, checks = [], [], []
    print("Stationary magnetic-time Fourier interpolation on fixed flux surfaces")
    print("s    analytic-vs-FFT errors: X_t  (X_s)_t  X_alpha  (X_alpha)_t   "
          "direct max |div|  max |force|  |force|/scale  W_1")
    for s in labels:
        leaf = samples.leaf(s)
        c0 = leaf.X
        cs = leaf.Xs
        ca = leaf.Xa-rot(leaf.X)
        err = [maxabs(diff(c0)-leaf.T), maxabs(diff(cs)-leaf.Ts),
               maxabs(da(c0, samples.periods)-ca), maxabs(diff(ca)-leaf.Ta+rot(leaf.T))]
        report = residuals(leaf)
        print(f"{s: .5f} "+" ".join(f"{e:.3e}" for e in err)+
              f"    {report['div']:.3e}   {report['force']:.3e}   "
              f"{report['rel']:.3e}   {report['W1']:.3e}", flush=True)
        checks.append(report)
        grid = np.stack((c0, cs, ca), axis=1)
        n = len(leaf.t)
        c = fft.rfft(grid, axis=2)*(2/n)
        c[:,:,0] *= .5
        if n%2 == 0:
            c[:,:,-1] *= .5
        # The Fourier interpolation is in t, not in physical azimuth.
        coeffs.append(np.asarray(c, dtype=np.complex128))
        profiles.append((s, leaf.b, leaf.beta, leaf.zeta, leaf.cp, leaf.cps))
    return np.array(coeffs), np.asarray(profiles, dtype=float), checks


def make_local_diag(C, profiles, periods, offset=L):
    """First transverse jets and full trigonometric dependence along each line.

    qslib differentiates the local chart around each sample. X_t multiplied by
    b is tangent to the line, so even grad(B.grad|B|) needs only one transverse
    derivative and up to three time derivatives. No interpolation between
    different local Taylor polynomials is meant. In a sheared rotational
    interval the extra term is a multiple of grad(phi), and all azimuthal
    derivatives are exact by rotation.
    """
    re, im = j.asarray(C.real), j.asarray(C.imag)
    P = j.asarray(profiles)
    n, m = C.shape[1], C.shape[3]
    freq = j.arange(m, dtype=j.float64)[:,None]
    step = 2*np.pi/(periods*n)
    sheared = np.any(profiles[:,4:] != 0)

    def evaluate(q, field=False):
        s,t,a = q
        i = j.argmin(j.abs(P[:,0]-s))
        index = j.rint(a/step)
        k = index.astype(j.int32)%n
        weights = j.array([1., s-P[i,0], a-step*index])
        r = j.tensordot(weights, re[i,k], axes=1)
        h = j.tensordot(weights, im[i,k], axes=1)
        co, si = j.cos(t*freq), j.sin(t*freq)
        if field:
            b = P[i,1]*(1+P[i,2]*(s-P[i,0]))
            x,y,z = j.sum(-b*freq*(r*si+h*co), axis=0)
            if sheared:
                X,Y,_ = j.sum(r*co-h*si, axis=0)
                cp = b*(P[i,4]+P[i,5]*(s-P[i,0]))/(X*X+Y*Y)
                x,y = x-cp*Y,y+cp*X
        else:
            x,y,z = j.sum(r*co-h*si, axis=0)
        return j.array((x*j.cos(a)-y*j.sin(a), x*j.sin(a)+y*j.cos(a), z))

    return make_diag_map(lambda q: evaluate(q), lambda q: q[0]+offset,
                         Bfun=lambda q: evaluate(q, True))


def run(level, na, ntimes):
    check_samples(Example(level), na, ntimes)


def check_samples(src, na, ntimes, labels=SAMPLES, offset=L):
    samples = SurfaceSamples(src, na)
    periods = samples.periods
    C,P,checks = prepare(samples, labels)
    del src, samples
    diag = make_local_diag(C, P, periods, offset)
    # Offset from collocation time nodes and cover all physical periods.
    times = (2*np.pi/ntimes)*(np.arange(ntimes)+.374)
    angles = 2*np.pi*np.arange(na*periods)/(na*periods)
    aa,tt = np.meshgrid(angles,times,indexing='ij')
    count = tt.size
    batch = na*periods
    print(f"qslib, float64 AD, {count} points/torus, batch={batch}")
    print("s       min_det min_B   Bvar     max_div    |JxB-dp|  rel_force  "
          "two_term   current    triple     max_Bgradpsi")
    saved = []
    results = []
    for s,b,beta,zeta,cp,cps in P:
        pprime = b*b*zeta
        q = np.stack([np.full_like(tt,s),tt,aa],axis=-1).reshape(-1,3)
        rows = [diag(part) for part in np.split(q, ntimes)]
        d = {k:np.concatenate([r[k] for r in rows]) for k in rows[0]}
        metrics = qs_surface_metrics(d)
        err = force_residual(d,pprime)
        fa = maxabs(d['JxB']-pprime*d['gpsi'])
        tang = maxabs(np.sum(d['gpsi']*d['B'],axis=1))
        print(f"{s: .5f} {np.min(d['detJ']):.5f} {np.min(d['modB']):.5f} "
              f"{metrics['Bvar']:.5f} {maxabs(d['div']):.3e} {fa:.3e} {err:.3e} "
              f"{metrics['two_term']:.3e} {metrics['current']:.3e} "
              f"{metrics['triple']:.3e} {tang:.2e}", flush=True)
        saved.append({k:d[k] for k in ('x','B','dB','gpsi')})
        results.append([np.min(d['detJ']), np.min(d['modB']), maxabs(d['div']),
                        fa, err, metrics['triple'], tang])
    all_rows = {k:np.concatenate([r[k] for r in saved]) for k in saved[0]}
    kd = killing_defect(all_rows)
    field = killing_defect({**all_rows,'gpsi': np.zeros_like(all_rows['gpsi'])})
    print("Killing defect, field and label", kd['defect'], "second",kd['second'])
    print("Killing defect, field alone", field['defect'], "second",field['second'])
    r = np.array(results)
    print("Maximum divergence, force (abs/relative), tangency",
          r[:,2].max(),r[:,3].max(),r[:,4].max(),r[:,-1].max())
    if (not np.isfinite(r).all() or np.min(r[:,:2]) <= 0 or r[-1,5] < 1.e-5
            or field['defect'] < 1.e-8 or kd['defect'] < 1.e-5):
        print("Numerical geometry or signal test failed")
        sys.exit(3)
    print("Numerical checks complete. Residuals are reported, not used as a proof.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', choices=LEVELS, default='fine')
    parser.add_argument('--na', type=int, default=48)
    parser.add_argument('--ntimes', type=int, default=20)
    args = parser.parse_args()
    start = time.monotonic()
    run(args.level, args.na, args.ntimes)
    print(f"Completed in {time.monotonic()-start:.1f} s")
