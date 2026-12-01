"""First test, part 2 (X59 brief writer): the tangent space of the local solution set at helices.
Uses local_flow.py's map x -> (I'(0), ..., I^(K+1)(0) Taylor coefficients, |p(0)|^2 - 1) (17 unknowns: p, p', p'', p''' at
s = 0, u, m, the 7 constants).  At a helix (p = i, u, m, eta, aFF free, other constants 0) the map vanishes; the
nullity of its Jacobian (central differences, float64) is the dimension of the tangent space of the solution set.
The helices themselves give 4 directions (u, m, eta, aFF).  Nullity 4 for large K: no other local solutions branch
off the helices to first order.
Run: swarm/sw run X59 swarm/X59/brief/helix_jac.py"""
import sys, runpy
import numpy as np
for K in (8, 12, 16, 20, 24, 28):
    sys.argv = ['local_flow.py', str(K), '0', '1']
    g = runpy.run_path('/home/d92/Code/mhd/swarm/X59/brief/local_flow.py', run_name='lf')
    resid = g['resid']
    for (u0, m0, eta, aFF) in ((1.0, 0.3, 0.7, -0.4), (0.37, -1.1, 0.2, 1.3)):
        x = np.zeros(17)
        x[4] = 1.0                      # Im p(0) = 1: tau = 1, kappa' = 0
        x[8], x[9] = u0, m0
        x[10:17] = [0, 0, 0, 0, eta, aFF, 0]
        r0 = resid(x)
        h = 1e-5
        J = np.zeros((len(r0), 17))
        for i in range(17):
            e = np.zeros(17); e[i] = h
            J[:, i] = (resid(x + e) - resid(x - e)) / (2 * h)
        sv = np.linalg.svd(J, compute_uv=False)
        tol = 1e-6 * sv[0]
        print("K=%2d u0=%.2f: |F(helix)| %.1e, %d eqs; singular values %s; nullity %d" % (
            K, u0, np.linalg.norm(r0), len(r0), np.array2string(sv, precision=1, max_line_width=250), 17 - int(np.sum(sv > tol))), flush=True)
