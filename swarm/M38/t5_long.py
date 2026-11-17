"""M38 t5: long VP-LM runs at stage 10 (scale-invariant residuals) with checkpoints: does the defect plateau, and where
do the invariants go?   Usage: sw run M38 t5_long.py [nstart] [seed] [nblock] [blocklen] [beta] [gamma] [qr 0/1]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP

ns = int(sys.argv[1]) if len(sys.argv) > 1 else 3
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
nb = int(sys.argv[3]) if len(sys.argv) > 3 else 6
bl = int(sys.argv[4]) if len(sys.argv) > 4 else 400
beta = float(sys.argv[5]) if len(sys.argv) > 5 else 1 / 2
gamma = float(sys.argv[6]) if len(sys.argv) > 6 else 1 / 2
useqr = int(sys.argv[7]) if len(sys.argv) > 7 else 1
G = Gen(10); sv = Solver(G); svi = Solver(G, inv=(beta, gamma))
vp = VP(svi, 10)
rng = np.random.default_rng(seed)


def desc(p):
    X, q = G.build(p)
    inv = G.invariants(X)
    return 'a %.3f G0 %+.3f W0 %+.3g |Q| %.2f |H| %.2f om %+.2f |p| %.0f' % (inv['a'], inv['G0'], inv['W0'], abs(inv['Q']), inv['hnorm'], inv['om'], np.abs(p).max())


k = 0
while k < ns:
    G.set_chart(None)
    p, f, log, ok = sv.staged(rng, 9, maxit=500, vp=0)
    if not ok:
        continue
    k += 1
    p10 = np.concatenate([p, np.zeros(14)])
    print('start %d: %s' % (k, desc(p10)))
    t0 = time.time()
    for b in range(nb):
        if useqr:                                  # re-chart at the current a (the state X is chart-independent)
            X, _ = G.build(p10)
            G.set_chart(float(abs(p10[0])))
            p10 = G.params_of(X, 9)
        r = vp.lm(p10[:vp.nlow], p10[vp.nlow:], maxit=bl, stall=bl, stall_tol=1e-9)
        p10 = r['p']
        print('   block %d: %s it %d f^ %.3e (%.0f s) | %s' % (b, r['status'], r['it'], r['f'], time.time() - t0, desc(p10)))
        if r['status'] in ('zero', 'blowup'):
            break
