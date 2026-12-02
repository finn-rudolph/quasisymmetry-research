"""Float probe: Jacobian rank of the prolonged level-3/4 constraints in the jet space J_m at a Killing datum."""
import sys, time
import numpy as np
import dalg, level4
from level4 import compute, P, cj
from rigid_probe import pdiff, killing_env, solve_consts, d   # reuses d = compute(3)

m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
kap, tau, Qt = 1.0, 1.0, 0.1 + 0.2j
env = killing_env(kap, tau, Qt, 0.3, -0.2)
for j in range(7, m + 3):
    env[f'Q{j}'] = (2j * tau) ** j * Qt; env[f'Qb{j}'] = np.conj(env[f'Q{j}'])
x, rn, rk, A = solve_consts([d['C3']], env, ['hFF']); env['hFF'] = x[0]
x, rn, rk, A = solve_consts([d['w11'], d['e03'], d['e12']], env, ['hFFF', 'lFF', 'lFG', 'lGG'])
ns = np.linalg.svd(A)[2][rk:]
x = x + 0.37 * ns[0] + 0.21 * ns[1]
for nm, v in zip(['hFFF', 'lFF', 'lFG', 'lGG'], x): env[nm] = v

t0 = time.time()
cons = []
def add(name, p, maxord):
    q = p
    for j in range(maxord + 1):
        cons.append((f'{name}^({j})', q))
        if j < maxord: q = q.D()
add('C3', d['C3'], m - 2)
add('w11', d['w11'], m - 3)
for nm in ('e03', 'e12'):
    add(nm, d[nm], m - 4)
    add(nm + 'c', cj(d[nm]), m - 4)
print("prolongation done in %.1fs; term counts:" % (time.time() - t0), [(n, p.nterms()) for n, p in cons][-6:])
gens = ['K0', 'Kb0', 'g0', 'gb0'] + [f'Q{j}' for j in range(m + 1)] + [f'Qb{j}' for j in range(m + 1)] + list(level4.names)
print("max residual of constraints at the Killing point: %.2e" % max(abs(p.ev(env)) for _, p in cons))
J = np.array([[pdiff(p, v).ev(env) if (v in p.vars() or v in ('K0', 'Kb0')) else 0 for v in gens] for _, p in cons])
sv = np.linalg.svd(J, compute_uv=False)
print("jet order m=%d: J is %dx%d; expected rank %d" % (m, J.shape[0], J.shape[1], J.shape[1] - 9))
print("singular values:", np.array2string(sv, precision=3))
print("time %.1fs" % (time.time() - t0))
