"""
Numerical probe (floating point): linearisation of the level-2..4 equations at a formal Killing (helical)
datum, in modes exp(sigma s).  M(sigma) is 10 x 6; we look at its smallest singular value.
"""
import numpy as np
import dalg, level4
from level4 import compute, P
d = compute(3, verbose=False)

def pdiff(p, var):
    """partial derivative w.r.t. generator var, with u0 = 1/K0, ub0 = 1/Kb0 treated as functions"""
    r = dalg.P()
    for m, c in p.d.items():
        md = dict(m)
        if var in md:
            e = md[var]
            nd = dict(md)
            if e == 1: del nd[var]
            else: nd[var] = e - 1
            r = r + dalg.P({tuple(sorted(nd.items())): c * e})
        inv = {'K0': 'u0', 'Kb0': 'ub0'}.get(var)
        if inv and inv in md:
            e = md[inv]
            nd = dict(md); nd[inv] = e + 1
            r = r + dalg.P({tuple(sorted(nd.items())): -c * e})
    return r

def killing_env(kap, tau, Qt, omF, omG):
    K = kap + 0j; g = kap * (1j * tau + 2 * Qt)
    env = {'K0': K, 'Kb0': np.conj(K), 'g0': g, 'gb0': np.conj(g), 'u0': 1 / K, 'ub0': 1 / np.conj(K)}
    for j in range(7):
        env[f'Q{j}'] = (2j * tau) ** j * Qt; env[f'Qb{j}'] = np.conj(env[f'Q{j}'])
    env['hF'] = 4 * abs(Qt) ** 2 - tau ** 2
    env['omF'], env['omG'] = omF, omG
    return env

def solve_consts(residuals, env, unknowns):
    rows, rhs = [], []
    for p in residuals:
        p0 = p; a = []
        for nm in unknowns:
            a.append(p.coeff(nm, 1).ev(env)); p0 = p0.coeff(nm, 0)
        b0 = -p0.ev(env)
        rows += [[x.real for x in a], [x.imag for x in a]]; rhs += [b0.real, b0.imag]
    A, b = np.array(rows), np.array(rhs)
    x, *_ = np.linalg.lstsq(A, b, rcond=None)
    return x, np.linalg.norm(A @ x - b), np.linalg.matrix_rank(A, tol=1e-10), A

kap, tau, Qt = 1.0, 1.0, 0.1 + 0.2j
env = killing_env(kap, tau, Qt, 0.3, -0.2)
x, rn, rk, A = solve_consts([d['C3']], env, ['hFF']); env['hFF'] = x[0]
print("hF=%.4f (elliptic: %s), hFF=%.5f, C3 residual %.1e" % (env['hF'], env['hF'] < 0, x[0], rn))
x, rn, rk, A = solve_consts([d['w11'], d['e03'], d['e12']], env, ['hFFF', 'lFF', 'lFG', 'lGG'])
print("level-4 constants: rank of the 10x4 system = %d, residual %.2e, solution" % (rk, rn), x)
ns = np.linalg.svd(A)[2][rk:]
x = x + 0.37 * ns[0] + (0.21 * ns[1] if len(ns) > 1 else 0)     # a generic point of the solution set
for nm, v in zip(['hFFF', 'lFF', 'lFG', 'lGG'], x): env[nm] = v
print("check residuals:", [abs(d[k].ev(env)) for k in ('C3', 'w11', 'e03', 'e12')])

cons = [('C3', d['C3'], 0), ('w11', d['w11'], 0), ('e03', d['e03'], 3), ('e12', d['e12'], 1)]
gens = ['K0', 'Kb0', 'g0', 'gb0'] + [f'Q{j}' for j in range(5)] + [f'Qb{j}' for j in range(5)]
grads = {nm: {v: pdiff(p, v).ev(env) for v in gens if v in p.vars() or v in ('K0', 'Kb0')} for nm, p, _ in cons}
cj = level4.cj
gradsc = {nm: {v: pdiff(cj(p), v).ev(env) for v in gens} for nm, p, _ in cons if nm in ('e03', 'e12')}

def M(sig):
    K, Kb, g, gb, Q, Qb, hF = (env[k] for k in ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'hF'))
    # unknowns: k, k*, g, g*, q, q*
    rows = [[-(sig + 1j * tau), -2 * Q, 1, 0, -2 * Kb, 0],
            [-2 * Qb, -(sig - 1j * tau), 0, 1, 0, -2 * K],
            [hF, 0, -(sig + 1j * tau), -2 * Q, -2 * gb, 0],
            [0, hF, -2 * Qb, -(sig - 1j * tau), 0, -2 * g]]
    def row(gr):
        r = [gr.get('K0', 0), gr.get('Kb0', 0), gr.get('g0', 0), gr.get('gb0', 0), 0, 0]
        r[4] = sum(gr.get(f'Q{j}', 0) * (sig + 2j * tau) ** j for j in range(5))
        r[5] = sum(gr.get(f'Qb{j}', 0) * (sig - 2j * tau) ** j for j in range(5))
        return r
    for nm, p, _ in cons:
        rows.append(row(grads[nm]))
        if nm in gradsc: rows.append(row(gradsc[nm]))
    return np.array(rows, dtype=complex)

print("shape", M(0.3).shape)
for sig in [0.0, 0.3, 1.0, 0.5 + 0.7j, 2j, 1j, -1.3 + 0.2j, 3.0, 1e-3]:
    sv = np.linalg.svd(M(sig), compute_uv=False)
    print("sigma =", sig, " singular values:", np.round(sv, 5))
# rank with level <= 3 only (rows 0..4) and level <= 4
for sig in [0.3 + 0.1j]:
    Ms = M(sig)
    print("rank L2+L3:", np.linalg.matrix_rank(Ms[:5], tol=1e-9), " rank L2..L4:", np.linalg.matrix_rank(Ms, tol=1e-9))
