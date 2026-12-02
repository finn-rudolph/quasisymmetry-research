#!/usr/bin/env python3
"""Second referee of M132: controls of frenet_engine.py.

1. Vacuum identity (M126 Prop. 2.2, which uses only div B = 0 and B = grad chi): B(W) = det(grad F, grad H, B), for an
   arbitrary harmonic chi around a helix: random torsion, random x' = Dx, random quadrupole and random harmonic parts
   of chi_3, chi_4, chi_5 (polynomials in x). Tests Laplace's recursion, the fields and the determinant together.
2. Killing control: random rational helical Killing data (x constant, C = x0^2, h_F = x0^2 + y^2 - 2 w y); all
   constants unknown, solved level by level (free ones set at random). Levels 3, 4, 5 must be consistent.
3. Negative controls at P*: perturbing one datum by 10^-3 must break level 2, 3 or 4.
"""
import json
import random
import sys
import time

from flint import fmpq

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frenet_engine import Engine, Ser, run_levels, solve_level  # noqa: E402,F401

ROOT = __file__.rsplit('/review/', 1)[0]


def log(*a):
    print(*a, flush=True)


def rq(rng, lo=-9, hi=9, den=7):
    return fmpq(rng.randint(lo, hi), rng.randint(1, den))


def markers(E):
    V = E.V
    return {'a': V['da'], 'da': V['dda'], 'dda': V['ddda'], 'b': V['db'], 'db': V['ddb'], 'ddb': V['dddb']}


# ------------------------------------------------------------------------------------------- 1. vacuum identity
def vacuum_identity(seed):
    rng = random.Random(seed)
    E = Engine(minpoly=None, ncap=6)
    V = E.V
    x, y1, y2 = V['x'], V['y1'], V['y2']
    tau = rq(rng)
    Dx = rq(rng) + rq(rng) * x + rq(rng) * x * x
    E.der = {'x': E.const(0) + Dx, 'y1': tau * y2, 'y2': -tau * y1}

    def rpoly():
        return sum((rq(rng) * x**k for k in range(3)), E.Z)

    chi = Ser({2: rpoly() * (y1**2 - y2**2) + rpoly() * 2 * y1 * y2}, 2, 2)
    for n in range(3, 6):
        chi0 = Ser(dict(chi.c), 2, n)
        R = E.get(E.laplace_residual(chi0), n - 2)
        re, im = E.harm(n)
        chi = Ser(dict(chi.c), 2, n)
        chi.c[n] = E.lap_inverse(-R, n) + rpoly() * re + rpoly() * im
    lr = E.laplace_residual(chi)
    lap_ok = all(E.get(lr, k).is_zero() for k in range(lr.p + 1))
    F, G, H, W = E.fields(chi)
    one = Ser({0: E.ONE}, 0, 10**6)
    invh = Ser({k: y1**k for k in range(E.ncap + 1)}, 0, E.ncap)
    chiT = E.mul(E.add(one, E.D(chi)), invh)
    chiN, chiB = E.dy(chi, 'y1'), E.dy(chi, 'y2')

    def comps(f):
        return E.mul(E.D(f), invh), E.dy(f, 'y1'), E.dy(f, 'y2')

    WT, WN, WB = comps(W)
    BW = E.add(E.mul(chiT, WT), E.mul(chiN, WN), E.mul(chiB, WB))
    FT, FN, FB = comps(F)
    HT, HN, HB = comps(H)
    m = E.mul
    det = E.add(m(FT, E.sub(m(HN, chiB), m(HB, chiN))), m(FN, E.sub(m(HT, chiB), m(HB, chiT))),
                m(FB, E.sub(m(HT, chiN), m(HN, chiT))), signs=[1, -1, 1])
    diff = E.sub(BW, det)
    p = diff.p
    ok = all(E.get(diff, k).is_zero() for k in range(p + 1))
    sizes = [len(E.get(BW, k)) for k in range(p + 1)]
    # the identity must fail if Laplace is violated: add a non-harmonic term to chi_4
    bad = Ser(dict(chi.c), 2, 5)
    bad.c[4] = bad.c[4] + x * y1**2 * y2**2
    F2, G2, H2, W2 = E.fields(bad)
    chiT2 = E.mul(E.add(one, E.D(bad)), invh)
    WT2, WN2, WB2 = comps(W2)
    BW2 = E.add(E.mul(chiT2, WT2), E.mul(E.dy(bad, 'y1'), WN2), E.mul(E.dy(bad, 'y2'), WB2))
    FT2, FN2, FB2 = comps(F2)
    HT2, HN2, HB2 = comps(H2)
    cN, cB = E.dy(bad, 'y1'), E.dy(bad, 'y2')
    det2 = E.add(m(FT2, E.sub(m(HN2, cB), m(HB2, cN))), m(FN2, E.sub(m(HT2, cB), m(HB2, chiT2))),
                 m(FB2, E.sub(m(HT2, cN), m(HN2, chiT2))), signs=[1, -1, 1])
    d2 = E.sub(BW2, det2)
    fails = [k for k in range(d2.p + 1) if not E.get(d2, k).is_zero()]
    log(f'  seed {seed}: tau {tau}, Laplace holds through degree {lr.p}: {lap_ok}; B(W) - det(grad F, grad H, B) = 0 '
        f'in degrees 0..{p}: {ok} (terms of B(W) per degree {sizes}); with a non-harmonic term in chi_4 it fails in '
        f'degrees {fails}')
    return lap_ok and ok and bool(fails)


# ------------------------------------------------------------------------------------------- 2. Killing control
def killing(seed):
    rng = random.Random(seed)
    E = Engine(minpoly=None, ncap=6)
    V = E.V
    y1, y2 = V['y1'], V['y2']
    w, y, x0 = rq(rng), rq(rng), rq(rng)
    while y == 0 or y == w:
        y = rq(rng)
    hF = x0 * x0 + y * y - 2 * w * y
    E.der = {'y1': w * y2, 'y2': -w * y1}
    E.der.update(markers(E))
    chi2 = (x0 / 2) * (y1**2 - y2**2) + (y - w) * y1 * y2
    consts = {n: V[n] for n in ('h20', 'h30', 'h40', 'h31', 'h22', 'h13', 'h04', 'l10', 'l01', 'l20', 'l11', 'l02',
                                'l30', 'l21', 'l12', 'l03')}
    consts['h10'] = E.const(hF)
    from flint import fmpq_poly

    def free(k):
        return {j: fmpq_poly([rq(rng)]) for j in range(k)}

    plan = {3: (['h20', 'l10', 'l01'], 'solve', free(3)), 4: (['h30', 'l20', 'l11', 'l02'], 'solve', free(4)),
            5: (['h40', 'l30', 'l21', 'l12', 'l03'], 'solve', free(5))}
    log(f'  seed {seed}: w = {w}, y = {y}, x0 = {x0}, h_F = {hF}')
    out = run_levels(E, chi2, consts, plan, lambda *a: None)
    res = []
    for n in (3, 4, 5):
        if n in out:
            r = out[n]
            res.append((n, r['nW'] + r['nH'], r['rankA'], r['rankAug']))
    log(f'    W_0 = {out["w0"]} (4y = {4 * y}); [H - h]_1 = {out["EH1"]}; '
        + '; '.join(f'level {n}: {ne} equations, rank {a}, augmented {b}' for n, ne, a, b in res))
    return all(a == b for _, _, a, b in res) and len(res) == 3 and out['EH1'].is_zero()


# ------------------------------------------------------------------------------------------- 3. negative controls
def pstar_perturbed(which):
    MINPOLY = [-605052, 0, 7952080297, 0, 378254065877]
    E = Engine(minpoly=MINPOLY, ncap=6)
    V = E.V
    t, x, y1, y2 = V['t'], V['x'], V['y1'], V['y2']
    ep = json.load(open(f'{ROOT}/lane/exact_point.json'))
    sqrtD = (756508131754 * t**2 + 7952080297) * fmpq(1, 1225)

    def val(key):
        a, b = ep['coords'][key][:2]
        return E.red(fmpq(*map(int, a.split('/'))) + fmpq(*map(int, b.split('/'))) * sqrtD)

    from flint import fmpq_poly
    g2, gb = val('gam*gam'), val('gam*bet')
    d = g2.to_dict()
    cs = [fmpq(0)] * 4
    for e, c in d.items():
        cs[e[0]] = c
    beta = E.red(gb * t * E.from_tpoly(E.finv(fmpq_poly(cs))))
    y, w = t, E.red(t - 2 * beta)
    vals = {k: val(k) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')}
    C = E.red(vals['hF'] - y * y + 2 * w * y)
    eps = fmpq(1, 1000)
    if which == 'C':
        C = C + eps
    elif which != 'none':
        vals[which] = vals[which] + eps
    E.der = {'x': C - x * x, 'y1': w * y2, 'y2': -w * y1}
    E.der.update(markers(E))
    chi2 = fmpq(1, 2) * x * (y1**2 - y2**2) + (y - w) * y1 * y2
    consts = {n: V[n] for n in ('h30', 'h40', 'h31', 'h22', 'h13', 'h04', 'l30', 'l21', 'l12', 'l03')}
    consts.update(h10=vals['hF'], h20=vals['hFF'], l10=vals['omF'], l01=E.Z, l20=vals['lFF'], l11=E.Z,
                  l02=vals['lGG'])
    plan = {3: ([], 'solve'), 4: (['h30'], 'solve')}
    out = run_levels(E, chi2, consts, plan, lambda *a: None)
    lev2 = out['EH1'].is_zero() and out['w0'].derivative('x').is_zero()
    first_fail = None if lev2 else 2
    for n in (3, 4):
        if first_fail is None and n in out and out[n]['rankA'] != out[n]['rankAug']:
            first_fail = n
    status = ', '.join(f'level {n}: rank {out[n]["rankA"]}/{out[n]["rankAug"]}' for n in (3, 4) if n in out)
    log(f'  perturb {which:5s} by 1/1000: level 2 holds: {lev2}; {status}; first failing level: {first_fail}')
    return first_fail


if __name__ == '__main__':
    T0 = time.time()
    allok = True
    log('1. vacuum identity B(W) = det(grad F, grad H, B) at random harmonic data (3 seeds)')
    for s in (1, 2, 3):
        allok &= vacuum_identity(s)
    log('2. Killing control (3 seeds): levels 3, 4, 5 consistent')
    for s in (11, 12, 13):
        allok &= killing(s)
    log('3. negative controls at P*: one datum perturbed by 1/1000 (unperturbed first)')
    allok &= pstar_perturbed('none') is None
    for k in ('C', 'hFF', 'omF', 'lFF', 'lGG'):
        allok &= pstar_perturbed(k) is not None
    log(f'ALL CONTROLS AS EXPECTED: {allok}  [{time.time() - T0:.1f} s]')
