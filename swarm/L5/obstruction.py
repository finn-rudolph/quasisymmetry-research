"""Stage-N obstruction of the chart system at a solution z of the degree-(N-1) system.

Pad z to degree N; the new equations (R1,R2 at degree N-1, R3 at degree N-2, extras) are affine in the new
unknowns (degree N): r + T w. The obstruction is the part of r outside range(T): Ob = W^T r, W = left null
space of T. Identity directions give Ob = 0 automatically on Z_{N-1}; what remains are integrability conditions.
Usage: obstruction.py N-1 file.npy [fixXe] [fixC] [gauge] [extras...]
"""
import sys, numpy as np, jax.numpy as jnp
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart


def stage_rows(S):
    A, N = S.A, S.N
    nb = 2 if S.use_R2 else 1
    d1, d2 = A.deg[:S.n1], A.deg[:S.n2]
    rows = [np.where(d1 == N - 1)[0] + k * S.n1 for k in range(nb)]
    rows += [np.where(d2 == N - 2)[0] + nb * S.n1 + k * S.n2 for k in range(3 + len(S.extra))]
    return np.concatenate(rows)


def obstruction(So, z, S):
    y = S.pad_from(So, z)
    F = np.asarray(S.F(jnp.asarray(y)))
    J = np.asarray(S.Jf(jnp.asarray(y)))
    rows = stage_rows(S)
    cols = np.where(S.degy == S.N)[0]
    T = J[np.ix_(rows, cols)]
    U, sv, Vt = np.linalg.svd(T)
    rank = int(np.sum(sv > 1e-10 * sv[0]))
    W = U[:, rank:]
    lower = np.setdiff1d(np.arange(len(F)), rows)
    return dict(Ob=W.T @ F[rows], rank=rank, ncok=W.shape[1], lower_res=np.linalg.norm(F[lower]),
                newres=np.linalg.norm(F[rows]), sv=sv)


if __name__ == "__main__":
    N0, f = int(sys.argv[1]), sys.argv[2]
    fx = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != 'none' else None
    fc = float(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != 'none' else None
    g = sys.argv[5] if len(sys.argv) > 5 else 'e'
    ex = tuple(sys.argv[6:])
    So = Chart(N0, fix_Xe=fx, fix_C=fc, gauge=g, extra=ex)
    S = Chart(N0 + 1, fix_Xe=fx, fix_C=fc, gauge=g, extra=ex)
    z = np.load(f)
    o = obstruction(So, z, S)
    print(f"stage {N0 + 1}: lower residual {o['lower_res']:.1e}, new residual {o['newres']:.2e}, top rank {o['rank']}, "
          f"cokernel {o['ncok']}; |Ob| sorted: " + " ".join(f"{v:.1e}" for v in np.sort(np.abs(o['Ob']))[::-1]))
