# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Dictionary probe between M40's EC9 core (e3_1, e3_2, e3_3, e4_2, e4_4) and M60's core (s1v, nr2, nr3, ni2, ni3)
at one point (h, g, s) mod 65521. Both stage-9 systems (EC9; M60's polynomials of stage <= 9 from M88's
core3_65521.pkl) are solved with the common coordinate L = nr2 + 7 ni2 = -e3_3 - 2hs - 7 e3_1 (M70's matching)
as the last variable; if the eliminants agree, each M60 core coordinate is fitted, in F_p[L]/(w), as a polynomial
of total degree <= D in the EC9 core. Prints the fitted coefficients' support (which monomials) and values.
Usage: dict_probe.py h g s [D]   (X51_P=65519 for the second prime, with core3_65519.pkl)"""
import itertools, pickle, sys, time, os
from pathlib import Path
from flint import nmod_poly, nmod_mat, nmod
from qslib import msolve
root = Path(__file__).resolve().parents[2]
P = int(os.environ.get('X51_P', '65521'))
scratch = root / 'X51' / 'scratch'
scratch.mkdir(exist_ok=True)
with (root / 'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    ec = pickle.load(fp)
names = ec['names']; cv = ec['core_vars']; ci = [names.index(n) for n in cv]
gi, hi, si = names.index('pg'), names.index('ph'), names.index('ps')
def red(c):
    return int(c.p) * pow(int(c.q), -1, P) % P if hasattr(c, 'p') else int(c) % P
M = pickle.load(open(root / f'M88/scratch/gen3/core3_{P}.pkl', 'rb'))


def probe(hv, gv, sv, D=2, quiet=False):
    E = cv + ['L']
    ec_polys = []
    for f in ec['core']:
        acc = {}
        for m, c in f.items():
            v = red(c) * pow(hv, m[hi], P) * pow(sv, m[si], P) * pow(gv, m[gi], P) % P
            if v:
                k = tuple(m[i] for i in ci) + (0,)
                acc[k] = (acc.get(k, 0) + v) % P
        ec_polys.append({k: v for k, v in acc.items() if v})
    # L + e3_3 + 2hs + 7 e3_1 = 0
    ec_polys.append({(0, 0, 0, 0, 0, 1): 1, (0, 0, 1, 0, 0, 0): 1, (0,) * 6: 2 * hv * sv % P, (1, 0, 0, 0, 0, 0): 7})
    assert M['p'] == P
    mn = M['names']  # s1v nr2 nr3 ni2 ni3 t u v
    U = ['s1v', 'nr2', 'nr3', 'ni2', 'ni3', 'L']
    m60 = []
    for f, st in zip(M['polys'], M['stages']):
        if st > 9:
            continue
        acc = {}
        for m, c in f.items():
            v = c * pow(hv, m[5], P) * pow(gv, m[6], P) * pow(sv, m[7], P) % P
            if v:
                k = tuple(m[:5]) + (0,)
                acc[k] = (acc.get(k, 0) + v) % P
        m60.append({k: v for k, v in acc.items() if v})
    m60.append({(0, 0, 0, 0, 0, 1): 1, (0, 1, 0, 0, 0, 0): P - 1, (0, 0, 0, 1, 0, 0): P - 7})
    def solve(polys, var, tag):
        path = scratch / f'dict_{tag}_{hv}_{gv}_{sv}.ms'
        msolve.write_input(path, polys, P, variables=var)
        t0 = time.time()
        r = msolve.run_msolve(path, timeout=900, mode='solve', param=1, threads=2, cores='0-3', max_rss_gb=2.5)
        par = r.answer.parametrization()
        quiet or print(f'{tag}: {len(polys)} polys, variables {par.variables}, degree {par.degree}, points {par.n_points}, '
              f'added var {par.added_variable} ({time.time()-t0:.1f} s)', flush=True)
        return par
    pe = solve(ec_polys, E, 'ec9')
    pm = solve(m60, U, 'm60s9')
    if pe.added_variable or pm.added_variable:
        raise RuntimeError('L does not separate')
    we = nmod_poly(list(pe.eliminant), P); wm = nmod_poly(list(pm.eliminant), P)
    we = we * nmod(pow(int(we.coeffs()[-1]), -1, P), P); wm = wm * nmod(pow(int(wm.coeffs()[-1]), -1, P), P)
    g = we.gcd(wm)
    quiet or print('eliminants: deg', we.degree(), wm.degree(), 'gcd degree', g.degree(), 'equal', we == wm)
    w = g
    ce = {k: nmod_poly(list(n), P) % w for k, (n, d) in pe.coordinates().items()}
    cm = {k: nmod_poly(list(n), P) % w for k, (n, d) in pm.coordinates().items()}
    # checks of the known matching
    for name, expr in (('nr2', ce['e3_3'] * (P - 1) + nmod_poly([P - 2 * hv * sv % P], P)), ('ni2', ce['e3_1'] * (P - 1))):
        quiet or print('check', name, 'matches:', (cm[name] - expr) % w == 0)
    n = w.degree()
    mons = [m for d in range(D + 1) for m in itertools.combinations_with_replacement(range(5), d)]
    cols = []
    for m in mons:
        q = nmod_poly([1], P)
        for i in m:
            q = (q * ce[cv[i]]) % w
        cols.append([int(q.coeffs()[j]) if j < len(q.coeffs()) else 0 for j in range(n)])
    A = nmod_mat(n, len(mons), [cols[c][r] for r in range(n) for c in range(len(mons))], P)
    quiet or print('basis monomials', len(mons), 'rank of the monomial matrix', A.rank())
    fits = {}
    for X in ('s1v', 'nr3', 'ni3', 'nr2', 'ni2'):
        q = cm[X]
        b = [int(q.coeffs()[j]) if j < len(q.coeffs()) else 0 for j in range(n)]
        Ab = nmod_mat(n, len(mons) + 1, [([cols[c][r] for c in range(len(mons))] + [b[r]])[k] for r in range(n) for k in range(len(mons) + 1)], P)
        if Ab.rank() != A.rank():
            print(X, ': no fit of degree <=', D); fits[X] = None; continue
        # solve least: use rref
        R = Ab.rref()[0]
        sol = {}
        for r in range(R.nrows()):
            row = [int(R[r, c]) for c in range(len(mons) + 1)]
            piv = next((c for c in range(len(mons)) if row[c]), None)
            if piv is not None:
                sol[piv] = row[-1]
        terms = {'*'.join(cv[i] for i in mons[c]) or '1': v for c, v in sol.items() if v}
        print(X, '=', terms) if not quiet else None
        fits[X] = terms
    return fits


if __name__ == '__main__':
    probe(*(int(a) % P for a in sys.argv[1:4]), D=int(sys.argv[4]) if len(sys.argv) > 4 else 2)
