"""Tangent dimensions of the flow-form jet varieties at the exact translation seed (float64, weighted scaling).
   Expected kernel of the Jacobian at stage L: dim T Z_L + L  (gauge coefficients c_1..c_L of t0(psi); Y_0(0) = 0 fixed),
   with dim T Z_L = generic 20, 28, 35, 40, 42 for L = 3..7 and 3L+14 (X15, exact) for L = 9, 10, 11 at a regular symmetric seed."""
import numpy as np, sys, time
import jax.numpy as jnp
from flowjet import make, seed_translation
def weights(S):
    w = S['w']; mons = S['mons']
    wc = np.array([mons[a][0] + mons[a][1] - 1 for a in S['yidx']]*3 + [mons[a][0] + mons[a][1] for a in S['fidx']])
    wr = np.array([k + mons[a][0] + mons[a][1] for k, a in S['kk']])
    return wc, wr
if __name__ == '__main__':
    lams = [0.6, 0.4, 0.25]
    for w in range(2, int(sys.argv[1]) if len(sys.argv) > 1 else 10):
        t0 = time.time()
        S = make(w)
        Y0, F = seed_translation(w)
        x = S['pack'](Y0, F)
        r = np.abs(np.asarray(S['resid'](jnp.asarray(x)))).max()
        J = S['jac'](x)
        wc, wr = weights(S)
        L = w + 1
        out = []
        for lam in lams:
            Js = (lam**wr)[:, None]*J*(lam**(-wc.astype(float)))[None, :]
            sv = np.linalg.svd(Js, compute_uv=False)
            sv = sv/sv[0]
            gaps = sv[:-1]/np.maximum(sv[1:], 1e-300)
            cand = np.where(sv[:-1] > 1e-11)[0]
            k = cand[np.argmax(gaps[cand])] if len(cand) else 0
            rank = k + 1 if gaps[k] > 1e3 else len(sv)
            out.append('lam %.2f: rank %d kernel %d (gap %.1e|%.1e)' % (lam, rank, S['nx'] - rank, sv[rank - 1], sv[rank] if rank < len(sv) else 0))
        exp = {3: 20, 4: 28, 5: 35, 6: 40, 7: 42}.get(L, 3*L + 14) + L
        print('stage %d: unknowns %d eqs %d |resid| %.1e; expected kernel %d; ' % (L, S['nx'], S['neq'], r, exp) + '; '.join(out) + '  [%.0fs]' % (time.time() - t0), flush=True)
