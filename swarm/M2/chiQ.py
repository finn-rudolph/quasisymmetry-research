"""The third-order hidden condition chi: at stage N of the system augmented by the Raychaudhuri equation rho,
the cokernel of the top block has a new part involving the rho rows (dimension C(N-2,2)); its restriction to the
rho rows is {f -> (Q(d) g(d) f)(0), g in P_{N-4}} if the free top data of rho are Q-harmonic.  At N = 4 it is the
single functional f -> Q(d) f (0): this gives Q.  Q is mapped to Cartesian covectors and compared with B, grad p,
u, grad b, grad P (P = p + b/2).
Usage: chiQ.py file.npy N0 gauge [sfix] [es=..] [free] [Nmax=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import make_chart, transfer, eq_levels

f, N0, g = sys.argv[1], int(sys.argv[2]), sys.argv[3]
sfix, free = 'sfix' in sys.argv, 'free' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
Nmax = next((int(a[5:]) for a in sys.argv if a.startswith('Nmax=')), 6)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
z = np.load(f)
for N in range(4, Nmax + 1):
    S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es, extra=('ray',))
    y = transfer(So, z, S)
    J = np.asarray(S.Jf(jnp.asarray(y)))
    lv = eq_levels(S)
    rows = np.where(lv == N)[0]
    cols = np.where(S.degy == N)[0]
    T = J[np.ix_(rows, cols)]
    U, sv, Vt = np.linalg.svd(T)
    r = int(np.sum(sv > 1e-10 * sv[0]))
    W = U[:, r:]                                  # left null space of the top block
    # rho rows: the last block of the residual (extra 'ray' comes after R3be), degree N-2 part
    nb = 2 if S.use_R2 else 1
    n1, n2 = S.n1, S.n2
    ray0 = nb * n1 + 3 * n2
    rho_rows_all = np.arange(ray0, ray0 + n2)
    deg2 = S.A.deg[:n2]
    rho_top = rho_rows_all[deg2 == N - 2]
    pos = np.array([np.where(rows == i)[0][0] for i in rho_top])
    Wr = W[pos, :]
    s2 = np.linalg.svd(Wr, compute_uv=False)
    k = int(np.sum(s2 > 1e-8 * max(s2[0], 1e-300)))
    print(f"N={N}: top block {T.shape}, rank {r}, cokernel {W.shape[1]}; rank of its rho-row part = {k} "
          f"(C(N-2,2) = {(N-2)*(N-3)//2}); sv: " + " ".join(f"{v:.1e}" for v in s2[:k + 2]), flush=True)
    if N == 4 and k >= 1:
        u_, s_, vt_ = np.linalg.svd(Wr)
        lam = u_[:, 0]                             # functional on the 6 degree-2 coefficients of rho
        monos = [tuple(S.A.monos[i]) for i in np.where(S.A.deg[:n2] == 2)[0]]
        Q = np.zeros((3, 3))
        for c, m in zip(lam, monos):
            idx = [i for i in range(3) for _ in range(m[i])]
            if idx[0] == idx[1]:
                Q[idx[0], idx[0]] = c / 2
            else:
                Q[idx[0], idx[1]] = Q[idx[1], idx[0]] = c / 2
        d = S.parts(jnp.asarray(y))
        Xq = np.array([[float(d['Xq'][i][k_][0]) for k_ in range(3)] for i in range(3)])   # rows: X_p, X_b, X_3
        Qc = Xq.T @ Q @ Xq                         # Cartesian symbol: sum Q^{ij} X_i X_j
        Qc /= np.max(np.abs(np.linalg.eigvalsh(Qc)))
        ev, evec = np.linalg.eigh(Qc)
        Bv = np.array([float(d['B'][k_][0]) for k_ in range(3)])
        Dl = np.linalg.det(Xq)
        gp = np.cross(Xq[1], Xq[2]) / Dl; gb = np.cross(Xq[2], Xq[0]) / Dl; g3 = np.cross(Xq[0], Xq[1]) / Dl
        C0 = float(d['C'][0]); bb = Bv @ Bv
        u = (C0 * Bv + np.cross(gp, Bv)) / bb
        gP = gp + gb / 2
        gPperp = gP - (gP @ Bv) * Bv / bb
        print(f"   Q (chart) =\n{np.array2string(Q, precision=4)}\n   Q (Cartesian, normalised) eigenvalues {ev}", flush=True)
        names = dict(B=Bv, gradp=gp, u=u, gradb=gb, gradP=gP, gradPperp=gPperp, ucrossB=np.cross(u, Bv))
        for nm, v in names.items():
            vn = v / np.linalg.norm(v)
            print(f"   Q({nm}) = {vn @ Qc @ vn:+.4f}   |Q {nm}| = {np.linalg.norm(Qc @ vn):.4f}", flush=True)
        for i in range(3):
            e = evec[:, i]
            print(f"   eigvec {i} (ev {ev[i]:+.4f}): cos with B {abs(e @ Bv)/np.linalg.norm(Bv):.4f}, gradp {abs(e @ gp)/np.linalg.norm(gp):.4f}, "
                  f"u {abs(e @ u)/np.linalg.norm(u):.4f}, gradP_perp {abs(e @ gPperp)/np.linalg.norm(gPperp):.4f}, gradb {abs(e @ gb)/np.linalg.norm(gb):.4f}", flush=True)
    if N == 4:
        Qsave = Q.copy()
    if N >= 5:
        # functionals f -> (Q(d) d^beta f)(0) on the degree-(N-2) monomial coefficients of rho
        A = S.A
        mon_top = [tuple(A.monos[i]) for i in np.where(A.deg[:n2] == N - 2)[0]]
        betas = [tuple(A.monos[i]) for i in np.where(A.deg == N - 4)[0]]
        from math import factorial
        def dfun(alpha, mono):          # (d^alpha x^mono)(0)
            return float(np.prod([factorial(m) for m in mono])) if tuple(alpha) == tuple(mono) else 0.0
        F = np.zeros((len(mon_top), len(betas)))
        for jb, bt in enumerate(betas):
            for i in range(3):
                for j in range(3):
                    al = list(bt); al[i] += 1; al[j] += 1
                    for im, m in enumerate(mon_top):
                        F[im, jb] += Qsave[i, j] * dfun(al, m)
        qa, _ = np.linalg.qr(F)
        u_, s_, vt_ = np.linalg.svd(Wr, full_matrices=False)
        qb = u_[:, :k]
        cosines = np.linalg.svd(qa.T @ qb, compute_uv=False)
        print(f"   N={N}: principal cosines between rho-row cokernel and {{Q(d) d^beta}}: min {cosines.min():.6f} "
              f"(dims {qa.shape[1]}, {qb.shape[1]})", flush=True)
