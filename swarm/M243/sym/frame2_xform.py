"""Express the second-order frame and the frame sums of M243 in x = k'/k, tau and their derivatives."""
import runpy, sympy as sp
ns = runpy.run_path('swarm/M243/sym/frame2.py', run_name='frame2')
l, k, tau, lam, g1 = ns['l'], ns['k'], ns['tau'], ns['lam'], ns['g1']
X = sp.Function('x')(l)
K, x0, x1, x2, x3, t0, t1, t2, t3, G1 = sp.symbols('k x0 x1 x2 x3 t0 t1 t2 t3 G1')
def tox(e):
    # k' = k x, k'' = k (x' + x^2), ...
    kd = [k]
    for i in range(4):
        kd.append(sp.expand(sp.diff(kd[-1], l).subs(sp.Derivative(k, l), k * X)))
    for i in range(4, 0, -1):
        e = e.subs(sp.Derivative(k, (l, i)), kd[i])
    e = sp.expand(e)
    for i in range(3, 0, -1):
        e = e.subs(sp.Derivative(X, (l, i)), [x1, x2, x3][i - 1]).subs(sp.Derivative(tau, (l, i)), [t1, t2, t3][i - 1])
    e = e.subs(X, x0).subs(tau, t0).subs(k, K).subs(g1, G1)
    return sp.simplify(sp.expand(e))
D2 = ns['D2']
for (a, b) in [(1, 1), (1, 2), (2, 2)]:
    print('D2B', 'TNL'[a], 'TNL'[b], [tox(c) for c in D2[a][b]])
for j in range(3):
    print('D2B T', 'TNL'[j], [tox(c) for c in D2[0][j]])
print('g2 = dlam(L) =', tox(ns['g2']))
for nm in ['dPhiN', 'dPhiL', 'dPhi3N', 'dPhi3L']:
    print(nm, '=', sp.factor(tox(ns[nm])))
