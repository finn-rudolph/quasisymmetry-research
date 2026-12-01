"""
The complexified hierarchy has a solution along a real circle with h_F < 0  (result.md, Theorem 2).

chi = phi + i [ z^3/3 - (R^2 - R0^2) z / 2 ]  is a complex-valued harmonic function on a real tube around the circle
R = R0, z = 0; it is the continuation z -> -i z of the Lorentzian potential phi + (R^2-R0^2) z/2 + z^3/3 on R^{2,1}.
With R0 = 1 and chi normalised to chi = s + ..., its formal axis data are
    K = Kb = 1,  Q = -1/2,  "Qb" = +1/2 (not the conjugate of Q),  C = 5/24, "Cb" = -5/24,  O = "Ob" = 0,
constant in s (Killing, u = d_phi, tau0 = 0), and  hF = 4 Q Qb - tau0^2 = -1 < 0.
We check exactly (over Q(i)) that these data satisfy the level-2, level-3 and level-4 equations of the hierarchy
for suitable (complex) constants: 2 + 9 equations in 3 + 4 unknown constants, consistent.
Run: python3 code/check_complex_solution.py
"""
from fractions import Fraction as Fr
import dalg, level4
from level4 import compute, cj
from rigidity_cert import GQ, ev, rank_exact

d = compute(3, verbose=False)
P = dalg.P
env = {'K0': GQ(1), 'Kb0': GQ(1), 'u0': GQ(1), 'ub0': GQ(1), 'Q0': GQ(Fr(-1, 2)), 'Qb0': GQ(Fr(1, 2)),
       'g0': GQ(-1), 'gb0': GQ(1), 'hF': GQ(-1)}
for j in range(1, 6):
    env[f'Q{j}'] = GQ(0); env[f'Qb{j}'] = GQ(0)
# level 2 with K' = g' = 0 :  g = 2 Kb Q,  hF K = 2 gb Q
assert (env['g0'] - 2 * env['Kb0'] * env['Q0']).is_zero() and (env['gb0'] - 2 * env['K0'] * env['Qb0']).is_zero()
assert (env['hF'] * env['K0'] - 2 * env['gb0'] * env['Q0']).is_zero() and (env['hF'] * env['Kb0'] - 2 * env['g0'] * env['Qb0']).is_zero()
Cv, Cbv = GQ(Fr(5, 24)), GQ(Fr(-5, 24))


def solve(polys, unknowns):
    """exact linear solve over Q(i); returns (solution dict, rank, consistent?)"""
    rows = []
    for p in polys:
        p0 = p; a = []
        for nm in unknowns:
            assert p.degree_in(nm) <= 1
            a.append(ev(p.coeff(nm, 1), env)); p0 = p0.coeff(nm, 0)
        rows.append(a + [-ev(p0, env)])
    n = len(unknowns)
    rk = rank_exact([r[:n] for r in rows]); rka = rank_exact(rows)
    # solve by elimination
    M = [r[:] for r in rows]; piv = []; r0 = 0
    for c in range(n):
        pr = next((r for r in range(r0, len(M)) if not M[r][c].is_zero()), None)
        if pr is None: continue
        M[r0], M[pr] = M[pr], M[r0]
        inv = M[r0][c].inv(); M[r0] = [x * inv for x in M[r0]]
        for r in range(len(M)):
            if r != r0 and not M[r][c].is_zero():
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[r0])]
        piv.append(c); r0 += 1
    sol = {unknowns[c]: M[i][n] for i, c in enumerate(piv)}
    return sol, rk, rka == rk


env['cval'], env['cbval'] = env['Kb0'] ** 2 * Cv, env['K0'] ** 2 * Cbv
sol, rk, ok = solve([d['c'] - P.var('cval'), cj(d['c']) - P.var('cbval'), d['C3']], ['omF', 'omG', 'hFF'])
print("level 3: 3 equations, unknown constants (omF, omG, hFF): rank %d, consistent: %s, solution %s" % (rk, ok, sol))
assert ok and rk == 3
env.update(sol)
env['oval'], env['obval'] = GQ(0), GQ(0)
eqs = [d['O'] - P.var('oval'), cj(d['O']) - P.var('obval'), d['w11'], d['e03'], cj(d['e03']), d['e12'], cj(d['e12'])]
sol, rk, ok = solve(eqs, ['hFFF', 'lFF', 'lFG', 'lGG'])
print("level 4: 7 equations, unknown constants (hFFF, lFF, lFG, lGG): rank %d, consistent: %s, solution %s" % (rk, ok, sol))
assert ok and rk == 4
print("=> the complex Killing datum (closed circular axis, hF = -1 < 0) solves the hierarchy through level 4: OK")
