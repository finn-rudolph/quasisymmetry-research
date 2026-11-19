"""M46: fit the chart data of C2, C4, C6 (fitdata.table(), points (1, g0, s0)) by rational functions of (g0, s0),
lowest bidegrees first, by exact linear algebra; every fit must be unique up to scale and is checked on ALL points
(the system is overdetermined).  Prints the fits (h0 = 1); homogenise with the degrees (S1,S2,N3,I2) = (-1,-3,-2,-1).
These are GUESSES; the proof is the substitution into the symbolic B-tops (persist.py)."""
import itertools
import sympy as sp
from fitdata import table

g, s = sp.symbols('g0 s0')


def fit(vals, maxdeg=4, only_g=False, den=None):
    """vals: {(g0, s0): Fraction} -> sympy rational function or None.  den: a guessed denominator (then the
    numerator is fitted as a polynomial).  Degrees in s0 are kept <= 2 (the data have 4-5 values of s0 per g0)."""
    if den is not None:
        vals = {pt: v * sp.Rational(den.subs({g: sp.Rational(pt[0]), s: sp.Rational(pt[1])})) for pt, v in vals.items()}
    pts = sorted(vals)
    cands = []
    rng = range(maxdeg + 1)
    rs = range(3)
    for a, b, c, d in itertools.product(rng, [0] if only_g else rs, [0] if den is not None else rng,
                                        [0] if (only_g or den is not None) else rs):
        if b + d > 2:
            continue
        cands.append((a + b + c + d, max(a, b, c, d), a, b, c, d))
    for _, _, a, b, c, d in sorted(cands):
        monN = [(i, j) for i in range(a + 1) for j in range(b + 1)]
        monD = [(i, j) for i in range(c + 1) for j in range(d + 1)]
        if len(monN) + len(monD) > len(pts):
            continue
        M = sp.Matrix([[sp.Rational(x) ** i * sp.Rational(y) ** j for i, j in monN] +
                       [-sp.Rational(vals[(x, y)]) * sp.Rational(x) ** i * sp.Rational(y) ** j for i, j in monD]
                       for x, y in pts])
        ns = M.nullspace()
        if len(ns) == 1:
            v = ns[0]
            N = sum(v[k] * g**i * s**j for k, (i, j) in enumerate(monN))
            D = sum(v[len(monN) + k] * g**i * s**j for k, (i, j) in enumerate(monD))
            if D == 0:
                continue
            if N == 0:
                continue
            f = sp.cancel(N / D)
            return sp.factor(f / den) if den is not None else sp.factor(f)
    return None


T = table()
print(len(T), 'points')
out = {}
dens = {('C4', 'S2'): (g - 2)**4, ('C6', 'D'): (48 * s - g - 16)**2 * g, ('C6', 'E'): (48 * s - g - 16)**2 * g,
        ('C6', 'G'): (48 * s - g - 16)**2 * g}
for comp, labels in (('C4', ('S1', 'S2', 'N3', 'I2')), ('C6', ('A', 'c', 'D', 'E', 'G'))):
    for k, lab in enumerate(labels):
        vals = {pt: v[comp][k] for pt, v in T.items() if comp in v}
        f = fit(vals, den=dens.get((comp, lab)))
        out[(comp, lab)] = f
        print(comp, lab, '(%d pts):' % len(vals), f, flush=True)
for lab in ('A', 'c', 'D', 'E', 'Fq', 'G'):
    vals = {}
    for pt, v in T.items():
        if 'C2' in v:
            vals.setdefault((pt[0], 0), v['C2'][lab])
            assert vals[(pt[0], 0)] == v['C2'][lab], 'C2 depends on s0'
    f = fit(vals, maxdeg=6, only_g=True)
    print('C2', lab, '(%d pts):' % len(vals), f, flush=True)
for lab in ('q600', 'q310', 'q401', 'q111', 'q202', 'q003'):
    vals = {}
    for pt, v in T.items():
        if 'C2' in v:
            vals[(pt[0], 0)] = v['C2']['sextic'][lab]
    f = fit(vals, maxdeg=6, only_g=True)
    print('C2 sextic', lab, ':', f, flush=True)
