"""Float probe (fast gradient evaluation): Jacobian rank of prolonged level-3/4 constraints in J_m at a Killing datum.
usage: python3 code/rigid_jet_probe2.py m"""
import sys, time
import numpy as np
import dalg, level4
from level4 import compute, P, cj
from rigid_probe import killing_env, solve_consts, d

def grad_ev(p, env, gens):
    """value and gradient w.r.t. gens (u0=1/K0, ub0=1/Kb0 dependent) by one pass over monomials; all values nonzero"""
    idx = {v: k for k, v in enumerate(gens)}
    g = np.zeros(len(gens), dtype=complex); tot = 0j
    for mono, c in p.d.items():
        val = complex(c.numerator) / c.denominator
        for v, e in mono:
            val *= (1j if v == 'I' else env[v]) ** e
        tot += val
        for v, e in mono:
            if v == 'I': continue
            if v == 'u0': g[idx['K0']] -= val * e / env['K0']
            elif v == 'ub0': g[idx['Kb0']] -= val * e / env['Kb0']
            elif v in idx: g[idx[v]] += val * e / env[v]
    return tot, g

if __name__ == '__main__':
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    kap, tau, Qt = 1.0, 1.0, 0.1 + 0.2j
    env = killing_env(kap, tau, Qt, 0.3, -0.2)
    for j in range(7, m + 3):
        env[f'Q{j}'] = (2j * tau) ** j * Qt; env[f'Qb{j}'] = np.conj(env[f'Q{j}'])
    x, rn, rk, A = solve_consts([d['C3']], env, ['hFF']); env['hFF'] = x[0]
    x, rn, rk, A = solve_consts([d['w11'], d['e03'], d['e12']], env, ['hFFF', 'lFF', 'lFG', 'lGG'])
    ns = np.linalg.svd(A)[2][rk:]
    x = x + 0.37 * ns[0] + 0.21 * ns[1]
    for nm, v in zip(['hFFF', 'lFF', 'lFG', 'lGG'], x): env[nm] = v
    gens = ['K0', 'Kb0', 'g0', 'gb0'] + [f'Q{j}' for j in range(m + 1)] + [f'Qb{j}' for j in range(m + 1)] + list(level4.names)
    t0 = time.time()
    rows = []; maxres = 0
    def add(name, p, maxord):
        global maxres
        q = p
        for j in range(maxord + 1):
            val, g = grad_ev(q, env, gens); rows.append(g); maxres = max(maxres, abs(val))
            if j < maxord: q = q.D()
        print("  %s up to order %d: last has %d terms (%.0fs)" % (name, maxord, q.nterms(), time.time() - t0), flush=True)
    add('C3', d['C3'], m - 2)
    add('w11', d['w11'], m - 3)
    for nm in ('e03', 'e12'):
        add(nm, d[nm], m - 4)
        add(nm + 'c', cj(d[nm]), m - 4)
    J = np.array(rows)
    sv = np.linalg.svd(J, compute_uv=False)
    print("m=%d: J %dx%d, max |constraint| %.1e; target rank (dim - 9) = %d" % (m, J.shape[0], J.shape[1], maxres, J.shape[1] - 9))
    rel = sv / sv[0]
    print("numerical rank (rel tol 1e-9): %d ;  singular values around the gap: %s" % ((rel > 1e-9).sum(), np.array2string(sv[max(0, (rel > 1e-9).sum() - 3):(rel > 1e-9).sum() + 3], precision=3)))
