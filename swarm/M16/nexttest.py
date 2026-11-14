"""M16: at a stage-L solution X, the conditions that stage L+1 puts on it (M9's test, exact Jacobians):
  r = level-(L+1) residual with the new top level X_{L+1} chosen optimally (= projection onto the cokernel of the
      level-(L+1) symbol; the syzygy directions vanish automatically at solutions),
  D = differential of that projected residual along T Z_L (the tangent space of the stage-L solution set),
  reported: |r| relative to the level-(L+1) inhomogeneity, rank of D (clean gap), and the part of r outside
  range(D) (what no first-order move along Z_L can remove).
At a symmetric jet the conditions vanish identically (calibration).
usage: nexttest.py jet_L{L}.npy L"""
import sys
import numpy as np
from vj import Stage
from cont import embed, scales, gauge_generators


def next_conditions(L, X, verbose=True, rgap=1e-9):
    S, Sn = Stage(L), Stage(L + 1)
    Xn = embed(S, X, Sn)
    F = Sn.residual(Xn)
    J = Sn.jacobian(Xn)
    cs, rs = scales(Sn)
    Js = (rs[:, None] * J) * cs[None, :]
    Fs = rs * F
    rows_top = Sn.rowlev == L + 1
    cols_top = Sn.collev == L + 1
    low_rows = ~rows_top
    print(f"stage {L} jet: |F_L| (scaled) = {np.linalg.norm(Fs[low_rows]):.2e}") if verbose else None
    A = Js[np.ix_(rows_top, cols_top)]                    # symbol of level L+1
    U, s, Vt = np.linalg.svd(A)
    rA = int((s > 1e-12 * s[0]).sum())
    Q = U[:, rA:]                                          # cokernel basis of the symbol (incl. syzygies)
    r = Q.T @ Fs[rows_top]
    # tangent space of Z_L at X (scaled coordinates), from the stage-L Jacobian
    JL = Js[np.ix_(low_rows, ~cols_top)]
    UL, sL, VtL = np.linalg.svd(JL)
    rL = int((sL > rgap * sL[0]).sum())
    T = VtL[rL:].T                                         # nunk_L x dimT
    # gauge-orthogonal part of T Z_L (apolar metric): remove the 5 gauge generators
    Gg = gauge_generators(S, X) / cs[~cols_top][:, None]
    Gq, _ = np.linalg.qr(Gg)
    gin = np.linalg.norm(Gg - T @ (T.T @ Gg)) / np.linalg.norm(Gg)
    Tf = T - Gq @ (Gq.T @ T)
    uf, sf, _ = np.linalg.svd(Tf, full_matrices=False)
    Tfix = uf[:, sf > 1e-8 * sf[0]]
    Df = Q.T @ Js[np.ix_(rows_top, ~cols_top)] @ Tfix
    sdf = np.linalg.svd(Df, compute_uv=False)
    rdf = int((sdf > 1e-7 * sdf[0]).sum())
    D = Q.T @ Js[np.ix_(rows_top, ~cols_top)] @ T          # d r / d (tangent coordinates)
    Ud, sd, Vtd = np.linalg.svd(D)
    rd = int((sd > 1e-7 * sd[0]).sum()) if sd.size and sd[0] > 0 else 0
    rin = Ud[:, :rd] @ (Ud[:, :rd].T @ r)
    rout = r - rin
    scale = np.linalg.norm(Fs[rows_top]) + 1e-300
    out = dict(ncok=Q.shape[1], dimT=T.shape[1], rankD=rd, sD=sd, r=np.linalg.norm(r), rel=np.linalg.norm(r) / scale,
               rout=np.linalg.norm(rout), gapL=(sL[rL - 1] / sL[0], sL[rL] / sL[0] if rL < len(sL) else 0))
    out.update(dimTfix=Tfix.shape[1], rankDfix=rdf, sDfix=sdf, gauge_in_T=gin)
    if verbose:
        print(f"  gauge generators in T Z_L to {gin:.1e}; gauge-fixed T: dim {Tfix.shape[1]}, rank D_fix {rdf} "
              f"(smallest sv {', '.join(f'{v:.1e}' for v in sdf[max(rdf - 3, 0):rdf + 2])})")
        print(f"level {L + 1}: symbol rank {rA}, cokernel {Q.shape[1]}; |r| = {out['r']:.3e} "
              f"(rel. to level-{L + 1} inhomogeneity {out['rel']:.2e}); T Z_{L} dim {T.shape[1]} "
              f"(gap {out['gapL'][0]:.1e}|{out['gapL'][1]:.1e}); rank D = {rd} "
              f"(sv {', '.join(f'{v:.1e}' for v in sd[:3])} .. {', '.join(f'{v:.1e}' for v in sd[max(rd - 2, 0):rd + 2])});"
              f" part of r outside range D: {out['rout']:.3e}", flush=True)
    return out


if __name__ == "__main__":
    X = np.load(sys.argv[1]); L = int(sys.argv[2])
    next_conditions(L, X)
