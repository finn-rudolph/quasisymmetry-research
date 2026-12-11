"""Referee's independent face computation on every leaf of the lane's sign trees.

Uses: the rows rebuilt by rows_indep.py (checked equal to the lane tables, re-checked here), my own
group tables (boundary coefficients), my own exact Fourier-Motzkin decision procedure for linear
(strict / non-strict) systems in (m, b, q).  From the certificates only the split forms (the tree) are
read; the hulls, comparison weights, top sets and faces of the certificates are not used, except that
the lane's face strings are compared with mine at the end.

For every leaf: the cell = initial domain of the mode + the path constraints.
 - empty leaf: my FM shows the cell infeasible.
 - other leaf, for every row the lane uses there: a random point of the cell gives a candidate maximum;
   FM proves that every group either ties identically on the cell or is strictly lower on the whole cell.
   The face is the sum of the tied boundary coefficients, restricted to the cell's affine hull.
Output: review/faces.json (my faces per leaf, with the cell and the facts used later) and a log.
"""
import json, random, sys, time
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp
from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rows_indep import build, decode_lane, ALPH, K, G, NJ
from tables import CONSTS

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
V = ['m', 'b', 'q']
m, b, q, X, L, P = sp.symbols('m b q X L P')
CS = sp.symbols(CONSTS)
SYM = dict(zip(CONSTS, CS))
SYM.update(m=m, b=b, q=q, X=X, L=L, P=P)

# ---------- linear arithmetic: a constraint is (coeffs over V, constant, rel) meaning c.v + k rel 0 ----------

def lin(expr):
    e = sp.expand(sp.sympify(expr, locals=SYM))
    co = tuple(Fr(str(e.coeff(s))) for s in (m, b, q))
    k = Fr(str(e.subs({m: 0, b: 0, q: 0})))
    assert sp.expand(sum(sp.Rational(c.numerator, c.denominator) * s for c, s in zip(co, (m, b, q)))
                     + sp.Rational(k.numerator, k.denominator) - e) == 0, expr
    return co, k


def solve_eqs(cons):
    """Eliminate equalities.  Returns (substitution list [(var index, coeffs, const)], remaining ineqs) or None."""
    cons = list(cons)
    subs = []
    while True:
        eq = next((c for c in cons if c[2] == '='), None)
        if eq is None:
            return subs, cons
        cons.remove(eq)
        co, k, _ = eq
        piv = next((i for i in range(3) if co[i] != 0), None)
        if piv is None:
            if k != 0:
                return None
            continue
        # v_piv = -(sum_{i != piv} co_i v_i + k)/co_piv
        sc = [-c / co[piv] for c in co]; sc[piv] = Fr(0); sk = -k / co[piv]
        subs.append((piv, tuple(sc), sk))
        new = []
        for c2, k2, r2 in cons:
            a = c2[piv]
            nc = tuple((c2[i] + a * sc[i]) if i != piv else Fr(0) for i in range(3))
            new.append((nc, k2 + a * sk, r2))
        cons = new


def fm_project(cons, var):
    pos, neg, rest = [], [], []
    for c in cons:
        a = c[0][var]
        (pos if a > 0 else neg if a < 0 else rest).append(c)
    out = list(rest)
    for c1, k1, r1 in pos:
        for c2, k2, r2 in neg:
            a1, a2 = c1[var], -c2[var]
            nc = tuple(a2 * x + a1 * y for x, y in zip(c1, c2))
            out.append((nc, a2 * k1 + a1 * k2, '>' if '>' in (r1, r2) else '>='))
    return out


def feasible(cons):
    r = solve_eqs(cons)
    if r is None:
        return False
    _, ineq = r
    for var in range(3):
        ineq = fm_project(ineq, var)
    for co, k, rel in ineq:
        assert not any(co)
        if (rel == '>' and not k > 0) or (rel == '>=' and not k >= 0):
            return False
    return True


def point(cons, rng):
    """A random rational point of the (feasible) system, by FM back substitution."""
    r = solve_eqs(cons)
    subs, ineq = r
    systems = [ineq]
    for var in range(3):
        systems.append(fm_project(systems[-1], var))
    val = [None, None, None]
    for var in (2, 1, 0):
        lo, lo_s, hi, hi_s = None, False, None, False
        for co, k, rel in systems[var]:
            a = co[var]
            rest = k + sum(co[i] * val[i] for i in range(3) if i != var and co[i] != 0)
            if a == 0:
                continue
            bound = -rest / a
            strict = rel == '>'
            if a > 0:
                if lo is None or bound > lo or (bound == lo and strict):
                    lo, lo_s = bound, strict
            else:
                if hi is None or bound < hi or (bound == hi and strict):
                    hi, hi_s = bound, strict
        if lo is None and hi is None:
            v = Fr(rng.randint(-50, 50), rng.randint(1, 7))
        elif hi is None:
            v = lo + Fr(rng.randint(1, 50), rng.randint(1, 7))
        elif lo is None:
            v = hi - Fr(rng.randint(1, 50), rng.randint(1, 7))
        else:
            if lo == hi:
                assert not lo_s and not hi_s
                v = lo
            else:
                assert lo < hi
                w = Fr(rng.randint(1, 999), 1000)
                v = lo + w * (hi - lo)
        val[var] = v
    for piv, sc, sk in reversed(subs):
        val[piv] = sk + sum(sc[i] * val[i] for i in range(3) if i != piv and val[i] is not None)
    for co, k, rel in cons:
        s = sum(c * x for c, x in zip(co, val)) + k
        assert (s > 0) if rel == '>' else (s >= 0) if rel == '>=' else (s == 0)
    return val

# ---------- groups ----------

def group_table(poly):
    names = ALPH
    out = {}
    for e, cf in poly.terms():
        deg = dict(zip(names, map(int, e)))
        i = deg['x'] + deg['x1']
        j = sum(deg['l%d' % s] for s in range(NJ + 1))
        k = sum(deg['p%d' % s] for s in range(NJ + 1))
        key = (i, j, k, -2 * deg['t'])
        c = sp.Rational(int(cf.p), int(cf.q)) * X ** i * (-m) ** deg['x1'] * L ** j * P ** k
        for s in range(NJ + 1):
            c *= (-b) ** (s * deg['l%d' % s]) * (-q) ** (s * deg['p%d' % s])
        for n in CONSTS:
            c *= SYM[n] ** deg[n]
        out.setdefault(key, []).append(c)
    return {k: sp.expand(sp.Add(*v)) for k, v in out.items()}


def affine(key):
    return (Fr(key[0]), Fr(key[1]), Fr(key[2])), Fr(key[3])

# ---------- modes ----------

INITIAL = {
    'regular': ['m = 0', 'b = 0', 'q >= 0'],
    'iiSpin': ['m = 0', 'b - 1 = 0', 'q + 1 >= 0', '-q > 0'],
    'iiX': ['q = 0', 'b - 1 = 0', 'm + 1 >= 0', '-m > 0'],
    'fast': ['m > 0', 'b - m > 0', 'q >= 0'],
    'polar': ['m > 0', 'b - m = 0', 'q >= 0'],
    'C': ['m - 1 > 0', 'b - m = 0', 'm - q > 0'],
    'D': ['m - 1 > 0', 'b - m = 0', 'm - q > 0'],
}


def parse(s):
    for rel in ('>=', '>', '='):
        if rel in s:
            lhs, rhs = s.split(rel)
            co, k = lin(lhs)
            assert rhs.strip() == '0'
            return co, k, rel
    raise ValueError(s)


def form(v):
    return '%s*m + %s*b + %s*q + %s' % tuple(v)


def hull_sub(cons):
    """Sympy substitution expressing eliminated exponents by the free ones (equalities only)."""
    r = solve_eqs(cons)
    subs, _ = r
    rules = {}
    syms = (m, b, q)
    for piv, sc, sk in reversed(subs):
        e = sp.Rational(sk.numerator, sk.denominator) + sum(
            sp.Rational(c.numerator, c.denominator) * syms[i] for i, c in enumerate(sc) if c != 0)
        rules[syms[piv]] = sp.expand(e.xreplace(rules))
    # make the rules fully reduced
    for _ in range(3):
        rules = {k: sp.expand(v.xreplace(rules)) for k, v in rules.items()}
    return rules


def leaves(node, path):
    if 'split' in node:
        f = node['split']
        expr = '%d*m + %d*b + %d*q + %d' % tuple(f)
        for rel, ch in zip(('<', '=', '>'), node['children']):
            if rel == '<':
                c = '-(%s) > 0' % expr
            elif rel == '=':
                c = '%s = 0' % expr
            else:
                c = '%s > 0' % expr
            yield from leaves(ch, path + [c])
        return
    yield node, path


def main():
    t0 = time.time()
    rng = random.Random(7)
    rows = {}
    for chart in 'ZCD':
        mine, (c, d) = build(chart)
        lane = decode_lane(chart)
        for name, (N, (Kc, Kd, Kt)) in mine.items():
            assert lane[name] * c ** Kc * d ** Kd * G['t'] ** Kt == N
        rows[chart] = {name: group_table(p) for name, p in lane.items()}
    print('groups', {ch: {n: len(g) for n, g in r.items()} for ch, r in rows.items()}, flush=True)
    out = {}
    nfm = 0
    for mode in ['regular', 'iiX', 'iiSpin', 'fast', 'C', 'D', 'polar']:
        cert = json.loads((LANE / f'cert_{mode}.json').read_text())
        chart = mode if mode in 'CD' else 'Z'
        print(mode, flush=True)
        for node, path in leaves(cert['tree'], []):
            cons = [parse(s) for s in INITIAL[mode] + path]
            label = node.get('label', 'EMPTY')
            if 'empty' in node:
                assert not feasible(cons), (mode, path)
                nfm += 1
                print('  EMPTY verified infeasible:', ' & '.join(path))
                continue
            assert feasible(cons)
            rules = hull_sub(cons)
            rec = {'mode': mode, 'label': label, 'kind': node['kind'], 'cell': INITIAL[mode] + path,
                   'hull': {str(k): str(v) for k, v in rules.items()}, 'faces': {}, 'lane_faces_equal': {}}
            for rname in node['faces']:
                gt = rows[chart][rname]
                pt = point(cons, rng)
                val = {k: sum(a * x for a, x in zip(affine(k)[0], pt)) + affine(k)[1] for k in gt}
                top = max(val.values())
                cand = [k for k in gt if val[k] == top]
                ref = cand[0]
                rc, rk = affine(ref)
                tied = []
                for k in gt:
                    kc, kk = affine(k)
                    diff = (tuple(x - y for x, y in zip(kc, rc)), kk - rk)    # g_k - g_ref
                    neg = (tuple(-x for x in diff[0]), -diff[1])
                    if k in cand:
                        up = feasible(cons + [(diff[0], diff[1], '>')])
                        dn = feasible(cons + [(neg[0], neg[1], '>')])
                        nfm += 2
                        assert not up, (mode, label, rname, 'candidate above ref somewhere')
                        assert not dn, (mode, label, rname, 'face not constant on the cell', k, ref)
                        tied.append(k)
                    else:
                        nfm += 1
                        assert not feasible(cons + [(diff[0], diff[1], '>=')]), \
                            (mode, label, rname, 'group not strictly below', k)
                face = sp.expand(sp.Add(*[gt[k] for k in tied]).xreplace(rules))
                lane_face = sp.expand(sp.sympify(node['faces'][rname]['face'].replace('^', '**'),
                                                 locals=SYM).xreplace(rules))
                same = sp.expand(face - lane_face) == 0
                rec['faces'][rname] = str(face)
                rec['lane_faces_equal'][rname] = same
                rec.setdefault('top', {})[rname] = sorted(tied)
                lane_top = sorted(tuple(t) for t in node['faces'][rname]['top'])
                rec.setdefault('lane_top_equal', {})[rname] = (sorted(tied) == lane_top)
            print('  %-28s %-9s faces %s  equal-to-lane %s  top-equal %s' % (
                label, node['kind'], ''.join(rec['faces']), all(rec['lane_faces_equal'].values()),
                all(rec['lane_top_equal'].values())), flush=True)
            out.setdefault(mode, []).append(rec)
    (HERE / 'faces.json').write_text(json.dumps(out, indent=1) + '\n')
    print('FM decisions', nfm, 'time %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
