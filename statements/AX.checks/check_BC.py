"""Test B: points of my stage-L variety (stages 5, 6, 7), built from the text's definitions alone, satisfy the
project's raw conditions (qexp, (h0, g0, s0) symbolic) after computing the line quantities from the text.
Test C: from the text alone, with s0 = 0, n2 = 0: stage 5 forces (16 h0 + g0) s1 = 0; stages 6-7 force M31's two
linear relations between nr3, ni3, s2 (given s1 = 0)."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M31')
from flint import fmpq
from mine import *
from check_A import axis_type_chi, tofr, F2q
from qexp import QEng


def solve_affine(rows, rhs, nvar):
    """rows: list of lists (coefficients), rhs: list; solve rows . t = rhs. Returns (particular, nullbasis) or None."""
    A = [list(r) + [b] for r, b in zip(rows, rhs)]
    piv = []
    r = 0
    for c in range(nvar):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    for i in range(r, len(A)):
        if A[i][nvar] != 0:
            return None
    part = [Fr(0)] * nvar
    for i, c in enumerate(piv):
        part[c] = A[i][nvar]
    free = [c for c in range(nvar) if c not in piv]
    null = []
    for f in free:
        v = [Fr(0)] * nvar
        v[f] = Fr(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        null.append(v)
    return part, null, len(piv)


def affine_map(func, base, basis, n):
    """func(chi) -> list of values; affine in the coefficients t of chi = base + sum t_i basis_i.
    returns (rows, const) with func(base + sum t b) = const + rows . t (assumed affine; checked at one random point)"""
    f0 = func(base)
    cols = []
    for b in basis:
        fb = func(add(base, b))
        cols.append([x - y for x, y in zip(fb, f0)])
    rows = [[cols[j][i] for j in range(len(basis))] for i in range(len(f0))]
    # affinity check at a random point
    rng = random.Random(7)
    t = [rand_q(rng) for _ in basis]
    chi = base
    for ti, b in zip(t, basis):
        chi = add(chi, scale(b, ti))
    ft = func(chi)
    pred = [c + sum(r[j] * t[j] for j in range(len(t))) for r, c in zip(rows, f0)]
    assert ft == pred, 'not affine'
    return rows, f0


def conds_func(L):
    def f(chi):
        J = Jet(trunc(chi, L), L - 4)
        c = J.conditions(L)
        return [c[k] for k in sorted(c)]
    return f


def stage_list(L):
    """labels of the conditions of nominal stage exactly L (degree L - 4)"""
    J = None
    out = []
    for nm in ('T', 'D'):
        dg = L - 4
        for i in range(dg + 1):
            for j in range(dg - i + 1):
                out.append((nm, i, j, dg - i - j))
    return out


def exact_stage_func(L):
    labs = stage_list(L)
    def f(chi):
        J = Jet(trunc(chi, L), L - 4)
        return [ (J.T if nm == 'T' else J.D).get((i, j, k), Fr(0)) for nm, i, j, k in labs]
    return f


def extend(chi, degs, L, rng, extra_funcs=()):
    """solve the conditions of nominal stage <= L (whose lower part chi already satisfies up to stage min(degs)-1)
    for the coefficients of the degrees in degs (sigma-odd harmonic basis), plus extra affine equations.
    Returns (list of solutions chi: particular + each null direction added), rank, nvar."""
    basis = []
    for dg in degs:
        basis += odd_basis(dg)
    funcs = [exact_stage_func(w) for w in range(min(degs), L + 1)] + list(extra_funcs)
    rows, rhs = [], []
    for fn in funcs:
        R, c = affine_map(fn, chi, basis, None)
        rows += R
        rhs += [-x for x in c]
    sol = solve_affine(rows, rhs, len(basis))
    if sol is None:
        return None, None, len(basis)
    part, null, rank = sol
    # a random point of the solution space
    t = list(part)
    for v in null:
        r = rand_q(rng)
        t = [a + r * b for a, b in zip(t, v)]
    out = chi
    for ti, b in zip(t, basis):
        out = add(out, scale(b, ti))
    pts = [out]
    for v in null:   # move along each null direction
        o2 = out
        for vi, b in zip(v, basis):
            o2 = add(o2, scale(b, vi))
        pts.append(o2)
    return pts, rank, len(basis)


def line_data(chi, n):
    J = Jet(chi, n + 1)
    h0, g0 = J.params()
    s = J.s_series(n); m = J.m_series(n + 1); a = J.a_series(n + 1)
    return J, h0, g0, s, m, a


_QE = {}
def qexp_conditions(L):
    if L not in _QE:
        E = QEng(L, h0='sym', g0='sym', s0='sym', verbose=False)
        for w in range(5, L + 1):
            E.solve_stage(w)
        _QE[L] = E
    return _QE[L]


def eval_qexp(L, chi):
    E = qexp_conditions(L)
    J, h0, g0, s, m, a = line_data(chi, L)
    vals = {'h0': h0, 'g0': g0, 's0': s[0], 'zg': 1 / g0}
    for j in range(2, L):
        vals['a%dv' % j] = a[j]; vals['nr%d' % j] = m[j][0]; vals['ni%d' % j] = m[j][1]
    for j in range(1, L - 2):
        vals['s%dv' % j] = s[j]
    args = [F2q(vals.get(nm, Fr(0))) for nm in E.names]
    res = [(st, tofr(f(*args))) for st, lab, f in E.conditions]
    return res


def testB(seed, Lmax):
    rng = random.Random(seed)
    h0 = rand_q(rng)
    chi4 = axis_type_chi(rng, 4, h0)
    pts5, rk5, nv5 = extend(chi4, [5], 5, rng)
    print('B seed=%d h0=%s: stage 5: %d unknowns (degree-5 coefficients), rank %d' % (seed, h0, nv5, rk5))
    ok = True
    chi5 = pts5[0]
    # negative control: a stage-5 jet violating my conditions
    bad = chi4
    for b in odd_basis(5):
        bad = add(bad, scale(b, rand_q(rng)))
    rb = eval_qexp(5, bad)
    mine_bad = exact_stage_func(5)(bad)
    print('   negative control (random degree-5 part): my stage-5 conditions all zero: %s; qexp stage-5 value: %s'
          % (all(v == 0 for v in mine_bad), [str(v) for st, v in rb]))
    for p in pts5:
        r = eval_qexp(5, p)
        ok &= all(v == 0 for st, v in r)
    print('   %d points of my stage-5 set: qexp raw conditions of stage <= 5 (%d) vanish: %s' % (len(pts5), len(r), ok))
    pts6, rk6, nv6 = extend(chi5, [6], 6, rng)
    print('   stage 6: %d unknowns, rank %d' % (nv6, rk6))
    ok6 = True
    for p in pts6:
        r = eval_qexp(6, p)
        ok6 &= all(v == 0 for st, v in r)
    print('   %d points of my stage-6 set: qexp raw conditions of stage <= 6 (%d) vanish: %s' % (len(pts6), len(r), ok6))
    ok &= ok6
    if Lmax >= 7:
        pts7, rk7, nv7 = extend(chi5, [6, 7], 7, rng)
        if pts7 is None:
            print('   stage 6+7 (degree 6, 7 coefficients jointly): inconsistent for this 5-jet')
        else:
            ok7 = True
            for p in pts7:
                r = eval_qexp(7, p)
                ok7 &= all(v == 0 for st, v in r)
            print('   stage 6+7: %d unknowns, rank %d; %d points: qexp raw conditions of stage <= 7 (%d) vanish: %s'
                  % (nv7, rk7, len(pts7), len(r), ok7))
            ok &= ok7
    return ok



def chart_chi5(h0, g0, s1, rng):
    """5-jet from the project's chart with s0 = 0, n2 = 0 and the given s1 (other chart values random); returns
    (chi00, [d_r, d_i]) with chi = chi00 + c_r d_r + c_i d_i affine in the c_5(0) unknowns."""
    E = QEng(5, h0=str(h0), g0=str(g0), s0='0', n2zero=True, verbose=False)
    ser, ls = E.chi_at_stage(5)
    base = {}
    for nm in E.names:
        if nm == 'h0': base[nm] = h0
        elif nm == 'g0': base[nm] = g0
        elif nm in ('s0', 'nr2', 'ni2', 'cr5_0', 'ci5_0'): base[nm] = Fr(0)
        elif nm == 's1v': base[nm] = s1
        elif nm == 'zg': base[nm] = 1 / g0
        else: base[nm] = rand_q(rng)
    def ev(extra):
        v = dict(base); v.update(extra)
        args = [F2q(v[nm]) for nm in E.names]
        out = {}
        for k, p in ser[0].items():
            x = tofr(p(*args))
            if x != 0:
                out[k] = x
        return out
    c00 = ev({}); c10 = ev({'cr5_0': Fr(1)}); c01 = ev({'ci5_0': Fr(1)})
    return c00, [add(c10, c00, -1), add(c01, c00, -1)]


def testC1(seed, line16=False, s1zero=False):
    rng = random.Random(seed)
    h0 = rand_q(rng)
    g0 = -16 * h0 if line16 else rand_q(rng)
    s1 = Fr(0) if s1zero else rand_q(rng)
    while s1 == 0 and not s1zero:
        s1 = rand_q(rng)
    c00, dirs = chart_chi5(h0, g0, s1, rng)
    J = Jet(c00, 2)
    hm, gm = J.params()
    s = J.s_series(1); m = J.m_series(2)
    meaning = (hm == h0 and gm == g0 and s[0] == 0 and s[1] == s1 and m[2] == (0, 0) and J.c(J.u[2]) == 0)
    R, c = affine_map(exact_stage_func(5), c00, dirs, None)
    sol = solve_affine(R, [-x for x in c], 2)
    print('C1 seed=%d (h0, g0) = (%s, %s), 16 h0 + g0 = %s, s1 = %s [my quantities: h0, g0, s0 = 0, s1, n2 = 0, axis-type: %s]:'
          ' my stage-5 conditions solvable for the c_5(0) part: %s'
          % (seed, h0, g0, 16 * h0 + g0, s1, meaning, sol is not None))
    if sol is None:
        return None, (16 * h0 + g0) * s1 != 0 and meaning
    part = sol[0]
    chi5 = add(c00, add(scale(dirs[0], part[0]), scale(dirs[1], part[1])))
    return (chi5, h0, g0), (16 * h0 + g0) * s1 == 0 and meaning


def testC2(seed):
    """s0 = n2 = s1 = 0: stage 6 forces M31's relation 1, stages 6-7 force relations 1 and 2:
    12 (1 + 4 h g - 8 h^2) nr3 - 6 (8 h + g) ni3 - 2 (16 h + g) s2 = 0,  (96 h^2 - 51 h g - 3) nr3 + 12 h ni3 + 8 h s2 = 0"""
    rng = random.Random(seed + 1000)
    res, ok = testC1(seed, s1zero=True)
    chi5, h, g = res
    allok = ok
    for degs, L in (([6], 6), ([6, 7], 7)):
        pts, rk, nv = extend(chi5, degs, L, rng)
        if pts is None:
            print('   extension to stage %d: inconsistent' % L)
            allok = False
            continue
        e1s, e2s, vals = [], [], []
        for p in pts:
            J = Jet(trunc(p, L), 3)
            m = J.m_series(3); s = J.s_series(2)
            nr3, ni3, s2 = m[3][0], m[3][1], s[2]
            e1s.append(12 * (1 + 4 * h * g - 8 * h ** 2) * nr3 - 6 * (8 * h + g) * ni3 - 2 * (16 * h + g) * s2)
            e2s.append((96 * h ** 2 - 51 * h * g - 3) * nr3 + 12 * h * ni3 + 8 * h * s2)
            vals.append((nr3, ni3, s2))
        r1 = all(e == 0 for e in e1s); r2 = all(e == 0 for e in e2s)
        nontriv = len(set(vals)) > 1
        print('   stage %d (unknowns: coefficients of degree %s, %d of them, rank %d), %d points, (nr3, ni3, s2) varies: %s;'
              ' relation 1 holds: %s; relation 2 holds: %s' % (L, degs, nv, rk, len(pts), nontriv, r1, r2))
        if L == 6:
            allok &= r1
            print('      (relation 2 at stage 6 alone: %s, expected not to be forced)' % r2)
        else:
            allok &= r1 and r2
    return allok


if __name__ == '__main__':
    allok = True
    for seed in (21, 22):
        allok &= testB(seed, 6)
    for args in ((31, False, False), (32, False, False), (33, True, False), (34, True, False), (35, False, True)):
        res, ok = testC1(*args)
        allok &= ok
    allok &= testC2(36)
    allok &= testC2(37)
    print('ALL OK' if allok else 'FAILURE (see above)')
