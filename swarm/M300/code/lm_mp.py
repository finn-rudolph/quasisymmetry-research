"""M300: Levenberg-Marquardt in mpmath on the overdetermined Taylor conditions (engine A), to decide float end points.

Rows xi_2..xi_2M (M = 11), scaled to unit gradient norm (scaling frozen within an iteration), columns relative
(|w_i| + 0.02); steps by SVD with damping lambda; Jacobian by forward differences with step 10^(-DPS/2).
A genuine point of V_sigma: the scaled residual falls below 10^(-DPS/2) (quadratic convergence at the end).
A near-solution: it stalls.  Control: the conic, perturbed.
Usage: swarm/sw run M300 swarm/M300/code/lm_mp.py conic <relative perturbation> | <file.jsonl> <index in the sorted list>
"""
import json
import sys
import time

import mpmath as mp

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

T0 = time.time()
DPS, M, ITERS = 36, 11, 30
mp.mp.dps = DPS
H = mp.mpf(10)**(-(DPS // 2))


def xis(w):
    X, xi = eng.series_mp([mp.mpf(1)] + list(w), 2*M, mp)
    return [xi[2*m] for m in range(1, M+1)]


def jac(w, f0):
    cols = []
    for i in range(8):
        h = H * (abs(w[i]) + mp.mpf('0.02'))
        w2 = list(w)
        w2[i] += h
        cols.append([(a - b) / h for a, b in zip(xis(w2), f0)])
    return [[cols[c][r] for c in range(8)] for r in range(M)]


def run(w, label):
    w = [mp.mpf(x) for x in w]
    lam = mp.mpf('1e-3')
    f = xis(w)
    J = jac(w, f)
    D = [1 / mp.sqrt(mp.fsum(x**2 for x in row)) for row in J]
    cost = mp.sqrt(mp.fsum((f[r] * D[r])**2 for r in range(M)))
    print('%s start %s, scaled residual %s' % (label, [mp.nstr(x, 6) for x in w], mp.nstr(cost, 3)), flush=True)
    for it in range(ITERS):
        C = [abs(x) + mp.mpf('0.02') for x in w]
        A = mp.matrix([[J[r][c] * D[r] * C[c] for c in range(8)] for r in range(M)])
        b = [f[r] * D[r] for r in range(M)]
        U, S, V = mp.svd_r(A)
        coef = [mp.fsum(U[r, i] * b[r] for r in range(M)) for i in range(8)]
        while True:
            a = [-coef[i] * S[i] / (S[i]**2 + lam * S[0]**2) for i in range(8)]
            d = [mp.fsum(V[i, c] * a[i] for i in range(8)) * C[c] for c in range(8)]
            wt = [w[c] + d[c] for c in range(8)]
            ft = xis(wt)
            ct = mp.sqrt(mp.fsum((ft[r] * D[r])**2 for r in range(M)))
            if ct < cost:
                w, f = wt, ft
                lam = max(lam / 10, mp.mpf(10)**(-DPS))
                break
            lam *= 8
            if lam > 1e6:
                break
        if lam > 1e6:
            print('   it %2d: no descent (lambda > 1e6): stalled' % it)
            break
        J = jac(w, f)
        D = [1 / mp.sqrt(mp.fsum(x**2 for x in row)) for row in J]
        cost = mp.sqrt(mp.fsum((f[r] * D[r])**2 for r in range(M)))
        print('   it %2d: scaled residual %s, lambda %s, smallest singular values %s, bet %s  (%.0f s)'
              % (it, mp.nstr(cost, 3), mp.nstr(lam, 2), [mp.nstr(S[i], 2) for i in (5, 6, 7)], mp.nstr(w[1], 6), time.time() - T0), flush=True)
        if cost < mp.mpf(10)**(-(DPS // 2) - 4):
            print('   converged: a point of V_sigma to %s' % mp.nstr(cost, 3))
            break
    print('   end point %s' % [mp.nstr(x, 12) for x in w], flush=True)
    return w


if __name__ == '__main__':
    if sys.argv[1] == 'conic':
        import pts
        z = pts.conic(30)[0]
        mp.mp.dps = DPS
        eps = mp.mpf(sys.argv[2])
        k = z[0]
        w0 = [z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2]
        w = [x * (1 + eps * (-1)**i * (1 + i/7)) for i, x in enumerate(w0)]
        we = run(w, 'conic perturbed by %s:' % sys.argv[2])
        print('   relative distance of the end point to the conic: %s' % mp.nstr(max(abs(a/b - 1) for a, b in zip(we, w0)), 3))
    else:
        L = [json.loads(line) for line in open(sys.argv[1])]
        L = [x for x in L if not (abs(x['w'][0]) < 1e-3 and abs(x['w'][3]) < 1e-3)]
        L.sort(key=lambda x: x['res'])
        i = int(sys.argv[2])
        run(L[i]['w'][:8], '[%d] float residual %.2e:' % (i, L[i]['res']))
    print('time %.0f s' % (time.time() - T0))
