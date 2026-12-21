"""M300: the null direction at the conic (and at P*), in mpmath.

1. Polish the point: Newton on xi_2..xi_16 = 0 in the chart k = 1 (8 unknowns) if the Jacobian is regular, else
   Gauss-Newton on xi_2..xi_22.
2. Singular values of the row-scaled Jacobian of (xi_2..xi_22) in the 8 unknowns (differences with step 1e-18).
3. Follow {xi_2 = ... = xi_14 = 0} with v . (w - w0) = delta, Newton to 1e-24, and evaluate the equations not used,
   xi_16..xi_22, as d_m = |xi_2m| / |grad xi_2m|.  A family: d_m at the Newton tolerance.  An isolated multiple
   point: d_m ~ delta^2.
Usage: swarm/sw run M300 swarm/M300/code/family_mp.py conic|pstar [deltas...]
"""
import sys
import time
import mpmath as mp
sys.path.insert(0, 'swarm/M300/code')
import eng, pts

mp.mp.dps = 34
T0 = time.time()
name = sys.argv[1]
deltas = [mp.mpf(s) for s in sys.argv[2:]] or [mp.mpf('1e-3'), mp.mpf('1e-2'), mp.mpf('1e-1')]
z = pts.conic()[0] if name == 'conic' else pts.pstar(1, 1)
mp.mp.dps = 34
k = z[0]
w0 = [z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2]
H = mp.mpf(10)**(-18)


def xis(w, M):
    X, xi = eng.series_mp([mp.mpf(1)] + list(w), 2*M, mp)
    return [xi[2*m] for m in range(1, M+1)]


def jacobian(w, M):
    f0 = xis(w, M)
    cols = []
    for i in range(8):
        h = H * max(abs(w[i]), mp.mpf('0.01'))
        w2 = list(w)
        w2[i] += h
        f1 = xis(w2, M)
        cols.append([(a - b) / h for a, b in zip(f1, f0)])
    return f0, mp.matrix([[cols[c][r] for c in range(8)] for r in range(M)])


def rowscale(J):
    return [1 / mp.sqrt(mp.fsum(J[r, c]**2 for c in range(J.cols))) for r in range(J.rows)]


def lsq(A, b):
    return mp.lu_solve(A.T * A, A.T * b) if A.rows != A.cols else mp.lu_solve(A, b)


print('%s, chart k = 1: w0 = %s' % (name, [mp.nstr(x, 12) for x in w0]), flush=True)
# 1. polish with all 11 equations (Gauss-Newton; converges only quadratically if the point is a regular zero)
w = list(w0)
for it in range(4):
    f, J = jacobian(w, 11)
    D = rowscale(J)
    A = mp.matrix([[J[r, c] * D[r] for c in range(8)] for r in range(11)])
    b = mp.matrix([f[r] * D[r] for r in range(11)])
    U, S, V = mp.svd_r(A)
    print('  polish %d: scaled residual %s; singular values %s  (%.0f s)' % (it, mp.nstr(mp.norm(b), 3), [mp.nstr(s, 3) for s in S], time.time() - T0), flush=True)
    if mp.norm(b) < mp.mpf(10)**(-26):
        break
    # step in the range of the 7 large singular directions only
    r = min(8, sum(1 for s in S if s > mp.mpf(10)**(-8)))
    dw = mp.matrix(8, 1)
    for i in range(r):
        coef = mp.fsum(U[j, i] * b[j] for j in range(11)) / S[i]
        for c in range(8):
            dw[c] -= coef * V[i, c]
    w = [w[c] + dw[c] for c in range(8)]
w0 = w
print('polished w0 = %s' % [mp.nstr(x, 25) for x in w0])
v = [V[7, c] for c in range(8)]
print('direction of the smallest singular value: v = %s' % [mp.nstr(x, 8) for x in v], flush=True)
print('singular values (xi_2..xi_22, row-scaled): %s' % [mp.nstr(s, 4) for s in S])

# 3. continuation
print('\n delta | |w - w0| | Newton residual (xi_2..xi_14) | d_8 d_9 d_10 d_11 | w')
for delta in deltas:
    w = [w0[c] + delta * v[c] for c in range(8)]
    for it in range(8):
        f, J = jacobian(w, 7)
        D = rowscale(J)
        A = mp.matrix([[(J[r, c] * D[r] if r < 7 else v[c]) for c in range(8)] for r in range(8)])
        b = mp.matrix([f[r] * D[r] for r in range(7)] + [mp.fsum(v[c] * (w[c] - w0[c]) for c in range(8)) - delta])
        res = mp.norm(b)
        if res < mp.mpf(10)**(-27):
            break
        dw = mp.lu_solve(A, b)
        w = [w[c] - dw[c] for c in range(8)]
    f, J = jacobian(w, 11)
    D = rowscale(J)
    d = [abs(f[r] * D[r]) for r in range(11)]
    print(' %s | %s | %s | %s | %s  (%.0f s)' % (mp.nstr(delta, 3), mp.nstr(mp.sqrt(mp.fsum((a - b)**2 for a, b in zip(w, w0))), 6), mp.nstr(res, 3),
          ' '.join(mp.nstr(x, 3) for x in d[7:]), [mp.nstr(x, 20) for x in w], time.time() - T0), flush=True)
