"""rank of the level-(L+1) genuine conditions on T' = {t in T Z_L : t_1 = 0} (1-jet frozen: the projector P is
constant there, so P dF is the exact derivative, syzygy rows included).  T' contains the x-scaling direction
(level-1 data are scale invariant), which maps c -> L c.  usage: rank1fix.py jets(comma) L"""
import sys
import numpy as np
from vj import Stage
from cont import embed, scales
from cgn import gnorm
L = int(sys.argv[2]); S, Sn = Stage(L), Stage(L + 1)
for f in sys.argv[1].split(','):
    X = gnorm(S, np.load(f))
    Xn = embed(S, X, Sn); F = Sn.residual(Xn); J = Sn.jacobian(Xn)
    cs, rs = scales(Sn); Js = (rs[:, None] * J) * cs[None, :]; Fs = rs * F
    tr, tc = Sn.rowlev == L + 1, Sn.collev == L + 1
    U, s, _ = np.linalg.svd(Js[np.ix_(tr, tc)]); Q = U[:, int((s > 1e-12 * s[0]).sum()):]
    _, sL, VtL = np.linalg.svd(Js[np.ix_(~tr, ~tc)]); T = VtL[int((sL > 1e-13 * sL[0]).sum()):].T
    l1 = S.collev == 1
    _, s1, V1 = np.linalg.svd(T[l1], full_matrices=True)
    k1 = int((s1 > 1e-10 * s1[0]).sum())
    Tp = T @ V1[k1:].T                                    # tangent directions with zero 1-jet component
    D = Q.T @ Js[np.ix_(tr, ~tc)] @ Tp
    sd = np.linalg.svd(D, compute_uv=False); r = int((sd > 1e-11 * sd[0]).sum())
    c = Q.T @ Fs[tr]
    Ud = np.linalg.svd(D)[0]; cout = c - Ud[:, :r] @ (Ud[:, :r].T @ c)
    print(f"{f.split('/')[-1]}: dim T {T.shape[1]}, 1-jet part rank {k1}, dim T' {Tp.shape[1]}; conditions {Q.shape[1]} "
          f"(genuine {Q.shape[1] - (L) * (L - 1) // 2}); rank on T' = {r} (tail {sd[r - 1] / sd[0]:.1e}|"
          f"{(sd[r] / sd[0] if r < len(sd) else 0):.1e}); |c| outside range {np.linalg.norm(cout) / np.linalg.norm(c):.1e} (rel)", flush=True)
