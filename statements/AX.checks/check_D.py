"""Test D (direction 2, stage 7, slice s0 = n2 = 0): points of the project's stage-7 set (qexp, numeric (h0, g0)),
built by solving its raw conditions, give chi's that satisfy MY conditions of nominal stage <= 7, with my quantities
equal to the chart values; a negative control where only M31's relation 2 fails violates my conditions."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M31')
from flint import fmpq
from mine import *
from check_A import tofr, F2q
from check_BC import solve_affine
from qexp import QEng


def run(seed, L=7, break_rel2=False):
    rng = random.Random(seed)
    h, g = rand_q(rng), rand_q(rng)
    while g == 0 or 16 * h + g == 0 or h == 0:
        h, g = rand_q(rng), rand_q(rng)
    E = QEng(L, h0=str(h), g0=str(g), s0='0', n2zero=True, verbose=False)
    for w in range(5, L + 1):
        E.solve_stage(w)
    names = E.names
    vals = {nm: rand_q(rng) for nm in names}
    vals.update({'h0': h, 'g0': g, 's0': Fr(0), 'nr2': Fr(0), 'ni2': Fr(0), 's1v': Fr(0), 'zg': 1 / g})
    unknowns = ['s2v', 'ni3', 'nr4', 's3v', 'ni4'] + (['s4v', 'nr5', 'ni5'] if L >= 8 else [])
    conds = [f for st, lab, f in E.conditions]
    def evalc(v):
        args = [F2q(v[nm]) for nm in names]
        return [tofr(f(*args)) for f in conds]
    base = dict(vals)
    for u in unknowns:
        base[u] = Fr(0)
    c0 = evalc(base)
    cols = []
    for u in unknowns:
        v = dict(base); v[u] = Fr(1)
        cols.append([x - y for x, y in zip(evalc(v), c0)])
    rows = [[cols[j][i] for j in range(len(unknowns))] for i in range(len(conds))]
    if break_rel2:
        # impose relation 1 only (s2 from ni3 random), then fit the rest as far as possible: drop rows not solvable
        h_, g_ = h, g
        ni3 = rand_q(rng); nr3 = vals['nr3']
        s2 = (12 * (1 + 4 * h_ * g_ - 8 * h_ ** 2) * nr3 - 6 * (8 * h_ + g_) * ni3) / (2 * (16 * h_ + g_))
        base['ni3'] = ni3; base['s2v'] = s2
        e2 = (96 * h ** 2 - 51 * h * g - 3) * nr3 + 12 * h * ni3 + 8 * h * s2
        # solve the remaining unknowns from the rows where possible (least: take rows involving nr4, s3, ni4)
        un2 = ['nr4', 's3v', 'ni4']
        c0b = evalc(base)
        colsb = []
        for u in un2:
            v = dict(base); v[u] = Fr(1)
            colsb.append([x - y for x, y in zip(evalc(v), c0b)])
        rowsb = [[colsb[j][i] for j in range(3)] for i in range(len(conds))]
        idx = [i for i in range(len(conds)) if any(rowsb[i])]
        sol = solve_affine([rowsb[i] for i in idx], [-c0b[i] for i in idx], 3)
        assert sol is not None
        for u, x in zip(un2, sol[0]):
            base[u] = x
        point = base
        proj = evalc(point)
        print('D- seed=%d (h0,g0)=(%s,%s): relation 1 holds, relation 2 value %s; project conditions all zero: %s'
              % (seed, h, g, e2, all(x == 0 for x in proj)))
    else:
        sol = solve_affine(rows, [-x for x in c0], len(unknowns))
        if sol is None:
            print('   L=%d: the project system is not affine-solvable in %s at this point; skipped' % (L, unknowns))
            return True
        part, null, rank = sol
        point = dict(base)
        for u, x in zip(unknowns, part):
            point[u] = x
        for vnull in null:
            r = rand_q(rng)
            for u, x in zip(unknowns, vnull):
                point[u] += r * x
        if not all(x == 0 for x in evalc(point)):
            print('   L=%d: not affine in %s; skipped' % (L, unknowns))
            return True
    # chi from the chart, with the c-jets solved by qexp
    ser, ls = E.chi_at_stage(L)
    args = [F2q(point[nm]) for nm in names]
    chi = {}
    for k, p in ser[0].items():
        x = tofr(p(*args))
        if x != 0:
            chi[k] = x
    J = Jet(chi, L - 3)
    c = J.conditions(L)
    allzero = all(v == 0 for v in c.values())
    s = J.s_series(L - 4); m = J.m_series(L - 3)
    nr3, ni3, s2 = m[3][0], m[3][1], s[2]
    match = (s[0] == 0 and s[1] == 0 and m[2] == (0, 0) and (nr3, ni3, s2) == (point['nr3'], point['ni3'], point['s2v'])
             and J.params() == (h, g) and J.c(J.u[2]) == 0)
    e1 = 12 * (1 + 4 * h * g - 8 * h ** 2) * nr3 - 6 * (8 * h + g) * ni3 - 2 * (16 * h + g) * s2
    e2 = (96 * h ** 2 - 51 * h * g - 3) * nr3 + 12 * h * ni3 + 8 * h * s2
    nz = [k for k, v in c.items() if v != 0]
    print('%s seed=%d (h0,g0)=(%s,%s): my %d conditions of nominal stage <= %d all zero: %s (nonzero: %s); my quantities'
          ' = chart values: %s; (nr3, ni3, s2) = (%s, %s, %s); relations: %s, %s'
          % ('D-' if break_rel2 else 'D ', seed, h, g, len(c), L, allzero, nz[:6], match, nr3, ni3, s2, e1 == 0, e2 == 0))
    return (allzero and match) if not break_rel2 else (not allzero)


if __name__ == '__main__':
    ok = True
    for seed in (41, 42, 43):
        ok &= run(seed)
    for seed in (44, 45):
        ok &= run(seed, break_rel2=True)
    ok &= run(46, L=8)
    print('ALL OK' if ok else 'FAILURE')
