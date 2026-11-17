"""M38 scan: the minimal defect as a function of ONE invariant (near-miss map along the degenerate limits).
From a converged minimum of search.py, pin the invariant I (loga, logw, logg or logh) at its current value by an extra
residual row, then move the pinned value in steps (continuation, warm starts) and re-minimise.  Printed: I, f^ without
the pin row, the other invariants.
Usage: sw run M38 scan.py --src runs/X.npz --idx 3 --kind loga --step 0.25 --nstep 10 [--beta 0 --gamma 0 --sig 0 --amax 0]
"""
import gen  # noqa
import argparse
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP

ap = argparse.ArgumentParser()
ap.add_argument('--src'); ap.add_argument('--idx', type=int, default=0); ap.add_argument('--kind', default='loga')
ap.add_argument('--step', type=float, default=0.25); ap.add_argument('--nstep', type=int, default=8)
ap.add_argument('--beta', type=float, default=0.0); ap.add_argument('--gamma', type=float, default=0.0)
ap.add_argument('--sig', type=float, default=0.0); ap.add_argument('--amax', type=float, default=0.0)
ap.add_argument('--wt', type=float, default=1.0); ap.add_argument('--maxit', type=int, default=600)
ap.add_argument('--save', default=''); ap.add_argument('--dir', type=int, default=0)
a = ap.parse_args()
d = np.load(a.src, allow_pickle=True)
p0 = np.real(d['P'][a.idx]); aref = float(d['aref'][a.idx])
G = Gen(10); G.set_chart(aref if aref > 0 else None)
sv = Solver(G, inv=(a.beta, a.gamma), sig=a.sig, amax=a.amax); vp = VP(sv, 10)


def run(p, val):
    sv.pin = (a.kind, val, a.wt)
    r = vp.lm(p[:vp.nlow], p[vp.nlow:], maxit=a.maxit, stall=60, stall_tol=1e-3, gtol=1e-6)
    p = r['p']
    sv.pin = None
    F, _, X = sv.fun(p, 10, jac=False)
    Fs, _, _, _ = vp.eval(p[:vp.nlow], p[vp.nlow:])
    inv = G.invariants(X)
    I = sv.invariant(a.kind, p, X)[0]
    print('%s = %+.3f (target %+.3f) | f^ %.3e (%s, it %d) | a %.3f G0 %+.3f W0 %+.3g |H| %.2f |Q| %.2f w=W0/H^3 %+.2e |p| %.0f'
          % (a.kind, I, val, np.linalg.norm(Fs), r['status'], r['it'], inv['a'], inv['G0'], inv['W0'], inv['hnorm'], abs(inv['Q']),
             inv['W0'] / inv['hnorm'] ** 3, np.abs(p).max()), flush=True)
    if a.save:
        np.savez('%s_%+.2f.npz' % (a.save, val), P=np.array([p]), aref=np.array([G.aref if G.aref is not None else 0.0]),
                 status=np.array([r['status']]), f=np.array([float(np.linalg.norm(Fs))]))
    return p


X, _ = G.build(p0)
I0 = sv.invariant(a.kind, p0, X)[0]
print('start: %s #%d, %s = %.3f' % (a.src, a.idx, a.kind, I0))
for sgn in ((+1, -1) if a.dir == 0 else (a.dir,)):
    p = p0.copy()
    G.set_chart(aref if aref > 0 else None)
    for k in range(0 if (sgn > 0 or a.dir) else 1, a.nstep + 1):
        an = abs(p[0]); ar = G.aref if G.aref is not None else 0.7
        if an > 1.5 * ar or an < ar / 1.5 or (G.aref is None and an > 1.2):
            Xc, _ = G.build(p); G.set_chart(float(an) if an > 1.2 else None); p = G.params_of(Xc, 9)
        p = run(p, I0 + sgn * k * a.step)
