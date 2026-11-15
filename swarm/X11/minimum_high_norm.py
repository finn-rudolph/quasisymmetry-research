"""Orthogonally remove the joint constraint/objective high nullspace."""
import numpy as np
import exact_hessian as eh
from m15lib import RANKS


def feasible_optimal(Bk, y, nb=8, its=6, tol=3e-12):
    low0 = y[Bk.cL].copy()
    yn, nc, D = eh.feasible_optimal(Bk, y, nb=nb, its=its, tol=tol)
    ranks = getattr(Bk, 'ranks', RANKS)
    _, _, vft = np.linalg.svd(D['Af'], full_matrices=True)
    V0 = vft[ranks['f']:].T
    n10 = D['N10'].shape[1]
    W = np.r_[D['N10'] @ V0[:n10], V0[n10:]]
    U, sw, _ = np.linalg.svd(W, full_matrices=False)
    hi = np.r_[Bk.cH, Bk.cZ]
    h = yn[hi]
    dh = -U @ (U.T @ h)
    z = yn.copy()
    z[hi] += dh
    Dz = eh.structure(Bk, z, base_dim=nb, ranks=ranks)
    nz = float(np.hypot(np.linalg.norm(Dz['c_lo']), np.linalg.norm(Dz['c_hi'])))
    Dz['fiber_shift'] = float(np.linalg.norm(z-y))
    Dz['fiber_residual'] = float(np.linalg.norm(Dz['Uf'].T @ Dz['f']))
    Dz['minimum_high_norm'] = dict(
        old_high_norm=float(np.linalg.norm(h)), new_high_norm=float(np.linalg.norm(z[hi])),
        low_correction_norm=float(np.linalg.norm(yn[Bk.cL]-low0)),
        constraint_before_reset=float(nc), previous_value=float(D['obj']),
        relative_value_change=float((Dz['obj']-D['obj'])/max(D['obj'], 1e-300)),
        full_residual_change=float(np.linalg.norm(Bk.St.F(z)-Bk.St.F(yn))),
        flat_dimension=int(W.shape[1]), flat_lift_condition=float(sw[0]/sw[-1]))
    return z, nz, Dz
