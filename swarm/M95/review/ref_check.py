# Last updated 2026-11-26 09:02 by the referee of M95's prior-art check (Claude Opus 5.5)
"""Referee checks of M95's PRIOR_ART.md (I27), written independently of rank_test.py's Jacobian code.

A. The key step of Lemma K off the crossing. At random full stage-9 jets of M25's engine (all 47 coordinates random,
   a0 != 0), check the field syzygy of fact d3987f71 on the engine's own series, multiplied by W^3:
       L' := Om Tri(chi, F, Th) - 2 Th Tri(chi, F, Om)   against   R' := Om Bd(Dn) - 2 Dn Bd(Om),
   Om = i W, Th = i T, Dn = D, Tri = det of the (x, w, wbar) gradients, Bd(f) = B.grad f; the identity
   A'.grad(T/W^2) = B.grad(D/W^2) says L' = c R' for one constant c (orientation: c = +-1/2). Also W0 = 2 g0 and
   B0 = grad Re w at every jet (the only units the generator count needs: g0).
B. The ranks of PRIOR_ART Sec. 2 by a second Jacobian code: one dual variable eps per column, no truncated
   arithmetic (rank_test.py's Lin class truncates every product mod m^2). At every jet of rank_test.py's JSON
   outputs (prior/work/*.json, written by run_all.sh), with the free tops at 0 (as rank_test) and at random values.
   Also r37: the rank of the 37 generators of Lemma K (28 T rows and the 9 coefficients of D restricted to the plane
   Re w = 0, orthogonal to B0) in all 47 columns; Lemma K's generation implies r37 = r_tot at every point of the family.
C. Regular jets (a0 != 0) at (h0, g0, s0) = (3, 5, 7) mod 65521: what M25's engine leaves, and r_tot there.
D. The stratum of s0 = 0 that PRIOR_ART does not test: jets with nr2 = 0 and ni2 != 0 (outside L and outside the
   (ii-a) chart nr2 != 0), at (h0, g0) = (3, 5) mod 65521: msolve's dimension with the guard ni2 != 0.
One prime per item, one engine (M25's): CLAIM-level checks.
L. One jet of the symmetric family L (s0_excess.py's first) by the second Jacobian code.
usage: ref_check.py [A] [B] [C] [D] [L]
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import itertools
import os
import json
import random
import re
import time
sys.path.insert(0, str(Path('swarm/M25').resolve()))
from pjet import Eng
from slice import setup, dedupe
from flint import nmod_mat
from qslib import msolve as qm

WORK = Path('swarm/M95/prior/work')
SCR = Path(os.environ.get('REF_TMP', '/tmp/ref_m95'))
parts = set(sys.argv[1:]) or {'A', 'B', 'C', 'D', 'L'}
LABELS = [(i, j, k) for i in range(6) for j in range(6 - i) for k in range(6 - i - j) if (j + k) % 2 == 1]
assert len(LABELS) == 28


def grad(E, f):
    return E.s_dx(f), E.s_dw(f), E.s_dwb(f)


def tri(E, a, b, c):
    (ax, aw, ab), (bx, bw, bb), (cx, cw, cb) = grad(E, a), grad(E, b), grad(E, c)
    m, ad = E.s_mul, E.s_add
    t1 = m(ax, ad(m(bw, cb), m(bb, cw), -1))
    t2 = m(aw, ad(m(bx, cb), m(bb, cx), -1))
    t3 = m(ab, ad(m(bx, cw), m(bw, cx), -1))
    return ad(ad(t1, t2, -1), t3)


def bdot(E, chi, f):
    (cx, cw, cb), (fx, fw, fb) = grad(E, chi), grad(E, f)
    m, ad = E.s_mul, E.s_add
    return ad(m(cx, fx), E.s_scale(ad(m(cb, fw), m(cw, fb)), 2))


def part_A():
    P = 65521
    print('== A. syzygy of d3987f71 on M25\'s series at random jets with a0 != 0 (mod %d)' % P, flush=True)
    rng = random.Random(27)
    cs = set()
    for trial in range(6):
        E = Eng(P, 9, {}, [])
        for n in E.names:
            E.val[n] = E.c(rng.randrange(1, P))
        E.val['k0'] = E.c(1)
        d = E.fields(9)
        chi, F, Om, Th, Dn = d['chi'], d['F'], d['Om'], d['Th'], d['Dn']
        Lp = E.s_add(E.s_mul(Om, tri(E, chi, F, Th)), E.s_scale(E.s_mul(Th, tri(E, chi, F, Om)), -2))
        Rp = E.s_add(E.s_mul(Om, bdot(E, chi, Dn)), E.s_scale(E.s_mul(Dn, bdot(E, chi, Om)), -2))
        N = min(Lp[1], Rp[1])
        keys = sorted({k for k in list(Lp[0]) + list(Rp[0]) if sum(k) <= N})
        lv = {k: E.cval(Lp[0].get(k, E.zero)) for k in keys}
        rv = {k: E.cval(Rp[0].get(k, E.zero)) for k in keys}
        k0 = next(k for k in keys if rv[k])
        c = lv[k0] * pow(rv[k0], -1, P) % P
        bad = [k for k in keys if (lv[k] - c * rv[k]) % P]
        nz = sum(1 for k in keys if lv[k])
        per_deg = {dg: sum(1 for k in keys if sum(k) == dg and lv[k]) for dg in range(N + 1)}
        W0 = E.cval(Om[0].get((0, 0, 0), E.zero)) * pow(E.I, -1, P) % P
        g0, a0 = E.cval(E.val['g0']), E.cval(E.val['a0'])
        b0 = (E.cval(chi[0].get((1, 0, 0), E.zero)), E.cval(chi[0].get((0, 1, 0), E.zero)),
              E.cval(chi[0].get((0, 0, 1), E.zero)))
        cs.add(c)
        print('trial %d: a0 %d g0 %d | identity checked to degree %d on %d coefficients (%s non-zero per degree), '
              'L\' = c R\' with c = %d (1/2 = %d, -1/2 = %d); mismatches %d | W0 = Om0/i = %d, 2 g0 = %d | '
              'chi_1 coefficients (x, w, wbar) = %s'
              % (trial, a0, g0, N, len(keys), per_deg, c, pow(2, -1, P), P - pow(2, -1, P), len(bad), W0,
                 2 * g0 % P, b0), flush=True)
        assert not bad and nz > 0
    print('A RESULT: the identity holds with one constant c in %s at all 6 random jets (a0 != 0)' % sorted(cs),
          flush=True)


# ---------- B: Jacobians by one dual variable per column ----------
def rows_at(P, point, col=None):
    """the 56 raw rows (28 Th, 28 Dn) at `point`; with col: their eps-linear coefficients (d/d col)"""
    E = Eng(P, 9, {}, [], extra_vars=('eps',))
    for n in E.names:
        if n != 'eps':
            E.val[n] = E.c(point[n])
    if col is not None:
        E.val[col] = E.val[col] + E.gen['eps']
    d = E.fields(9)
    ie = E.ix['eps']
    out = []
    for nm in ('Th', 'Dn'):
        ser = d[nm][0]
        for l in LABELS:
            f = ser.get(l, E.zero)
            mon = [0] * len(E.names)
            if col is not None:
                mon[ie] = 1
            out.append(int(f.to_dict().get(tuple(mon), 0)) if not f.is_zero() else 0)
        for l, f in ser.items():
            assert l in LABELS or sum(l) > 5 or f.is_zero(), ('row outside the 56', nm, l)
    return out, E


def ranks_indep(P, point):
    vals0, E = rows_at(P, point)
    assert not any(vals0), 'not a stage-9 jet'
    cols = [n for n in E.names if n not in ('k0', 'eps')]
    assert len(cols) == 47
    C = {n: rows_at(P, point, n)[0] for n in cols}
    I = E.I
    # D restricted to Re w = 0 (w = i t, wbar = -i t): coefficient of x^i t^m = sum_{p+q=m} D[i,p,q] i^p (-i)^q
    gen37 = list(range(28))
    combos = []
    for i in range(6):
        for m in range(1, 6 - i, 2):
            combos.append([(28 + LABELS.index((i, pq, m - pq)), pow(I, pq, P) * pow(P - I, m - pq, P) % P)
                           for pq in range(m + 1)])
    assert len(combos) == 9

    def mat(columns, which='all'):
        if which == 'all':
            return nmod_mat([[c[r] for c in columns] for r in range(56)], P)
        rows = [[c[r] for c in columns] for r in gen37]
        for cb in combos:
            rows.append([sum(c[r] * f for r, f in cb) % P for c in columns])
        return nmod_mat(rows, P)
    fib = [n for n in cols if n not in ('h0', 'g0', 'a0', 'a1')]
    da1 = (2 * (1 + point['h0'] ** 2) - point['k1']) % P
    a0eff = [(x + da1 * y) % P for x, y in zip(C['a0'], C['a1'])]
    return dict(r_fib=mat([C[n] for n in fib]).rank(), r_fa=mat([C[n] for n in fib] + [a0eff]).rank(),
                r_par=mat([C[n] for n in fib] + [C['h0'], C['g0'], C['a1']]).rank(),
                r_tot=mat([C[n] for n in cols]).rank(), r37_tot=mat([C[n] for n in cols], 'gen').rank())


def evaluate(E0, f, vals):
    P = E0.p
    total = 0
    for mon, c in f.to_dict().items():
        term = int(c)
        for n, e in zip(E0.names, mon):
            if e:
                term = term * pow(vals[n], e, P) % P
        total = (total + term) % P
    return total


def point_from(P, hgs, low, tops='zero', rng=None):
    h0, g0, s0 = hgs
    E0 = setup(P, 9, h0, 0, g0, s0, verbose=False)
    for st in range(5, 10):
        E0.solve_stage(st)
        E0.solve_core_linear()
    vals = {n: 0 for n in E0.names}
    vals.update(low)
    if tops == 'random':
        for n in E0.pending:
            if n not in low:
                vals[n] = rng.randrange(P)
    point = {n: evaluate(E0, E0.val[n], vals) if n in E0.val else vals[n] for n in E0.names}
    for n in low:
        point[n] = low[n]
    for n in E0.pending:
        point[n] = vals[n]
    return point


def part_B():
    print('== B. ranks by a second Jacobian code (one dual variable per column), tops 0 and random', flush=True)
    rng = random.Random(95)
    files = sorted(WORK.glob('p*.json'))
    if not files:
        print('B: no rank_test JSON in %s (run prior/run_all.sh first)' % WORK, flush=True)
        sys.exit(3)
    for fp in files:
        d = json.loads(fp.read_text())
        P, hgs = d['p'], d['hgs']
        for j, jet in enumerate(d['jets']):
            for tops in ('zero', 'random'):
                t0 = time.monotonic()
                pt = point_from(P, hgs, jet['low'], tops, rng)
                r = ranks_indep(P, pt)
                same = all(r[k] == jet[k] for k in ('r_fib', 'r_fa', 'r_par', 'r_tot'))
                print('B %s jet %d tops %-6s: %s | rank_test: %s %s | r37 = r_tot: %s (%.1f s)'
                      % (fp.stem, j, tops, r, [jet[k] for k in ('r_fib', 'r_fa', 'r_par', 'r_tot')],
                         'AGREE' if same else 'DIFFER', r['r37_tot'] == r['r_tot'], time.monotonic() - t0),
                      flush=True)


def krull(lms, allv):
    sup = [frozenset(v for v in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', m) if v in allv) for m in lms]
    for k in range(len(allv), -1, -1):
        for S in itertools.combinations(allv, k):
            if not any(t <= set(S) for t in sup):
                return k, list(S)
    return -1, []


def part_C():
    P, h0, g0, s0 = 65521, 3, 5, 7
    print('== C. regular jets (a0 != 0) at (3, 5, 7) mod %d: fibre dimension by random coordinate slices, ranks'
          % P, flush=True)
    rng = random.Random(11)
    SCR.mkdir(exist_ok=True)
    for a0 in (11, 4321):
        E0 = setup(P, 9, h0, a0, g0, s0, verbose=False)
        for st in range(5, 10):
            E0.solve_stage(st)
            E0.solve_core_linear()
        E0.conditions = dedupe(E0.conditions, P)
        conds = [f for st, f in E0.conditions]
        used = sorted({E0.names[i] for f in conds for i, dg in enumerate(f.degrees()) if dg}, key=E0.names.index)
        free = [n for n in list(E0.core) + list(E0.pending) if n not in used]
        print('C a0 = %d: core %s pending %s; %d conditions in %s; unused %s' % (a0, E0.core, E0.pending,
                                                                          len(conds), used, free), flush=True)
        # Krull (Lemma K): the fibre over (h0, g0, s0, a0) has dimension >= 6 everywhere; test "= 6" at random points:
        # fix d = 6 - #unused used coordinates at random values (finite non-empty: dimension d there), and d + 1 (empty)
        d = 6 - len(free)
        for extra in (0, 1):
            for t in range(2):
                S = rng.sample(used, d + extra)
                fix = {n: rng.randrange(1, P) for n in S}
                gens = list(E0.ctx.gens())
                imgs = [E0.c(fix[n]) if n in fix else gens[i] for i, n in enumerate(E0.names)]
                sub = [f.compose(*imgs) for f in conds]
                sub = [f for f in sub if not f.is_zero()]
                rest = [n for n in used if n not in fix]
                inp2 = SCR / ('C_a%d_%d_%d.ms' % (a0, extra, t))
                qm.write_input(inp2, sub, P, variables=rest, keep_unused=True)
                r2 = qm.run_msolve(inp2, timeout=600, mode='solve', param=1, executable='msolve')
                a = r2.answer
                print('C a0 = %d: %d random coordinates fixed %s: %s' % (a0, d + extra, S, r2.summary()), flush=True)
                if extra or not a.ok or a.status == qm.UNIT or a.dimension != 0:
                    continue
                par = a.parametrization()
                orbs = qm.galois_orbits(par, check=sub)
                rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
                print('   %d points (%d distinct), %d rational' % (par.degree, par.n_points, len(rat)), flush=True)
                for o in rat[:1]:
                    vals = {n: 0 for n in E0.names}
                    vals.update(fix)
                    for n in free:
                        vals[n] = rng.randrange(P)
                    for n in rest:
                        vals[n] = o.coordinates[n][0] % P
                    pt = {n: evaluate(E0, E0.val[n], vals) if n in E0.val else vals[n] for n in E0.names}
                    for n in list(E0.core) + list(E0.pending):
                        pt[n] = vals[n]
                    r = ranks_indep(P, pt)
                    print('   regular jet: %s (expected r_tot = r37 = 37: smooth of dimension 10)' % r, flush=True)


def part_D():
    P, h0, g0 = 65521, 3, 5
    print('== D. s0 = 0, nr2 = 0 with ni2 != 0, at (h0, g0) = (%d, %d) mod %d' % (h0, g0, P), flush=True)
    E0 = setup(P, 9, h0, 0, g0, 0, verbose=False)
    for st in range(5, 10):
        E0.solve_stage(st)
        E0.solve_core_linear()
    E0.conditions = dedupe(E0.conditions, P)
    conds = [f for st, f in E0.conditions]
    used = sorted({E0.names[i] for f in conds for i, dg in enumerate(f.degrees()) if dg}, key=E0.names.index)
    half = pow(2, -1, P)
    a1, a2, H = E0.val['a1'], E0.val['a2'], E0.val['h0']
    nr2 = (E0.c(1) - H * H - E0.val['k1'] - a1 * H * 2) * half
    ni2 = (E0.c(0) - a2 + a1 * 2 + H * 2 - E0.val['h1']) * half
    vs = sorted(set(used) | {E0.names[i] for f in (nr2, ni2) for i, dg in enumerate(f.degrees()) if dg},
                key=E0.names.index)
    SCR.mkdir(exist_ok=True)
    for name, polys, guards in (('nr2=0,ni2!=0', conds + [nr2], [ni2]), ('ni2=0,nr2!=0', conds + [ni2], [nr2]),
                                ('all,nr2!=0', conds, [nr2])):
        inp = SCR / ('D_%s.ms' % name.replace('!', 'n').replace('=', '').replace(',', '_'))
        info = qm.write_input(inp, polys, P, variables=vs, guards=guards, keep_unused=True)
        run = qm.run_msolve(inp, timeout=600, mode='solve', param=1, executable='msolve')
        a = run.answer
        if not a.ok:
            print('D %s: NO ANSWER %s' % (name, run.summary()), flush=True)
            continue
        print('D %s: %s' % (name, run.summary()), flush=True)
        if a.status != qm.UNIT and a.dimension == 0:
            par = a.parametrization()
            print('   points: degree %s distinct %s' % (par.degree, par.n_points), flush=True)
        if a.status != qm.UNIT and a.dimension != 0:
            run2 = qm.run_msolve(inp, timeout=600, mode='g1', executable='msolve')
            allv = list(info.variables)
            dim, _ = krull(run2.answer.leading_monomials(), allv)
            print('   Krull dimension %d in %d variables (guard variable included), + %d free tops = %d'
                  % (dim, len(allv), len([n for n in E0.pending if n not in vs]),
                     dim + len([n for n in E0.pending if n not in vs])), flush=True)


def part_L():
    """one jet of the symmetric family L on s0 = 0, rebuilt as s0_excess.py does (seed 95, its first trial)"""
    P, h0, g0 = 65521, 3, 5
    print('== L. the symmetric family L on s0 = 0 at (3, 5): ranks at s0_excess.py\'s first jet', flush=True)
    random.seed(95)
    E0 = setup(P, 9, h0, 0, g0, 0, verbose=False)
    for st in range(5, 10):
        E0.solve_stage(st)
        E0.solve_core_linear()
    E0.conditions = dedupe(E0.conditions, P)
    conds = [f for st, f in E0.conditions]
    used = sorted({E0.names[i] for f in conds for i, dg in enumerate(f.degrees()) if dg}, key=E0.names.index)
    half = pow(2, -1, P)
    a1, a2, H = E0.val['a1'], E0.val['a2'], E0.val['h0']
    nr2 = (E0.c(1) - H * H - E0.val['k1'] - a1 * H * 2) * half
    ni2 = (E0.c(0) - a2 + a1 * 2 + H * 2 - E0.val['h1']) * half
    S = ['h3', 'g1', 'g2', 'g4']          # s0_excess.py's independent set (prior/runs.txt)
    fix = {n: random.randrange(1, P) for n in S}
    gens = list(E0.ctx.gens())
    imgs = [E0.c(fix[n]) if n in fix else gens[i] for i, n in enumerate(E0.names)]
    sub = [f.compose(*imgs) for f in conds + [nr2, ni2]]
    sub = [f for f in sub if not f.is_zero()]
    rest = [n for n in used if n not in fix]
    SCR.mkdir(exist_ok=True)
    inp = SCR / 'L_pt0.ms'
    qm.write_input(inp, sub, P, variables=rest, keep_unused=True)
    run = qm.run_msolve(inp, timeout=300, mode='solve', param=1, executable='msolve')
    par = run.answer.parametrization()
    o = [o for o in qm.galois_orbits(par, check=sub) if o.degree == 1][0]
    vals = {n: 0 for n in E0.names}
    vals.update(fix)
    for n in rest:
        vals[n] = o.coordinates[n][0] % P
    pt = {n: evaluate(E0, E0.val[n], vals) if n in E0.val else vals[n] for n in E0.names}
    for n in used:
        pt[n] = vals[n]
    print('L jet: nr2 %d ni2 %d; %s (s0_excess.py: 33, 33, 34, 34)'
          % (evaluate(E0, nr2, vals), evaluate(E0, ni2, vals), ranks_indep(P, pt)), flush=True)


t00 = time.monotonic()
for part, fn in (('A', part_A), ('B', part_B), ('C', part_C), ('D', part_D), ('L', part_L)):
    if part in parts:
        fn()
print('DONE %.1f s' % (time.monotonic() - t00), flush=True)
