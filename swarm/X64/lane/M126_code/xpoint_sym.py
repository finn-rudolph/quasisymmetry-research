"""
The linearised system (Xi) at three sample axisymmetric vacuum fields phi + f with an X-point circle, for ALL mode numbers
(n is a symbol), truncation degree 4 (result.md, Section 7e.2, Remark (vi)).

  f = q1 Re(x+iz)^2 + q2 Im(x+iz)^2 + (higher terms fixed by harmonicity, free harmonic parts as listed below).

After Gaussian elimination with unit pivots there remain 6 linear equations for the 5 unknowns (c0, c1, e1, e2, e3)
(e_d = coefficient of x^d in Z).  The program computes the six 5x5 minors as polynomials in n and shows that for every
integer n with |n| >= 2 at least one of them is not zero (exact evaluation up to a Cauchy bound for the real roots of
one minor).  Together with part (a) of Proposition 7.6 (valid for these f, see result.md) this proves: for |n| >= 2
the system (Xi) has no formal solution except 0.
Run: python3 code/xpoint_sym.py        (about 10 s)
"""
import sys, time, math, itertools
from fractions import Fraction as Fr
import dalg
from dalg import P

dalg.INV_PAIRS[:] = [('n', 'ni')]
I, n, ni = P.var('I'), P.var('n'), P.var('ni')
D = 4
c = lambda x: P.const(Fr(x))


def harm(d, re=True):
    out = {}
    for k in range(0 if re else 1, d + 1, 2):
        out[(d - k, k)] = c(math.comb(d, k) * (1 if (k // 2) % 2 == 0 else -1))
    return out


def next_part(prev, d):
    rhs = {}
    for (i, j), v in prev.items():
        if i >= 2: rhs[(i - 1, j)] = rhs.get((i - 1, j), P()) - v * (i * (i - 1))
        if j >= 2: rhs[(i + 1, j - 2)] = rhs.get((i + 1, j - 2), P()) - v * (j * (j - 1))
        if i >= 1: rhs[(i - 1, j)] = rhs.get((i - 1, j), P()) - v * i
    part = {}
    for b in range(2, d + 1):
        a = d - b
        r = rhs.get((a, b - 2), P())
        part[(a, b)] = (r - part.get((a + 2, b - 2), P()) * ((a + 2) * (a + 1))) / (b * (b - 1))
    return {k: v for k, v in part.items() if not v.is_zero()}


def addp(*ps):
    out = {}
    for a in ps:
        for k, v in a.items():
            out[k] = out.get(k, P()) + v
    return {k: v for k, v in out.items() if not v.is_zero()}


sc = lambda k, p: {m: (k if isinstance(k, P) else c(k)) * v for m, v in p.items()}


def polymul(a, b, Dm):
    out = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i + j + k + l <= Dm:
                key = (i + k, j + l)
                out[key] = out.get(key, P()) + u * v
    return {k: v for k, v in out.items() if not v.is_zero()}


dx = lambda p: {(i - 1, j): v * i for (i, j), v in p.items() if i >= 1}
dz = lambda p: {(i, j - 1): v * j for (i, j), v in p.items() if j >= 1}


def unit_inverse(p):
    if len(p.d) != 1: return None
    (mono, coef), = p.d.items()
    out = P.const(1 / coef)
    for v, e in mono:
        if v == 'I': out = out * (c(-1) * I) ** e
        elif v == 'n': out = out * ni ** e
        elif v == 'ni': out = out * n ** e
        else: return None
    return out


def det(Mx):
    k = len(Mx)
    if k == 1:
        return Mx[0][0]
    tot = P()
    for j in range(k):
        if Mx[0][j].is_zero():
            continue
        minor = [row[:j] + row[j + 1:] for row in Mx[1:]]
        term = Mx[0][j] * det(minor)
        tot = tot + term if j % 2 == 0 else tot - term
    return tot


def to_poly_in_n(p):
    """p in Q[I, n, ni] -> (shift, dict power -> complex-rational coefficient (re, im)) for n^shift * p"""
    shift = max([dict(m).get('ni', 0) for m in p.d] + [0])
    q = p * n ** shift
    assert 'ni' not in q.vars()
    co = {}
    for mono, cf in q.d.items():
        dd = dict(mono); k = dd.get('n', 0); im = dd.get('I', 0)
        re_, im_ = co.get(k, (Fr(0), Fr(0)))
        co[k] = (re_ + cf, im_) if im == 0 else (re_, im_ + cf)
    return shift, co


def analyse(title, q1, q2, cub, qua):
    t0 = time.time()
    f2 = addp(sc(q1, harm(2, True)), sc(q2, harm(2, False)))
    f3 = addp(next_part(f2, 3), sc(cub[0], harm(3, True)), sc(cub[1], harm(3, False)))
    f4 = addp(next_part(f3, 4), sc(qua[0], harm(4, True)), sc(qua[1], harm(4, False)))
    f = addp(f2, f3, f4)
    fx, fz = dx(f), dz(f)
    R = {(0, 0): c(1), (1, 0): c(1)}
    R2 = polymul(R, R, 2); R3 = polymul(R2, R, 3)
    monos = [(i, d - i) for d in range(D + 1) for i in range(d + 1)]
    cols = [(comp, mo) for comp in range(3) for mo in monos]
    cidx = {k: i for i, k in enumerate(cols)}
    eqs = [(e, mo) for e in range(4) for mo in monos if mo[0] + mo[1] <= D - 1]
    eidx = {k: r for r, k in enumerate(eqs)}
    rows = [dict() for _ in eqs]
    inn = I * n; Dm = D - 1

    def add(e, coef, comp, deriv):
        for mo in monos:
            i, j = mo
            if deriv == 'x':
                if i < 1: continue
                base = {(i - 1, j): c(i)}
            elif deriv == 'z':
                if j < 1: continue
                base = {(i, j - 1): c(j)}
            else:
                base = {(i, j): c(1)}
            pr = polymul(coef, base, Dm)
            col = cidx[(comp, mo)]
            for mm, v in pr.items():
                r = rows[eidx[(e, mm)]]
                r[col] = r.get(col, P()) + v
    A_, P_, Z_ = 0, 1, 2
    add(0, polymul(R3, fx, Dm), P_, 'x'); add(0, polymul(R3, fz, Dm), P_, 'z'); add(0, sc(c(2) * inn, R), P_, '')
    add(0, {(0, 0): c(2)}, A_, ''); add(0, sc(inn, polymul(R, fx, Dm)), A_, ''); add(0, sc(inn, polymul(R, fz, Dm)), Z_, '')
    add(1, sc(c(2), polymul(R2, fx, Dm)), A_, 'x'); add(1, polymul(R2, fz, Dm), A_, 'z'); add(1, {(0, 0): inn}, A_, '')
    add(1, R2, P_, 'x'); add(1, polymul(R2, fz, Dm), Z_, 'x')
    add(2, polymul(R2, fx, Dm), Z_, 'x'); add(2, sc(c(2), polymul(R2, fz, Dm)), Z_, 'z'); add(2, {(0, 0): inn}, Z_, '')
    add(2, R2, P_, 'z'); add(2, polymul(R2, fx, Dm), A_, 'z')
    add(3, {(0, 0): c(1)}, A_, ''); add(3, R, A_, 'x'); add(3, sc(inn, R), P_, ''); add(3, R, Z_, 'z')
    rows = [{k: v for k, v in r.items() if not v.is_zero()} for r in rows]
    keep = [cidx[(P_, (0, 0))], cidx[(P_, (0, 1))], cidx[(Z_, (1, 0))], cidx[(Z_, (2, 0))], cidx[(Z_, (3, 0))]]
    used_rows = set()
    while True:
        best = None
        for r, row in enumerate(rows):
            if r in used_rows: continue
            for col, v in row.items():
                if col in keep: continue
                inv = unit_inverse(v)
                if inv is not None and (best is None or len(row) < best[0]):
                    best = (len(row), r, col, inv)
        if best is None: break
        _, r, col, inv = best
        prow = {k: v * inv for k, v in rows[r].items()}
        rows[r] = prow; used_rows.add(r)
        for r2, row2 in enumerate(rows):
            if r2 == r or col not in row2: continue
            fct = row2[col]; new = dict(row2)
            for k, v in prow.items():
                w = new.get(k, P()) - fct * v
                if w.is_zero(): new.pop(k, None)
                else: new[k] = w
            rows[r2] = new
    left = [row for r, row in enumerate(rows) if r not in used_rows and row]
    assert all(set(row) <= set(keep) for row in left) and len(left) == 6, (len(left),)
    # every coefficient of degree <= 1 of (A, P, Z) is a kept unknown or a pivot whose row involves only kept unknowns
    for comp in range(3):
        for mo in monos:
            if mo[0] + mo[1] <= 1 and cidx[(comp, mo)] not in keep:
                col = cidx[(comp, mo)]
                assert any(col in rows[r] and (rows[r][col] - c(1)).is_zero() and all(k == col or k in keep for k in rows[r])
                           for r in used_rows), (comp, mo)
    M = [[row.get(k, P()) for k in keep] for row in left]
    minors = []
    for drop in range(6):
        sub = [M[i] for i in range(6) if i != drop]
        minors.append(to_poly_in_n(det(sub)))
    # choose a minor that is not identically zero, with the smallest Cauchy bound
    def ev(co, nv):
        re_ = sum(v[0] * Fr(nv) ** k for k, v in co.items()); im_ = sum(v[1] * Fr(nv) ** k for k, v in co.items())
        return re_, im_
    best = None
    for idx_, (shift, co) in enumerate(minors):
        co = {k: v for k, v in co.items() if v != (Fr(0), Fr(0))}
        if not co: continue
        dmax = max(co)
        lead = co[dmax]
        l2 = lead[0] ** 2 + lead[1] ** 2
        bound = 1 + max([math.sqrt(float((v[0] ** 2 + v[1] ** 2) / l2)) for k, v in co.items() if k != dmax] + [0.0])
        if best is None or bound < best[0]:
            best = (bound, idx_, dmax)
    bound, idx0, dmax = best
    nb = int(bound) + 2
    bad = []
    for nv in list(range(2, nb + 1)) + list(range(-nb, -1)):
        if all(ev(co, nv) == (Fr(0), Fr(0)) for (shift, co) in minors):
            bad.append(nv)
    print("%s:\n   6 equations, 5 unknowns; minors: degrees in n %s; Cauchy bound %d (minor %d);"
          " integers 2 <= |n| <= %d at which all six minors vanish: %s   [%.1fs]" % (
              title, [max(co) - sh if co else None for sh, co in minors], nb, idx0 + 1, nb, bad, time.time() - t0), flush=True)
    assert not bad
    # n = +-1: rank must drop by 2 (rigid motions)
    for nv in (1, -1):
        assert all(ev(co, nv) == (Fr(0), Fr(0)) for (shift, co) in minors)


if __name__ == '__main__':
    analyse("X-point with Q real (q2 = 0; W = 0 on the circle), q1 = 1/5", Fr(1, 5), Fr(0), (0, 0), (0, 0))
    analyse("up-down symmetric X-point (q1 = 0), q2 = 1/5", Fr(0), Fr(1, 5), (0, 0), (0, 0))
    analyse("generic X-point: q1 = 1/7, q2 = 1/5, cubic (1/3, -1/4), quartic (1/2, 1/6)", Fr(1, 7), Fr(1, 5), (Fr(1, 3), Fr(-1, 4)), (Fr(1, 2), Fr(1, 6)))
    print("ALL CHECKS PASSED")
