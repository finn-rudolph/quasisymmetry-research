"""M38 t7: diagnose 'nostep' terminations of VP-LM: line scan of the reduced objective along the last LM direction,
rank / smallest singular values of the linear block.  Usage: sw run M38 t7_nostep.py [seed] [nmax]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 12
geo = int(sys.argv[3]) if len(sys.argv) > 3 else 1
G = Gen(10); sv0 = Solver(G); sv = Solver(G, inv=(0.5, 0.5))
v = VP(sv, 10, geo=bool(geo))
rng = np.random.default_rng([seed, 0])
for k in range(nmax):
    p2 = sv0.random_p2(rng, 1.0, 0.7)
    p = np.concatenate([p2] + [sv0.rand_c(rng, m, 0.5) for m in range(3, 6)] + [np.zeros(50)])
    t0 = time.time()
    r = v.lm(p[:v.nlow], p[v.nlow:], maxit=600, stall=80, stall_tol=1e-3)
    print('start %d: %.1f s %s it %d f %.3e grel %.1e rk %d smin %.1e mu %.1e | a %.2f |plow| %.0f |c| %.1e'
          % (k, time.time() - t0, r['status'], r['it'], r['f'], r['grel'], r['rk'], r['smin'], r['mu'], r['p'][0], np.abs(r['plow']).max(), np.abs(r['c']).max()), flush=True)
    if r['status'] != 'nostep':
        continue
    plow, c = r['plow'], r['c']
    Fs, Jr, c1, aux = v.eval(plow, c)
    f = np.linalg.norm(Fs)
    p_full = np.concatenate([plow, c1])
    F, J, X = sv.fun(p_full, 10)
    s = np.linalg.svd(J[:, v.nlow:], compute_uv=False)
    print('   sv of L (rel): ' + ' '.join('%.1e' % (x / s[0]) for x in s[-9:]))
    g = Jr.T @ Fs
    d = -g / np.linalg.norm(g)
    print('   |grad| %.2e; f %.6e; scan along -grad:' % (np.linalg.norm(g), f))
    for t in (1e-10, 1e-8, 1e-6, 1e-5, 1e-4, 1e-3):
        Fn, _, _, auxn = v.eval(plow + t * d, c1)
        print('     t %.0e: f - f0 = %+.3e (linear prediction %+.3e) rk %d' % (t, np.linalg.norm(Fn) - f, -t * np.linalg.norm(g) / f, auxn['rk']))
    break
