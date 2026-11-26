# Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)
"""The stage-9 crossing fibre on s0 = 0 in M25's engine, mod p, without the guard nr2 != 0: its dimension, and the
dimension of its part with nr2 = 0 and with nr2 = ni2 = 0 (the symmetric jets L), from msolve's leading ideals.
Then the ranks of rank_test.py at points of L cut out by random affine hyperplanes.
One prime, one engine: CLAIM.

usage: s0_excess.py P h0 g0
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import itertools
import json
import random
import re
import time
sys.path.insert(0, str(Path('swarm/M25').resolve()))
sys.path.insert(0, str(Path('swarm/M95/prior').resolve()))
from slice import setup, dedupe
from pjet import Eng
from flint import nmod_mat
from qslib import msolve as qm

P, h0, g0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(95)
t0 = time.monotonic()
E0 = setup(P, 9, h0, 0, g0, 0, verbose=False)
for st in range(5, 10):
    E0.solve_stage(st)
    E0.solve_core_linear()
E0.conditions = dedupe(E0.conditions, P)
conds = [f for st, f in E0.conditions]
used = sorted({E0.names[i] for f in conds for i, d in enumerate(f.degrees()) if d}, key=E0.names.index)
half = pow(2, -1, P)
a1, a2 = E0.val['a1'], E0.val['a2']
H = E0.val['h0']
nr2 = (E0.c(1) - H * H - E0.val['k1'] - a1 * H * 2) * half
ni2 = (E0.c(0) - a2 + a1 * 2 + H * 2 - E0.val['h1']) * half
extra = sorted({E0.names[i] for f in (nr2, ni2) for i, d in enumerate(f.degrees()) if d} - set(used),
               key=E0.names.index)
vars_ = used + extra
free = [n for n in E0.pending if n not in vars_]
print('FIBRE', dict(p=P, hg=[h0, g0], core=E0.core, pending=E0.pending, used=used, extra_for_nr2_ni2=extra,
                    free_tops=free), flush=True)
work = Path('swarm/M95/prior/work'); work.mkdir(exist_ok=True)


def krull_dim(lms, variables):
    supports = []
    for m in lms:
        s = frozenset(v for v in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', m) if v in variables)
        supports.append(s)
    if any(not s for s in supports):
        return -1
    for k in range(len(variables), -1, -1):
        for S in itertools.combinations(variables, k):
            S = set(S)
            if not any(s <= S for s in supports):
                return k
    return 0


def dim_of(polys, name):
    inp = work / ('s0ex_p%d_%d_%d_%s.ms' % (P, h0, g0, name))
    qm.write_input(inp, polys, P, variables=vars_, keep_unused=True)
    run = qm.run_msolve(inp, timeout=600, mode='g1', executable='msolve')
    if not run.answer.ok:
        print('DIM', name, 'NO ANSWER', run.summary(), flush=True)
        return None
    lms = run.answer.leading_monomials()
    d = krull_dim(lms, list(vars_))
    vd = run.answer.vdim() if d == 0 else None
    print('DIM', name, dict(dim_in_vars=d, plus_free_tops=d + len(free) if d >= 0 else None, vdim=vd,
                            seconds=round(run.seconds, 1)), flush=True)
    return d


d_all = dim_of(conds, 'all')
d_n = dim_of(conds + [nr2], 'nr2_0')
d_L = dim_of(conds + [nr2, ni2], 'L')


# ---- points of L: fix a maximal independent set of L's leading ideal at random values, solve for the rest ----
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




def independent_set(polys):
    inp = work / ('s0ex_p%d_%d_%d_Lind.ms' % (P, h0, g0))
    qm.write_input(inp, polys, P, variables=vars_, keep_unused=True)
    run = qm.run_msolve(inp, timeout=600, mode='g1', executable='msolve')
    lms = run.answer.leading_monomials()
    sup = [frozenset(v for v in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', m) if v in vars_) for m in lms]
    for k in range(len(vars_), -1, -1):
        for S in itertools.combinations(vars_, k):
            if not any(t <= set(S) for t in sup):
                return list(S)


Lpolys = conds + [nr2, ni2]
S = independent_set(Lpolys)
print('L_INDEPENDENT_SET', S, flush=True)
found = 0
for trial in range(12):
    fix = {n: random.randrange(1, P) for n in S}
    sub = [f for f in Lpolys]
    gens = list(E0.ctx.gens())
    imgs = [E0.c(fix[n]) if n in fix else gens[i] for i, n in enumerate(E0.names)]
    sub = [f.compose(*imgs) for f in sub]
    sub = [f for f in sub if not f.is_zero()]
    rest = [n for n in vars_ if n not in fix]
    inp = work / ('s0ex_p%d_%d_%d_Lpt%d.ms' % (P, h0, g0, trial))
    qm.write_input(inp, sub, P, variables=rest, keep_unused=True)
    run = qm.run_msolve(inp, timeout=300, mode='solve', param=1, executable='msolve')
    par = run.answer.parametrization() if run.answer.ok else None
    if par is None:
        print('L_TRIAL', trial, run.summary(), flush=True)
        continue
    orbs = qm.galois_orbits(par, check=sub)
    rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
    print('L_TRIAL', trial, dict(degree=par.degree, n_points=par.n_points, rational=len(rat)), flush=True)
    for o in rat[:2]:
        vals = {n: 0 for n in E0.names}
        vals.update(fix)
        for n in rest:
            vals[n] = o.coordinates[n][0] % P
        point = {n: evaluate(E0.val[n], vals) if n in E0.val else 0 for n in E0.names}
        for n in vars_:
            point[n] = vals[n]
        r = ranks(point)
        r['nr2'] = evaluate(nr2, vals); r['ni2'] = evaluate(ni2, vals)
        print('L_JET', json.dumps(r, default=int), flush=True)
        found += 1
    if found >= 4:
        break
print('SECONDS', round(time.monotonic() - t0, 1), flush=True)
