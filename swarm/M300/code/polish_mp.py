"""M300: decide float64 end points in mpmath (engine A, eng.series_mp).

For a candidate w = (gam, bet, rho, hF, hFF, omF, lFF, lGG) in the chart k = 1:
  1. square Newton on xi_2..xi_16 (8 equations, 8 unknowns), DPS digits, Jacobian by differences with step
     10^(-DPS/2) (relative), at most 14 iterations; it stops when the step is below 10^(-DPS/2 + 5) or diverges;
  2. at the end point p: the scaled residuals d_m = |xi_2m| / |grad xi_2m| of the equations NOT used, m = 9..MC.
     A point of V_sigma: d_m at the working precision.  A zero of the truncated system that is no solution: d_m of
     the size of the next soft level (1e-12 ... 1e-6 in float64 experience).
  3. the smallest singular values of the row-scaled Jacobian (relative columns) of xi_2..xi_2MC at p (local rank).
Usage: swarm/sw run M300 swarm/M300/code/polish_mp.py <file.jsonl> <n best> [dps] [MC]
       swarm/sw run M300 swarm/M300/code/polish_mp.py degenerate      (the W = 0, hF = hFF = 0 locus, random points)
       swarm/sw run M300 swarm/M300/code/polish_mp.py conic           (control)
"""
import json
import sys
import time

import mpmath as mp

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

T0 = time.time()


def xis(w, M):
    X, xi = eng.series_mp([mp.mpf(1)] + list(w), 2*M, mp)
    return [xi[2*m] for m in range(1, M+1)]


def kc_norm(w):
    """|KC| (eng.killing_np in mpmath): relative equilibrium conditions on Fix, chart k = 1"""
    X, xi = eng.series_mp([mp.mpf(1)] + list(w), 2, mp)
    gam, bet, rho, hF = w[0], w[1], w[2], w[3]
    om = gam - 2*bet
    R2 = X[6][1]                                  # rp' = R2 at tau = 0
    kc = [hF - 2*gam*bet + om*gam, rho + 2*om*bet, R2 - 2*om*rho, X[8][1]]
    return mp.sqrt(mp.fsum(v**2 for v in kc))


def jac(w, M, f0, H):
    cols = []
    for i in range(8):
        h = H * max(abs(w[i]), mp.mpf('0.01'))
        w2 = list(w)
        w2[i] += h
        f1 = xis(w2, M)
        cols.append([(a - b) / h for a, b in zip(f1, f0)])
    return mp.matrix([[cols[c][r] for c in range(8)] for r in range(M)])


def decide(w0, dps=50, MC=13, label=''):
    mp.mp.dps = dps
    H = mp.mpf(10)**(-(dps // 2))
    w = [mp.mpf(x) for x in w0]
    hist = []
    status = 'no convergence'
    for it in range(14):
        f = xis(w, 8)
        J = jac(w, 8, f, H)
        D = [1 / mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8))) for r in range(8)]
        res = mp.sqrt(mp.fsum((f[r] * D[r])**2 for r in range(8)))
        try:
            dw = mp.lu_solve(J, mp.matrix(f))
        except ZeroDivisionError:
            status = 'singular Jacobian'
            break
        rel = max(abs(dw[c]) / (abs(w[c]) + mp.mpf('0.01')) for c in range(8))
        hist.append((it, res, rel))
        if rel > 2:
            status = 'diverged (step %.1e)' % float(rel)
            break
        w = [w[c] - dw[c] for c in range(8)]
        if rel < mp.mpf(10)**(-(dps // 2) + 5):
            status = 'converged'
            break
    print('%s start %s' % (label, [mp.nstr(mp.mpf(x), 6) for x in w0]))
    for it, res, rel in hist:
        print('     it %2d: scaled residual (xi_2..xi_16) %s, relative step %s' % (it, mp.nstr(res, 3), mp.nstr(rel, 3)))
    print('   %s; end point w = %s' % (status, [mp.nstr(x, 15) for x in w]))
    if status != 'converged':
        return status, w, None
    f = xis(w, MC)
    J = jac(w, MC, f, H)
    D = [1 / mp.sqrt(mp.fsum(J[r, c]**2 for c in range(8))) for r in range(MC)]
    d = [abs(f[r]) * D[r] for r in range(MC)]
    A = mp.matrix([[J[r, c] * D[r] * abs(w[c]) for c in range(8)] for r in range(MC)])
    S = mp.svd_r(A, compute_uv=False)
    print('   d_m, m = 1..%d: %s' % (MC, [mp.nstr(x, 2) for x in d]))
    print('   singular values (rows xi_2..xi_%d scaled, relative columns): %s' % (2*MC, [mp.nstr(s, 3) for s in S]))
    print('   |KC| = %s;  (%.0f s)' % (mp.nstr(kc_norm(w), 4), time.time() - T0), flush=True)
    return status, w, d


if __name__ == '__main__':
    arg = sys.argv[1]
    if arg == 'conic':
        import pts
        z = pts.conic(30)[0]
        mp.mp.dps = 50
        k = z[0]
        w0 = [z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2]
        w0 = [x * (1 + mp.mpf('1e-4') * (-1)**i) for i, x in enumerate(w0)]       # perturbed by 1e-4
        decide([float(x) for x in w0], label='conic, perturbed by 1e-4:')
    elif arg == 'degenerate':
        import random
        rnd = random.Random(5)
        mp.mp.dps = 40
        for trial in range(3):
            w = [mp.mpf(0), mp.mpf(rnd.uniform(-0.3, 0.3)), mp.mpf(rnd.uniform(-0.3, 0.3)), mp.mpf(0), mp.mpf(0),
                 mp.mpf(rnd.uniform(-6, 6)), mp.mpf(rnd.uniform(-6, 6)), mp.mpf(rnd.uniform(-8, 8))]
            f = xis(w, 10)
            print('gam = hF = hFF = 0, (bet, rho, omF, lFF, lGG) = %s: max |xi_2m| (m = 1..10) = %s'
                  % ([mp.nstr(x, 5) for x in w[1:3] + w[5:]], mp.nstr(max(abs(v) for v in f), 3)))
            for name, i in (('gam', 0), ('hF', 3), ('hFF', 4)):
                w2 = list(w)
                w2[i] = mp.mpf('1e-3')
                f = xis(w2, 10)
                print('     with %s = 1e-3 instead: max |xi_2m| = %s, xi_2 = %s' % (name, mp.nstr(max(abs(v) for v in f), 3), mp.nstr(f[0], 3)))
    else:
        nbest = int(sys.argv[2])
        dps = int(sys.argv[3]) if len(sys.argv) > 3 else 50
        MC = int(sys.argv[4]) if len(sys.argv) > 4 else 13
        L = [json.loads(line) for line in open(arg)]
        L = [x for x in L if not (abs(x['w'][0]) < 1e-3 and abs(x['w'][3]) < 1e-3)]       # not the W = 0 locus
        L.sort(key=lambda x: x['res'])
        print('%s: %d end points off the W = 0 locus; deciding the %d best' % (arg, len(L), nbest))
        out = []
        for i, x in enumerate(L[:nbest]):
            st, w, d = decide(x['w'][:8], dps, MC, label='[%d] float residual %.2e, |KC| %.3f:' % (i, x['res'], x['kc']))
            out.append(dict(i=i, float_res=x['res'], status=st, w=[float(v) for v in w], d=None if d is None else [float(v) for v in d]))
        json.dump(out, open(arg.replace('.jsonl', '_decided.json'), 'w'), indent=1)
        print('time %.0f s' % (time.time() - T0))
