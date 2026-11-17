"""M38 v1: checks of the kernel-coordinate engine gen.py against M36's JetSys (the definition).
 (1) charts: cond of the pivot blocks M_n(a) for several a (structural chart and QR charts); C_n A_n = 0 on harmonic chi_n;
 (2) at random parameters: residual computed by M36's JetSys.residual: rows of levels <= 2 and all pivot rows vanish;
     D = dX/dp and dq/dp against central finite differences;
 (3) timing.
Usage: swarm/sw run M38 swarm/M38/v1_engine_check.py [L]
"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen

L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
t0 = time.time()
G = Gen(L)
print('Gen(%d): %d unknowns, %d equations, %d bilinear terms, setup %.1f s' % (L, G.N, G.M, len(G.br), time.time() - t0))
rng = np.random.default_rng(1)

# (1)
for a in (0.05, 0.3, 1.0, 3.0, 20.0):
    G.set_chart(None)
    cs = G.chart_cond(a)
    G.set_chart(a)
    cq = G.chart_cond(a)
    print('  a = %5.2f: cond M_n, n = 3..%d, structural chart: %s | QR chart: %s'
          % (a, L, ' '.join('%.0e' % c for c in cs), ' '.join('%.0e' % c for c in cq)))
G.set_chart(None)
X0 = np.zeros(G.N); G.level2([0.7, 0, 0, 0, 0, 0, 0], X0)
J0 = G.jac_full(X0)
mx = 0
for n in range(4, L + 1):
    rs = slice(G.r0b[n], G.r0b[n + 1]); cs = slice(G.c0b[n], G.c0b[n + 1])
    An = J0[rs, cs]
    # null space of the Laplace rows of level n (harmonic chi_n, arbitrary u_(n-1))
    lap = [i for i in range(rs.start, rs.stop) if G.rowinfo[i][0] == 'lap']
    _, sv, Vh = np.linalg.svd(J0[lap, cs]); K = Vh[len(lap):].T
    mx = max(mx, np.abs(G.C[n] @ An @ K).max())
    assert np.linalg.matrix_rank(An) == G.npv[n] == len(G.dep[n])
    assert G.C[n].shape[0] == (n - 2) * (n - 3) // 2
print('  max |C_n A_n| on harmonic chi_n (a = 0.7), n = 4..%d: %.1e; rank A_n = #piv = #dep for all n' % (L, mx))

# (2)
for chart in (None, 0.9):
    G.set_chart(chart)
    Lc = L
    P = G.npar(Lc)
    p = rng.normal(size=P) * 0.5
    p[0] = 0.9
    for n in range(3, Lc + 1):
        p[G.psl(n)] *= 0.5 ** (n - 2)
    X, q, D, dq = G.build(p, Lc=Lc, jac=True)
    t0 = time.time()
    for _ in range(10):
        G.build(p, Lc=Lc, jac=True)
    t2 = (time.time() - t0) / 10
    t0 = time.time()
    for _ in range(20):
        G.build(p, Lc=Lc)
    t3 = (time.time() - t0) / 20
    R = G.S.residual(G.to_jetsys(X))[G.rperm]           # M36's residual, in internal row order
    print('  chart %s, random p (P = %d): max |R_M36| on rows of level <= 2: %.1e; pivot rows: %.1e; non-pivot rows: %.1e; |R - R_int| %.1e'
          % (chart, P, np.abs(R[G.rlev <= 2]).max(), np.abs(R[G.ispiv & (G.rlev >= 3)]).max(), np.abs(R[~G.ispiv]).max(),
             np.abs(R - G.residual(X)).max()))
    print('    |q_n|: ' + ' '.join('%d:%.1e' % (n, np.abs(q[n - 4]).max()) for n in range(4, L + 1)))
    print('    timing: build+jac %.1f ms, build only %.1f ms' % (1e3 * t2, 1e3 * t3))
    errD = errq = 0
    qv = np.concatenate(q); dqv = np.vstack(dq)
    for j in rng.choice(P, size=12, replace=False).tolist() + [0, 1, 2, 3, 4, 5, 6]:
        h = 1e-6 * max(1.0, abs(p[j]))
        pp = p.copy(); pp[j] += h; Xp, qp = G.build(pp, Lc=Lc)
        pm = p.copy(); pm[j] -= h; Xm, qm = G.build(pm, Lc=Lc)
        dX = (Xp - Xm) / (2 * h); dqn = (np.concatenate(qp) - np.concatenate(qm)) / (2 * h)
        errD = max(errD, np.abs(dX - D[:, j]).max() / (1e-30 + np.abs(D[:, j]).max()))
        errq = max(errq, np.abs(dqn - dqv[:, j]).max() / (1e-30 + np.abs(dqv).max()))
    print('    relative FD error: dX/dp %.1e, dq/dp %.1e;  params_of(build(p)) - p: %.1e'
          % (errD, errq, np.abs(G.params_of(X, Lc) - p).max()))
    inv = G.invariants(X)
    print('    invariants: a %.3f G0 %.3f (-2 a H13 = %.3f) W0 %.3f, (gradF x gradG)_x - a W0 = %.1e, _y = %.1e'
          % (inv['a'], inv['G0'], -2 * inv['a'] * inv['H13'], inv['W0'], inv['Wx_minus_aW'], inv['Wy']))
