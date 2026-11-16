"""Fifth order on the class G = 0 with pressure/current, along the fourth-order locus F4 = D4 = 0.

Level-5 conditions c2 = c3 = c4 = 0 and 4 nu c0 + c1' = 0 give coefficient equations (Laurent in kappa, linear in
kappa') that are affine in the new constants (g50..g05, j4, I6).  At points (A, I2, nu) of the fourth-order locus
(50 digits) and with all lower constants substituted, the affine system M x = r is tested for consistency
(singular values of M, distance of r from the column space).
usage: g0_level5.py [branch 1|2] [A values...]
"""
import sys, time, pickle
import sympy as sp, mpmath as mp
from engine_g0_5 import EngineG05
mp.mp.dps = 50
t0 = time.time()
E = EngineG05()
E.setB(); E.first_order()
conds = {}
for n in (2, 3, 4, 5):
    c, Qn = E.level(n)
    for k in range(2, n):
        conds[(n, 'c%d' % k)] = c[k]
    conds[(n, 'Q')] = Qn
print('engine levels 2-5 done: %.0fs; level-5 sizes' % (time.time() - t0), [len(conds[(5, k)]) for k in ('c2', 'c3', 'c4', 'Q')], flush=True)
NEW5 = ['g50', 'g41', 'g32', 'g23', 'g14', 'g05', 'j4', 'I6']
NEW4 = ['e40', 'e22', 'e04', 'pp2']
names = E.names

def coeff_rows(p, vals, unknowns):
    """collect(p) -> for each (kappa power, k1 power): affine form in `unknowns` with mp coefficients."""
    rows = {}
    ik0, iL, ik1 = E.idx['k0'], E.idx['L'], E.idx['k1']
    uidx = {E.idx[n]: j for j, n in enumerate(unknowns)}
    for m, c in p.to_dict().items():
        key = (int(m[ik0]) - int(m[iL]), int(m[ik1]))
        val = mp.mpf(int(c.p)) / mp.mpf(int(c.q))
        slot = len(unknowns)
        for i, e in enumerate(m):
            if not e or i in (ik0, iL, ik1):
                continue
            if i in uidx:
                assert e == 1 and slot == len(unknowns), 'not affine in the unknowns'
                slot = uidx[i]
            else:
                val *= vals[names[i]] ** int(e)
        row = rows.setdefault(key, [mp.mpf(0)] * (len(unknowns) + 1))
        row[slot] += val
    return rows

cr = pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl', 'rb'))
nu_s, A_s, I2_s = sp.symbols('nu A I2')
F4 = sp.lambdify((nu_s, A_s, I2_s), sp.sympify(cr['F4']), 'mpmath'); D4 = sp.lambdify((nu_s, A_s, I2_s), sp.sympify(cr['D4']), 'mpmath')
sol3 = {k: sp.sympify(v) for k, v in pickle.load(open('swarm/M23/runs/g0_level3_sol.pkl', 'rb')).items()}
for _ in range(3):
    sol3 = {k: sp.sympify(v).subs({sp.Symbol(kk): vv for kk, vv in sol3.items()}) for k, v in sol3.items()}
c03s = sp.Symbol('c03')
sol3f = {k: sp.lambdify((nu_s, A_s, I2_s, c03s), v, 'mpmath') for k, v in sol3.items()}

def constants_at(Av, i2, n, c03=mp.mpf(0)):
    vals = {'nu': n, 'nui': 1 / n, 'A': Av, 'I2': i2, 'c03': c03}
    for k, f in sol3f.items():
        vals[k] = mp.mpf(f(n, Av, i2, c03))
    vals['c21'] = c03; vals['e13'] = c03; vals['e31'] = c03
    return vals

def solve_level(n, vals, unknowns, label, verbose=True):
    rows = []
    keys = []
    for (lev, nm), p in conds.items():
        if lev != n: continue
        for key, row in coeff_rows(p, vals, unknowns).items():
            rows.append(row); keys.append((nm,) + key)
    M = mp.matrix([r[:-1] for r in rows]); rhs = mp.matrix([-r[-1] for r in rows])
    # scale rows
    U, S, V = mp.svd_r(M)
    S = [S[i] for i in range(len(S))]
    tol = S[0] * mp.mpf(10) ** -30
    rank = sum(1 for s in S if s > tol)
    # least squares solution and residual
    x = mp.lu_solve(M, rhs)          # least squares for overdetermined systems
    res = M * x - rhs
    rn = mp.norm(res); bn = mp.norm(rhs)
    if verbose:
        print('  %s: %d equations, %d unknowns, rank %d, |rhs| = %s, least-squares residual = %s' % (
            label, M.rows, M.cols, rank, mp.nstr(bn, 5), mp.nstr(rn, 5)), flush=True)
    return x, rn, bn, rank, keys, res

def point(Av, start):
    f = lambda i2, n: (F4(n, Av, i2), D4(n, Av, i2))
    i2, n = mp.findroot(f, start)
    return i2, n

if __name__ == '__main__':
    br = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    start = {1: (mp.mpf('0.3721432131'), mp.mpf('0.7597458817')), 2: (mp.mpf('0.6163276825'), mp.mpf('3.6476538398'))}[br]
    Avals = [mp.mpf(a) for a in sys.argv[2:]] or [mp.mpf('1.5')]
    cur = start
    for Av in Avals:
        i2, n = point(Av, cur) if Av != mp.mpf('1.5') else point(Av, start)
        cur = (i2, n)
        vals = constants_at(Av, i2, n)
        print('A = %s: I2 = %s, nu = %s' % (mp.nstr(Av, 6), mp.nstr(i2, 20), mp.nstr(n, 20)))
        for lev in (2, 3):
            x, rn, bn, rank, keys, res = solve_level(lev, vals, [], 'level %d (no unknowns)' % lev, verbose=False)
            print('  level %d residual with third-order constants: %s' % (lev, mp.nstr(mp.norm(res), 5)))
        x4, rn, bn, rank, keys, res = solve_level(4, vals, NEW4, 'level 4')
        for j, nm in enumerate(NEW4):
            vals[nm] = x4[j]
        # single-harmonic test: ln B = f0(psi) + f1(psi) cos(theta - theta0(psi)) through r^4 ?
        v = vals
        lam = [v['e40'] - v['c30'] - v['b20'] ** 2 / 2 + v['b20'] - mp.mpf(1) / 4,
               (v['e22'] - v['c12'] - v['b20'] * v['b02'] + v['b02']) / 2, v['e04'] - v['b02'] ** 2 / 2]
        print('  single-harmonic ln B test at r^4 (three values must agree):', [mp.nstr(x, 12) for x in lam],
              ' c30 - c12 =', mp.nstr(v['c30'] - v['c12'], 12))
        x5, rn, bn, rank, keys, res = solve_level(5, vals, NEW5, 'level 5')
        big = sorted(range(len(keys)), key=lambda i: -abs(res[i]))[:6]
        print('  largest level-5 residual components:', [(keys[i], mp.nstr(res[i], 4)) for i in big])
    print('time %.0fs' % (time.time() - t0))
