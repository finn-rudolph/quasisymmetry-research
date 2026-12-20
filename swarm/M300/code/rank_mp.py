"""M300: local dimension of V_sigma at a known point, in mpmath at high precision.

V_sigma (chart k = 1) = {xi_2m(w) = 0, m >= 1}, w = (gam, bet, rho, hF, hFF, omF, lFF, lGG).  The script prints the
singular values of the Jacobian of (xi_2, ..., xi_2M) in w, rows scaled to norm 1 and columns scaled by |w_i|
(relative perturbations).  Differences with step 10^(-dps/2), so the Jacobian is good to about dps/2 digits; a
singular value far above 10^(-dps/2) is nonzero.  Rank 8 = the point is isolated in V_sigma (up to scaling).
Usage: swarm/sw run M300 swarm/M300/code/rank_mp.py conic|pstar <dps> <M>
"""
import sys
import time

import mpmath as mp

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402
import pts  # noqa: E402

T0 = time.time()
name, dps, M = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
z = pts.conic(dps)[0] if name == 'conic' else pts.pstar(1, 1, dps)
mp.mp.dps = dps
k = z[0]
w0 = [z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2]
H = mp.mpf(10)**(-(dps // 2))


def xis(w):
    X, xi = eng.series_mp([mp.mpf(1)] + list(w), 2*M, mp)
    return [xi[2*m] for m in range(1, M+1)]


f0 = xis(w0)
print('%s, chart k = 1, %d digits, rows xi_2..xi_%d' % (name, dps, 2*M))
print('  max |xi_2m| at the point: %s   (the conic point is given to about 19 digits, P* exactly)' % mp.nstr(max(abs(v) for v in f0), 3))
cols = []
for i in range(8):
    h = H * abs(w0[i])
    w2 = list(w0)
    w2[i] += h
    f1 = xis(w2)
    cols.append([(a - b) / H for a, b in zip(f1, f0)])        # derivative with respect to log |w_i|
    print('  column %d done (%.0f s)' % (i, time.time() - T0), flush=True)
J = mp.matrix([[cols[c][r] for c in range(8)] for r in range(M)])
D = [1 / mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8))) for r in range(M)]
A = mp.matrix([[J[r, c] * D[r] for c in range(8)] for r in range(M)])
print('  row norms of the Jacobian (d xi_2m / d log w): %s' % [mp.nstr(1 / d, 3) for d in D])
for rows in sorted({8, min(M, 10), M}):
    S = mp.svd_r(A[:rows, :], compute_uv=False)
    print('  singular values, rows xi_2..xi_%d (row-scaled, relative columns): %s' % (2*rows, [mp.nstr(s, 3) for s in S]))
U, S, V = mp.svd_r(A)
print('  softest direction (d log w): %s' % [mp.nstr(V[7, c], 4) for c in range(8)])
print('  second softest: %s' % [mp.nstr(V[6, c], 4) for c in range(8)])
print('time %.0f s' % (time.time() - T0))
