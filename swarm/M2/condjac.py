"""Conditions on the low jet: at a low jet yL in Z_K0, the stage-N extension conditions r_H = (I - M M^+) h and
their Jacobian restricted to the tangent space of Z_K0.  Prints rank and singular values.
Usage: condjac.py file.npy N0 K0 N1,N2,... [free] [gs] [es=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import Chart, Elim

f, N0, K0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
Ns = [int(v) for v in sys.argv[4].split(',')]
gauge = 's' if 'gs' in sys.argv else 'e'
fes = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
kw = dict(fix_Xe=1.0, fix_C=0.7, gauge=gauge, fix_es=fes)
So = Chart(N0, **kw)
z = np.load(f)
for N in Ns:
    S = Chart(N, **kw)
    y = S.pad_from(So, z) if N > N0 else np.array(z)[:S.ny] if N == N0 else None
    if N < N0:   # truncate: keep coefficients of level <= N
        Sx = Chart(N, **kw)
        y = np.zeros(Sx.ny)
        Xo, bo, Co, Do = So.unpack(jnp.asarray(z))
        o = Sx.off
        for k in range(3):
            y[o[k]:o[k + 1]] = np.asarray(Xo[k])[[So.A.index[tuple(Sx.A.monos[i])] for i in Sx.xfree[k]]]
        y[o[3]:o[4]] = np.asarray(bo)[[So.A.index[tuple(Sx.A.monos[i])] for i in Sx.bfree]]
        y[o[4]:o[5]] = np.asarray(Co)[[So.A.index[tuple(Sx.A.monos[i])] for i in Sx.cfree]]
        y[o[5]:o[6]] = np.asarray(Do)[[So.A.index[tuple(Sx.A.monos[i])] for i in Sx.pfree]]
        S = Sx
    E = Elim(S, K0)
    yL, _ = E.split(y)
    M, h = E.Mh(yL)
    U, sv, Vt = np.linalg.svd(M, full_matrices=False)
    r = int(np.sum(sv > 1e-10 * sv[0]))
    w = -Vt[:r].T @ ((U[:, :r].T @ h) / sv[:r])
    rH = M @ w + h
    J = E.JL(yL, w)
    JLo, JH = J[E.eL], J[E.eH]
    Ur = U[:, :r]
    Jr = JH - Ur @ (Ur.T @ JH)
    u2, s2, v2 = np.linalg.svd(JLo)
    rl = int(np.sum(s2 > 1e-10 * s2[0]))
    T = v2[rl:].T                      # tangent space of Z_K0 (low equations only)
    s3 = np.linalg.svd(Jr @ T, compute_uv=False)
    r3 = int(np.sum(s3 > 1e-8 * s3[0]))
    nid = sum(int(np.sum(S.A.deg == k)) for k in range(K0 - 2, N - 2))   # closure identities among high eqs
    print(f"N={N} K0={K0}: rank M={r} (eqH {M.shape[0]}, ids {nid}) -> genuine conds {M.shape[0]-r-nid}; dim T Z_K0={T.shape[1]} "
          f"(nL {E.nL}, rank J_low {rl}); |r_H|={np.linalg.norm(rH):.2e}; rank(J_r on T)={r3}", flush=True)
    print("   sv(J_r on T): " + " ".join(f"{v:.1e}" for v in s3[:min(len(s3), 40)]), flush=True)
    # Newton step on T for the conditions
    dT = -np.linalg.lstsq(Jr @ T, rH, rcond=1e-12)[0]
    print(f"   min-norm Newton step on T: |step|={np.linalg.norm(dT):.2e}", flush=True)
