"""M300: decide float end points in mpmath by following the sheet of the strong conditions (engine A).

V_sigma (chart k = 1) is cut out by xi_2, xi_4, ... whose strength decays geometrically: at the conic six singular
values of the row-scaled Jacobian are >= 6e-5 and two are 2e-7, 3e-8.  So:
  LAND   on S = {xi_2 = ... = xi_12 = 0} (6 equations; a smooth 2-dimensional sheet): minimal-norm Gauss-Newton to
         a scaled residual < 10^(-DPS+8);
  NEWTON on S for the two soft equations xi_14, xi_16: the square Newton step of (xi_2..xi_16) from a point of S,
         damped (factors 1, 1/2, ..., 1/64) and followed by a landing, accepted when the scaled soft residual drops;
  CHECK  the equations not used: d_m = |xi_2m| / |grad xi_2m|, m = 9 .. MC.  A point of V_sigma: d_m near
         10^(-DPS/2) (the Jacobian's accuracy) or below; a zero of the truncated system that is no solution: d_m
         of the size of the next soft level.
Usage: swarm/sw run M300 swarm/M300/code/sheet_mp.py conic <relative perturbation>
       swarm/sw run M300 swarm/M300/code/sheet_mp.py <file.jsonl> <i> [<i> ...]   (interior end points, interior.py order)
"""
import json
import sys
import time

import mpmath as mp

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

T0 = time.time()
DPS, MS, MQ, MC = 40, 6, 8, 12
mp.mp.dps = DPS
H = mp.mpf(10)**(-(DPS // 2))
TOL = mp.mpf(10)**(-(DPS - 8))


def xis(w, M):
    X, xi = eng.series_mp([mp.mpf(1)] + list(w), 2*M, mp)
    return [xi[2*m] for m in range(1, M+1)]


def jac(w, M, f0):
    cols = []
    for i in range(8):
        h = H * (abs(w[i]) + mp.mpf('0.02'))
        w2 = list(w)
        w2[i] += h
        cols.append([(a - b) / h for a, b in zip(xis(w2, M), f0)])
    return mp.matrix([[cols[c][r] for c in range(8)] for r in range(M)])


def scaled_norm(f, J, rows):
    s = 0
    for r in rows:
        g = mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8)))
        s += (f[r] / g)**2
    return mp.sqrt(s)


def land(w, maxit=30):
    """damped minimal-norm Gauss-Newton onto S (rows scaled, columns relative, backtracking on the scaled residual
    with the scaling frozen); returns w, scaled residual, ok"""
    f = xis(w, MS)
    J = jac(w, MS, f)
    for it in range(maxit):
        D = [1 / mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8))) for r in range(MS)]
        res = mp.sqrt(mp.fsum((f[r] * D[r])**2 for r in range(MS)))
        if res < TOL:
            return w, res, True
        C = [abs(x) + mp.mpf('0.02') for x in w]
        A = mp.matrix([[J[r, c] * D[r] * C[c] for c in range(8)] for r in range(MS)])
        b = mp.matrix([f[r] * D[r] for r in range(MS)])
        try:
            y = mp.lu_solve(A * A.T, b)
        except ZeroDivisionError:
            return w, res, False
        a = A.T * y
        dw = [a[c] * C[c] for c in range(8)]
        rel = max(abs(a[c]) for c in range(8))
        t = min(mp.mpf(1), mp.mpf('0.1') / rel) if rel > 0 else mp.mpf(1)
        for k in range(8):
            wt = [w[c] - t * dw[c] for c in range(8)]
            ft = xis(wt, MS)
            rt = mp.sqrt(mp.fsum((ft[r] * D[r])**2 for r in range(MS)))
            if rt < res:
                break
            t /= 2
        else:
            return w, res, False
        w, f = wt, ft
        J = jac(w, MS, f)
    D = [1 / mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8))) for r in range(MS)]
    res = mp.sqrt(mp.fsum((f[r] * D[r])**2 for r in range(MS)))
    return w, res, res < TOL


def decide(w0, label):
    w = [mp.mpf(x) for x in w0]
    print('%s start %s' % (label, [mp.nstr(x, 7) for x in w]), flush=True)
    w, res, ok = land(w)
    print('   landed on S: %s, scaled residual %s  (%.0f s)' % (ok, mp.nstr(res, 3), time.time() - T0), flush=True)
    if not ok:
        return 'did not land', w
    status = 'no convergence in 25 steps'
    for outer in range(25):
        f = xis(w, MQ)
        J = jac(w, MQ, f)
        soft = scaled_norm(f, J, (6, 7))
        try:
            dw = mp.lu_solve(J, mp.matrix(f))
        except ZeroDivisionError:
            status = 'singular square Jacobian'
            break
        rel = max(abs(dw[c]) / (abs(w[c]) + mp.mpf('0.02')) for c in range(8))
        print('   outer %2d: soft residual %s, Newton step (relative) %s  (%.0f s)' % (outer, mp.nstr(soft, 3), mp.nstr(rel, 3), time.time() - T0), flush=True)
        if rel < mp.mpf(10)**(-(DPS // 2) + 3) or soft < mp.mpf(10)**(-(DPS // 2)):
            status = 'converged'
            break
        acc = False
        t = mp.mpf(1)
        if rel > 0.3:
            t = mp.mpf('0.3') / rel
        for k in range(7):
            wt = [w[c] - t * dw[c] for c in range(8)]
            wt, rl, ok = land(wt, maxit=8)
            if ok:
                ft = xis(wt, MQ)
                Jt = jac(wt, MQ, ft)
                st = scaled_norm(ft, Jt, (6, 7))
                if st < soft:
                    w, acc = wt, True
                    break
            t /= 2
        if not acc:
            status = 'stalled (no damped step lowers the soft residual)'
            break
    print('   %s; end point %s' % (status, [mp.nstr(x, 14) for x in w]))
    f = xis(w, MC)
    J = jac(w, MC, f)
    d = []
    for r in range(MC):
        g = mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8)))
        d.append(abs(f[r]) / g)
    print('   d_m, m = 1..%d: %s  (%.0f s)' % (MC, [mp.nstr(x, 2) for x in d], time.time() - T0), flush=True)
    return status, w


if __name__ == '__main__':
    if sys.argv[1] == 'conic':
        import pts
        z = pts.conic(30)[0]
        mp.mp.dps = DPS
        eps = mp.mpf(sys.argv[2])
        k = z[0]
        w0 = [z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2]
        w = [x * (1 + eps * (-1)**i * (1 + mp.mpf(i)/7)) for i, x in enumerate(w0)]
        st, we = decide(w, 'conic perturbed by %s:' % sys.argv[2])
        print('   relative distance of the end point to the conic: %s' % mp.nstr(max(abs(a/b - 1) for a, b in zip(we, w0)), 3))
    else:
        C = [json.loads(line) for line in open(sys.argv[1])]
        inner = [x for x in C if abs(x['w'][0]) >= 0.01 and abs(x['w'][1]) >= 0.01 and x['w'][3] <= -0.01 and not x.get('at_floor', False)]
        inner.sort(key=lambda x: x['res'])
        for a in sys.argv[2:]:
            i = int(a)
            decide(inner[i]['w'][:8], '[%d] float residual %.2e:' % (i, inner[i]['res']))
    print('time %.0f s' % (time.time() - T0))
