"""Referee of M132: positive control of the referee's level-4/5 code (nearaxis_helical_gen.py) at KILLING data.
A Killing germ on a helical axis has x = Re(g/K) constant, x0^2 = C (so hF = x0^2 + y^2 - 2 w y); it is the jet of a
helically symmetric vacuum field, so every level must be solvable for its new constants. The conditions (functions
of x in the json) are evaluated AT x = x0 (not coefficientwise).  Level by level, the new constants enter linearly:
level 3 (hFF, omF, omG), level 4 (hFFF, lFF, lFG, lGG), level 5 (hFFFF, mFFF, mFFG, mFGG, mGGG). At each level:
rank of A and of [A|b] (exact over Q(i)); free constants are then fixed at random rationals.
Usage: python killing_control.py hel_sys_L5.json [seed]"""
import json, random, sys
from pathlib import Path
import sympy as sp

S = json.loads(Path(sys.argv[1]).read_text())
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = random.Random(seed)
VARS = S['vars']
X = sp.Symbol('x')
syms = {v: sp.Symbol(v) for v in VARS}
loc = dict(syms, x=X)


def rq():
    return sp.Rational(rng.randint(-40, 40), rng.randint(1, 13))


x0, y0, w0 = rq(), rq(), rq()
while y0 == 0:
    y0 = rq()
vals = {'w': w0, 'y': y0, 'hF': x0 ** 2 + y0 ** 2 - 2 * w0 * y0}
conds = {}
for nm, rows in S['conds'].items():
    e = 0
    for k, re, im in rows:
        e += (sp.sympify(re.replace('^', '**'), locals=loc) + sp.I * sp.sympify(im.replace('^', '**'), locals=loc)) * X ** k
    conds[nm] = sp.expand(e.subs(X, x0))
LEV = {3: (['H_02', 'H_11', 'H_20'], ['hFF', 'omF', 'omG']),
       4: (['W_11', 'H_03', 'H_12', 'H_21', 'H_30'], ['hFFF', 'lFF', 'lFG', 'lGG']),
       5: (['W_12', 'W_21', 'H_04', 'H_13', 'H_22', 'H_31', 'H_40'], ['hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG'])}
print('Killing point: x0 = %s, y = %s, w = %s, hF = %s (seed %d)' % (x0, y0, w0, vals['hF'], seed))
for lev in (3, 4, 5):
    names, unk = LEV[lev]
    names = [n for n in names if n in conds]
    rows, rhs = [], []
    for n in names:
        e = sp.expand(conds[n].subs({syms[k]: v for k, v in vals.items()}))
        for part in (sp.re, sp.im):
            pe = sp.expand(part(e)) if False else None
        # complex equation e = 0 -> two real equations (all unknowns real)
        coeffs = [sp.expand(sp.diff(e, syms[u])) for u in unk]
        const = sp.expand(e.subs({syms[u]: 0 for u in unk}))
        assert all(not c.free_symbols for c in coeffs) and not const.free_symbols, (n, coeffs, const)
        for part in (sp.re, sp.im):
            rows.append([part(c) for c in coeffs])
            rhs.append(-part(const))
    A = sp.Matrix(rows)
    Ab = A.row_join(sp.Matrix(rhs))
    rA, rAb = A.rank(), Ab.rank()
    print('level %d: %d real equations in %d new constants %s: rank A = %d, rank [A|b] = %d -> %s'
          % (lev, len(rows), len(unk), unk, rA, rAb, 'consistent' if rA == rAb else 'INCONSISTENT'), flush=True)
    if rA != rAb:
        break
    # pick a solution: free unknowns random, the rest solved
    sol = sp.linsolve((A, sp.Matrix(rhs)), [syms[u] for u in unk])
    (s0,) = list(sol)
    free = sorted(set().union(*[sp.sympify(c).free_symbols for c in s0]), key=str)
    fv = {f: rq() for f in free}
    for u, c in zip(unk, s0):
        vals[u] = sp.nsimplify(sp.sympify(c).subs(fv))
print('constants:', {k: str(v) for k, v in vals.items()})
