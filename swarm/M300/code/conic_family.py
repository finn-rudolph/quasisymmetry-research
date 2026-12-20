"""M300: is the conic a smooth isolated point of V_sigma in the chart k = 1?  The Jacobian of (xi_2, ..., xi_16) in the
8 unknowns has one (numerically) null direction v there.  Follow the curve {xi_2 = ... = xi_14 = 0} through the conic
(pseudo-arclength: v . (w - w0) = delta) and look at the equations NOT used: d_m = |xi_2m| / |grad xi_2m|, m = 8..11.
A family of solutions gives d_m at rounding level for every delta; a multiple isolated point gives d_m ~ delta^2.
float64, engine A.  Usage: swarm/sw run M300 swarm/M300/code/conic_family.py [conic|pstar]"""
import sys
import numpy as np
sys.path.insert(0, 'swarm/M300/code')
import eng, pts, search as S

name = sys.argv[1] if len(sys.argv) > 1 else 'conic'
z = pts.conic()[0] if name == 'conic' else pts.pstar(1, 1)
w0 = S.to_k1([float(v) for v in z])
MU = 7
r, kn, xi = S.F(w0[None], 11, False)
for h in (1e-5, 1e-6, 1e-7):
    J = S.jac(w0[None], r, 11, False, h=h)[0]
    D = 1 / np.sqrt(np.sum(J**2, axis=1))
    print('h = %.0e: singular values of the row-scaled Jacobian, rows xi_2..xi_16: %s' % (h, np.array2string(np.linalg.svd((J*D[:, None])[:8], compute_uv=False), precision=2)))
    print('            rows xi_2..xi_22: %s' % np.array2string(np.linalg.svd(J*D[:, None], compute_uv=False), precision=2))
J = S.jac(w0[None], r, 11, False, h=1e-7)[0]
D = 1 / np.sqrt(np.sum(J**2, axis=1))
U, s, Vt = np.linalg.svd((J*D[:, None])[:MU])
v = np.linalg.svd(J*D[:, None])[2][-1]
print('null direction v (gam, bet, rho, hF, hFF, omF, lFF, lGG) =', np.array2string(v, precision=5))
print('\n delta      |w - w0|   Newton res   d_8       d_9       d_10      d_11      |KC|')
for delta in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1, -1e-2, -1e-1):
    w = w0 + delta * v
    for it in range(30):
        r, kn, xi = S.F(w[None], MU, False)
        Jm = S.jac(w[None], r, MU, False, h=1e-7)[0]
        Dm = 1 / np.sqrt(np.sum(Jm**2, axis=1))
        A = np.vstack([Jm * Dm[:, None], v[None]])
        b = np.concatenate([r[0] * Dm, [v @ (w - w0) - delta]])
        dw = -np.linalg.solve(A, b)
        w = w + dw
        if np.max(abs(dw)) < 1e-14:
            break
    d, kn, xi = S.checks(w[None])
    print(' %+.0e  %.3e  %.1e      %.1e   %.1e   %.1e   %.1e   %.3e' % (delta, np.linalg.norm(w - w0), np.max(abs(b)), d[0, 7], d[0, 8], d[0, 9], d[0, 10], kn[0]))
    if abs(delta) == 1e-1:
        print('      w =', np.array2string(w, precision=8))
