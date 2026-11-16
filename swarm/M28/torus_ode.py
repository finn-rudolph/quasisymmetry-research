"""R5 numerical experiment (float64, CLAIM level): the per-torus kinematic system (E1), (E2) for symmetry orbits of
trigonometric degree K, as Taylor jets of degree N in t at fixed psi, in the null coordinates of the leading frame
(Z_K = 0). Levenberg-Marquardt with an analytic Jacobian (numpy).

Unknowns: Z_k(t) (k = -K..K-1, complex), H_0(t) real, H_k(t) (k = 1..K, complex). Residuals (orders 0..N-1 in t):
E1 modes 1..2K, E2 modes 1..2K, E2 mode 0 constant with c = 1; guards: Z_0(0) = H_0(0) = 0, size 1, top mode present,
a mode with index not divisible by K present (minimal period; excludes the K-fold cover of a circle), and in mode
'np' the normalised torsion |det(V, V', V'')|/(|V||V'||V''|) >= 0.05 of the field line through (theta, t) = (0, 0).
For each converged start: singular values of the matrix of Taylor coefficients of all harmonics of B (their real
span over t); sv3/sv1 < 1e-8 means B along every field line stays in a fixed plane ("planar").
usage: torus_ode.py K N nstarts seed np|eq|rk|planar_ok [maxit]   (eq: normalised torsion = 0.2 at (0,0); rk: third\n       singular value of the B-harmonic matrix >= 0.05 of the first; selftest: nstarts = 0)
"""
import sys
import numpy as np
from scipy.optimize import least_squares

K, N, nstarts, seed = (int(a) for a in sys.argv[1:5])
planar_ok = sys.argv[5] == 'planar_ok'
maxit = int(sys.argv[6]) if len(sys.argv) > 6 else 3000
nz = 2*K; nrow = 2*nz + 1 + 2*K; npar = (N + 1)*nrow; R = 2*K + 1
pid = lambda row, n: row*(N + 1) + n
fid = lambda r, n: r*(N + 1) + n
# linear maps p -> vec(Z), vec(Y), vec(H)   (complex matrices acting on the real vector p)
LZ = np.zeros((R*(N + 1), npar), complex); LH = np.zeros((R*(N + 1), npar), complex)
for n in range(N + 1):
    for i in range(2*K):
        LZ[fid(i, n), pid(2*i, n)] = 1; LZ[fid(i, n), pid(2*i + 1, n)] = 1j
    LH[fid(K, n), pid(2*nz, n)] = 1
    for j in range(1, K + 1):
        LH[fid(K + j, n), pid(2*nz + 2*j - 1, n)] = 1; LH[fid(K + j, n), pid(2*nz + 2*j, n)] = 1j
        LH[fid(K - j, n), pid(2*nz + 2*j - 1, n)] = 1; LH[fid(K - j, n), pid(2*nz + 2*j, n)] = -1j
rev = np.array([fid(R - 1 - r, n) for r in range(R) for n in range(N + 1)])
LY = np.conj(LZ[rev])
# t-derivative (R x N) and k * truncation (R x N)
Dm = np.zeros((R*N, R*(N + 1))); Km = np.zeros((R*N, R*(N + 1)))
for r in range(R):
    for a in range(N):
        Dm[r*N + a, fid(r, a + 1)] = a + 1
        Km[r*N + a, fid(r, a)] = r - K
TZ, TY, TH = Dm @ LZ, Dm @ LY, Dm @ LH
KZ, KY, KH = Km @ LZ, Km @ LY, Km @ LH
# product structure
tO, tA, tB = [], [], []
for j in range(R):
    for k in range(R):
        for a in range(N):
            for b in range(N - a):
                tO.append((j + k)*N + a + b); tA.append(j*N + a); tB.append(k*N + b)
tO, tA, tB = map(np.array, (tO, tA, tB))
nout = (2*R - 1)*N

def SAB(Bv):
    S = np.zeros((nout, R*N), complex); np.add.at(S, (tO, tA), Bv[tB]); return S

def SBA(Av):
    S = np.zeros((nout, R*N), complex); np.add.at(S, (tO, tB), Av[tA]); return S

rows_pos = np.array([o*N + a for o in range(2*K + 1, 4*K + 1) for a in range(N)])
rows_0 = np.array([2*K*N + a for a in range(N)])
notdiv = np.array([(k % K) != 0 for k in range(-K, K + 1)]) if K > 1 else np.ones(R, bool)
i0 = np.array([fid(r, 0) for r in range(R)])
sumrows = np.zeros((N, R*N)); 
for r in range(R):
    for a in range(N):
        sumrows[a, r*N + a] = 1
VZ, VH = sumrows @ TZ, sumrows @ TH          # Taylor coefficients of zeta_t, z_t at w = 1

def guards(p):
    Z0, H0 = (LZ @ p)[i0], (LH @ p)[i0]
    a0 = np.abs(Z0)**2 + np.abs(H0)**2
    size = a0.sum() - a0[K]
    top = abs(Z0[0])**2                      # |Y_K(0)| = |Z_{-K}(0)|
    prim = (a0*notdiv).sum() if K > 1 else 1.0
    vz, vh = VZ @ p, (VH @ p).real
    V = np.array([vz.real, vz.imag, vh])
    v0, v1, v2 = V[:, 0], V[:, 1], 2*V[:, 2]
    det = np.linalg.det(np.array([v0, v1, v2]))/(np.linalg.norm(v0)*np.linalg.norm(v1)*np.linalg.norm(v2) + 1e-300)
    g = [Z0[K].real, Z0[K].imag, H0[K].real, size - 1.0, max(0.0, 0.05 - top), max(0.0, 0.05 - prim)]
    if sys.argv[5] == 'np':
        g.append(max(0.0, 0.05 - abs(det)))
    elif sys.argv[5] == 'eq':
        g.append(det - 0.2)
    elif sys.argv[5] == 'rk':                # rank guard: third singular value of the B-harmonic Taylor matrix
        sv = bsv(p)
        g.append(max(0.0, 0.05 - sv[2]/sv[0]))
    return np.array(g), det

def bsv(p):
    """singular values of the Taylor matrix of all harmonics of B (last Taylor column dropped: truncation junk)"""
    M = np.concatenate([(TZ @ p).reshape(R, N)[:, :N - 1], (TH @ p).reshape(R, N)[:, :N - 1]])
    return np.linalg.svd(np.concatenate([M.real, M.imag]), compute_uv=False)

def supports(p, tol=1e-6):
    Z = np.abs((LZ @ p).reshape(R, N + 1))[:, :N]; H = np.abs((LH @ p).reshape(R, N + 1))[:, :N]
    top = max(Z.max(), H.max())
    dZ = np.abs((TZ @ p).reshape(R, N))[:, :N - 1]; dH = np.abs((TH @ p).reshape(R, N))[:, :N - 1]
    f = lambda A: [k - K for k in range(R) if A[k].max() > tol*top]
    return f(Z), f(H), f(dZ), f(dH)

def eqs(p, jac=False):
    dZ, dY, dH = TZ @ p, TY @ p, TH @ p
    kZ, kY, kH = KZ @ p, KY @ p, KH @ p
    SdY, SdZb, SdH, SdHb = SAB(dY), SBA(dZ), SAB(dH), SBA(dH)
    e1 = SdY @ dZ + SdH @ dH
    SkZ, SdYb, SkY, SkH = SAB(kZ), SBA(dY), SAB(kY), SAB(kH)
    e2 = SkZ @ dY + SkY @ dZ + 2*(SkH @ dH)
    r = np.concatenate([e1[rows_pos].real, e1[rows_pos].imag, e2[rows_pos].real, e2[rows_pos].imag,
                        e2[rows_0][1:].imag, [e2[rows_0][0].imag + 2.0]])
    if not jac:
        return r
    J1 = SdY @ TZ + SdZb @ TY + (SdH + SdHb) @ TH
    J2 = SkZ @ TY + SdYb @ KZ + SkY @ TZ + SdZb @ KY + 2*(SkH @ TH + SdHb @ KH)
    J = np.concatenate([J1[rows_pos].real, J1[rows_pos].imag, J2[rows_pos].real, J2[rows_pos].imag,
                        J2[rows_0][1:].imag, J2[rows_0][:1].imag])
    return r, J

def fun(p):
    return np.concatenate([eqs(p), 10*guards(p)[0]])

def jacf(p):
    _, J = eqs(p, jac=True)
    g0 = guards(p)[0]; h = 1e-7
    Jg = np.empty((len(g0), npar))
    for i in range(npar):
        q = p.copy(); q[i] += h
        Jg[:, i] = (guards(q)[0] - g0)/h
    return np.concatenate([J, 10*Jg])

if __name__ == '__main__':
    rng = np.random.default_rng(seed)
    if nstarts == 0:                          # self-test of the analytic Jacobian
        p = rng.normal(size=npar); _, J = eqs(p, jac=True); h = 1e-6
        Jn = np.array([(eqs(p + h*e) - eqs(p - h*e))/(2*h) for e in np.eye(npar)]).T
        print('Jacobian self-test: max|J - J_fd| =', np.abs(J - Jn).max(), ' max|J| =', np.abs(J).max()); sys.exit()
    nconv = nplanar = 0; best = 1e9
    for s in range(nstarts):
        p0 = (rng.normal(size=(nrow, N + 1))*(0.6**np.arange(N + 1))).ravel()
        sol = least_squares(fun, p0, jac=jacf, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=maxit)
        r = eqs(sol.x); g, det = guards(sol.x)
        conv = np.abs(r).max() < 1e-10 and np.abs(g).max() < 1e-10
        sv = bsv(sol.x)
        planar = sv[2] < 1e-8*sv[0]
        nconv += conv; nplanar += (conv and planar)
        if conv or s < 3:
            print(f'start {s:3d}: max|eq| = {np.abs(r).max():.1e} guard = {np.abs(g).max():.1e} |det| = {abs(det):.3f} '
                  f'span sv = {sv[0]:.1e} {sv[1]:.1e} {sv[2]:.1e} {sv[3]:.1e} nfev = {sol.nfev} '
                  f'{"SOLUTION " + ("planar" if planar else "NON-PLANAR") if conv else ""}', flush=True)
            if conv and not planar:
                sz, sh, dz, dh = supports(sol.x)
                print(f'      harmonics present: zeta {sz}, z {sh};  time-dependent: zeta {dz}, z {dh}', flush=True)
        best = min(best, np.abs(r).max() + np.abs(g).max())
    print(f'K = {K}, N = {N}, {npar} unknowns, {len(fun(np.zeros(npar) + 0.1))} residuals, mode = {sys.argv[5]}, '
          f'maxit = {maxit}: {nconv}/{nstarts} converged, of which {nplanar} planar (harmonics of B span <= 2 real dims); '
          f'best residual+guard of all starts = {best:.1e}')
