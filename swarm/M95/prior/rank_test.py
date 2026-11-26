# Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)
"""I27's first test: Jacobian ranks of the 56 raw stage-9 rows (M25's T, D Taylor coefficients of total degree <= 5,
odd transverse degree; X40's `full_jet_arc.py`) at crossing jets (a0 = 0) of chosen fibres, mod p.

At each F_p-rational crossing jet q of the fibre over (h0, g0, s0) (top coordinates set to 0) it prints
  r_fib  : rank in the 43 fibre columns (h0, g0, s0, a0 frozen; a1 by (E0))            [X40's lemma: 37 => smooth]
  r_fa   : rank in the fibre columns plus the a0 column (s0 frozen, a1 by (E0))
  r_par  : rank in the fibre columns plus h0, g0, a1 (the total crossing slice a0 = 0)
  r_tot  : rank in all 47 columns (fibre, h0, g0, a0, a1): the total family, parameters moving
  r_low  : rank of the crossing conditions' Jacobian in the remaining core coordinates (reducedness at q)
Reading (PRIOR_ART.md Sec. 4): X40's count gives at most 37 local generators near a0 = 0 (parameters frozen or not).
r_tot = 37: the total stage-9 family is smooth of dimension 10 at q; r_par = 37 as well: a0 is a submersion there.
One prime, one engine (M25): CLAIM.

usage: rank_test.py P h0 g0 s0 [--max N] [--guard nr2]   (guard nr2: only jets with nr2 != 0, for s0 = 0)
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import json
import time
import argparse
sys.path.insert(0, str(Path('swarm/M25').resolve()))
from pjet import Eng
from slice import setup, dedupe
from flint import nmod_mat
from qslib import msolve as qm

ap = argparse.ArgumentParser()
ap.add_argument('P', type=int)
ap.add_argument('h0', type=int)
ap.add_argument('g0', type=int)
ap.add_argument('s0', type=int)
ap.add_argument('--max', type=int, default=40, help='rational jets to test at most')
ap.add_argument('--guard', default='', help="'nr2': Rabinowitsch guard nr2 != 0 (the (ii-a) chart)")
ap.add_argument('--tag', default='')
ap.add_argument('--timeout', type=int, default=600)
A = ap.parse_args()
P, h0, g0, s0 = A.P, A.h0 % A.P, A.g0 % A.P, A.s0 % A.P
t0 = time.monotonic()
work = Path('swarm/M95/prior/work'); work.mkdir(exist_ok=True)
tag = A.tag or 'p%d_%d_%d_%d%s' % (P, h0, g0, s0, '_' + A.guard if A.guard else '')

# ---- the crossing fibre in M25's engine (constant pivots only) ----
E0 = setup(P, 9, h0, 0, g0, s0, verbose=False)
for st in range(5, 10):
    E0.solve_stage(st)
    E0.solve_core_linear()
E0.conditions = dedupe(E0.conditions, P)
core, pending = list(E0.core), list(E0.pending)
conds = [f for st, f in E0.conditions]
used = sorted({E0.names[i] for f in conds for i, d in enumerate(f.degrees()) if d}, key=E0.names.index)
print('FIBRE', dict(p=P, hgs=[h0, g0, s0], core=core, pending=pending, conditions=len(conds), used=used,
                    seconds=round(time.monotonic() - t0, 1)), flush=True)
free_tops = [n for n in pending if n not in used]
vars_ = used
# nr2 = Re U / 2 at a0 = 0, U = -i a2 + 2 i lam a1 + (lam^2 - lam')(1 - i a), lam = k + i h, k0 = 1
a1v = E0.val['a1']
nr2 = (E0.c(1) - E0.val['h0'] * E0.val['h0'] - E0.val['k1'] - a1v * E0.val['h0'] * 2) * pow(2, -1, P)
guards = []
if A.guard == 'nr2':
    guards = [nr2]
inp = work / ('%s.ms' % tag)
w = qm.write_input(inp, conds, P, variables=vars_, guards=guards)
run = qm.run_msolve(inp, timeout=A.timeout, mode='solve', param=1, executable='msolve', cores=None)
print('MSOLVE', run.summary(), flush=True)
ans = run.answer
if not ans.ok:
    print('NO ANSWER from msolve: stopping', flush=True)
    sys.exit(3)
if ans.status == qm.UNIT:
    print('NO CROSSING JET: the crossing conditions generate the unit ideal mod p', flush=True)
    sys.exit(0)
par = ans.parametrization()
if par is None:
    print('NO PARAMETRISATION (positive-dimensional fibre?): stopping', flush=True)
    sys.exit(3)
print('PARAM', dict(degree=par.degree, n_points=par.n_points, variables=par.variables), flush=True)
orbits = qm.galois_orbits(par, check=conds)
degs = sorted(o.degree for o in orbits)
print('ORBIT_DEGREES', degs, 'multiplicity_total', par.degree, 'distinct', par.n_points, flush=True)
rational = [o for o in orbits if o.degree == 1 and o.coordinates is not None]
print('RATIONAL_POINTS', len(rational), flush=True)


def evaluate(f, vals):
    total = 0
    for mon, c in f.to_dict().items():
        term = int(c)
        for n, e in zip(E0.names, mon):
            if e:
                term = term * pow(vals[n], e, P) % P
        total = (total + term) % P
    return total


class Lin(Eng):
    """M25's engine on first-order jets: every monomial of total degree >= 2 in the generators is dropped."""
    def __init__(self):
        super().__init__(P, 9, {}, [])

    def trunc(self, f):
        return self.ctx.from_dict({m: c for m, c in f.to_dict().items() if sum(m) <= 1})

    def xs_mul(self, a, b, n):
        return [self.trunc(sum((a[i] * b[d - i] for i in range(d + 1) if i < len(a) and d - i < len(b)), self.zero))
                for d in range(n + 1)]

    def s_mul(self, A_, B_):
        out, N = super().s_mul(A_, B_)
        return {m: self.trunc(f) for m, f in out.items() if not self.trunc(f).is_zero()}, N


labels = [(kind, (i, j, k)) for kind in ('Th', 'Dn') for i in range(6) for j in range(6 - i) for k in range(6 - i - j)
          if (j + k) % 2 == 1]
assert len(labels) == 56


def ranks(point):
    E = Lin()
    cols = [n for n in E.names if n != 'k0']
    for n in E.names:
        E.val[n] = E.c(point[n]) + (E.gen[n] if n in cols else E.zero)
    data = E.fields(9)
    rows = {(kind, m): f for kind in ('Th', 'Dn') for m, f in data[kind][0].items()}
    zero = tuple([0] * len(E.names))
    const = [int(rows[l].to_dict().get(zero, 0)) if l in rows else 0 for l in labels]
    assert not any(const), 'the point is not a stage-9 jet'
    assert all(l in labels or rows[l].is_zero() for l in rows), 'a raw row outside the 56'

    def col(n):
        mon = [0] * len(E.names); mon[E.ix[n]] = 1; mon = tuple(mon)
        return [int(rows[l].to_dict().get(mon, 0)) if l in rows else 0 for l in labels]
    C = {n: col(n) for n in cols}
    fib = [n for n in cols if n not in ('h0', 'g0', 'a0', 'a1')]
    assert len(fib) == 43, len(fib)
    da1 = (2 * (1 + point['h0'] ** 2) - point['k1']) % P          # d a1 / d a0 at a0 = 0, s0 frozen (E0)
    a0eff = [(x + da1 * y) % P for x, y in zip(C['a0'], C['a1'])]

    def rk(columns):
        return nmod_mat([[c[r] for c in columns] for r in range(56)], P).rank()
    return dict(r_fib=rk([C[n] for n in fib]), r_fa=rk([C[n] for n in fib] + [a0eff]),
                r_par=rk([C[n] for n in fib] + [C['h0'], C['g0'], C['a1']]), r_tot=rk([C[n] for n in cols]))


# Jacobian of the crossing conditions in the used core coordinates
def low_rank(vals):
    M = []
    for f in conds:
        M.append([evaluate(f.derivative(E0.ix[n]), vals) for n in vars_])
    return nmod_mat(M, P).rank() if M else 0


records = []
for o in rational[:A.max]:
    vals = {n: 0 for n in E0.names}
    for n in vars_:
        vals[n] = o.coordinates[n][0] % P
    point = {n: evaluate(E0.val[n], vals) if n in E0.val else 0 for n in E0.names}
    for n in vars_:
        point[n] = vals[n]
    r = ranks(point)
    r['r_low'] = low_rank(vals)
    r['nr2'] = evaluate(nr2, vals)
    r['mult'] = o.multiplicity
    r['low'] = {n: vals[n] for n in vars_}
    records.append(r)
    print('JET', json.dumps(r, default=int), flush=True)
out = work / ('%s.json' % tag)
out.write_text(json.dumps(dict(p=P, hgs=[h0, g0, s0], guard=A.guard, core=core, pending=pending, used=used,
                               degree=par.degree, n_points=par.n_points, orbit_degrees=degs, jets=records), indent=1, default=int))
print('DONE', out, 'SECONDS', round(time.monotonic() - t0, 1), flush=True)
