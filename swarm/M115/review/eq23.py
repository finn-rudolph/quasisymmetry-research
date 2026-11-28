# Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)
"""M115 check A: PROOF.md's equations (2) and (3), re-derived from STATEMENT.md's definitions with M113's stmt.py
(written from the statement alone; no code of the experiment is used here).

The generic jet: chi = z + h x y + x z + (harmonic, sigma-odd parts of degrees 3..L, free in their z-exponent <= 1
coefficients), u = (h y + z, t x, 1 - x) + (sigma-parity monomials of degrees 2..L-1, all free), t = 2 s - h.
Levels <= 1 are the statement's explicit normal form (4.3; forced by (N1)-(N4) and the equations: M113 checks C, C2).
I = all stage-L coefficients of STATEMENT.md 4.2 (stmt.stage_residuals) + (g - g_1(jet)) (stmt.parameters) + W(0)
((N4), stmt.normal_form; (N1)-(N3) hold identically).
Constant-pivot linear substitutions (flint), then Singular std over Q in dp on what is left; reduce the targets:
  T2 = g - (-2 c2 + 8 (h - s) d2 + 4 a2 - 16 s^2 h + 20 s h^2 - 4 h^3 - 4 h)                     (PROOF (2))
  T3 = 8 h c2 - 32 d2^2 + (32 h^2 - 96 s h - 4) d2 - 64 s^2 h^2 + 48 s h^3 - 8 s h - 2 s g     (PROOF (3))
with a2 = [x^2 y] chi, c2 = [x y] u_x, d2 = [x^2] u_z.  Expected: T2 in I at L = 4 and 5; T3 in I at L = 5, not at
L = 4; a perturbed T3 (coefficient -32 -> -31) not in I (control).  Also (N1)-(N4) vanish identically and
s = (d_y u_x + d_x u_y)(0)/2 identically.
usage: swarm/sw run M115 swarm/M115/review/eq23.py
"""
import os, sys
from fractions import Fraction
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M113'))
from flint import fmpq_mpoly_ctx, fmpq
import stmt
from qslib import singular


def build(L):
    names, chi_free, u_free = [], {}, [{}, {}, {}]
    for d in range(3, L + 1):                        # chi: degree d, z-exponent <= 1, sigma-odd (b + c odd)
        for c in (0, 1):
            for b in range(0, d - c + 1):
                a = d - b - c
                if (b + c) % 2 == 1:
                    chi_free[(a, b, c)] = 'k%d%d%d' % (a, b, c); names.append(chi_free[(a, b, c)])
    for d in range(2, L):                            # u: degree d; u_x sigma-odd, u_y, u_z sigma-even
        for comp in range(3):
            for b in range(d + 1):
                for c in range(d - b + 1):
                    a = d - b - c
                    if ((b + c) % 2 == 1) == (comp == 0):
                        u_free[comp][(a, b, c)] = 'u%s%d%d%d' % ('xyz'[comp], a, b, c)
                        names.append(u_free[comp][(a, b, c)])
    names += ['g', 'h', 's']
    ctx = fmpq_mpoly_ctx.get(tuple(names), ordering='degrevlex')
    G = dict(zip(names, ctx.gens()))

    class K:
        zero = ctx.constant(0); one = ctx.constant(1)
        c = staticmethod(lambda q: ctx.constant(fmpq(q.numerator, q.denominator)))
        iszero = staticmethod(lambda v: v == 0)

    h, s, g = G['h'], G['s'], G['g']
    t = 2 * s - h
    chi = {(0, 0, 1): K.one, (1, 1, 0): h, (1, 0, 1): K.one}
    for d in range(3, L + 1):
        part = stmt.harmonic_extension({m: G[n] for m, n in chi_free.items() if sum(m) == d}, K)
        chi = stmt.add(chi, part)
    u = [{(0, 1, 0): h, (0, 0, 1): K.one}, {(1, 0, 0): t}, {(0, 0, 0): K.one, (1, 0, 0): -K.one}]
    for comp in range(3):
        for m, n in u_free[comp].items():
            u[comp][m] = G[n]
    assert not stmt.check_spaces(chi, u, L, K), stmt.check_spaces(chi, u, L, K)
    nf = stmt.normal_form(chi, u, K)           # (N1)-(N3) hold identically; W(0) is a polynomial (4.3: equivalent to
    assert all(v == 0 for k, v in nf.items() if not k.startswith('N4')), nf     # d_y u_x(0) = h modulo the equations)
    hh, ss, g1 = stmt.parameters(chi, u, K)
    assert hh == h and ss == s
    res = [v for v in stmt.stage_residuals(chi, u, L, K).values() if v != 0]
    eqs = res + [g - g1] + [nf['N4 W(0)']]
    a2, c2, d2 = G['k210'], G['ux110'], G['uz200']
    T2 = g - (-2 * c2 + 8 * (h - s) * d2 + 4 * a2 - 16 * s**2 * h + 20 * s * h**2 - 4 * h**3 - 4 * h)
    T3 = 8 * h * c2 - 32 * d2**2 + (32 * h**2 - 96 * s * h - 4) * d2 - 64 * s**2 * h**2 + 48 * s * h**3 - 8 * s * h - 2 * s * g
    T3bad = T3 + d2**2
    return names, eqs, {'T2': T2, 'T3': T3, 'T3_perturbed': T3bad}, len(res)


def pivot_eliminate(eqs, ctx, names, protected):
    """Solve equations c x + r = 0 (c a nonzero rational, x unprotected, r free of x) for x and substitute, until no
    such equation is left.  Each step is an isomorphism of quotient rings, so membership of a polynomial in the
    protected variables is unchanged."""
    gens = list(ctx.gens()); eqs = [e for e in eqs if e != 0]; nsub = 0
    while True:
        hit = None
        for i, e in enumerate(eqs):
            for v, d in enumerate(e.degrees()):
                if d == 1 and names[v] not in protected:
                    c = e.derivative(v)
                    if c != 0 and c.total_degree() == 0:
                        hit = (i, v, c); break
            if hit:
                break
        if not hit:
            return eqs, nsub
        i, v, c = hit
        sub = list(gens); sub[v] = gens[v] - eqs[i] / c.leading_coefficient()
        eqs = [e.compose(*sub) for j, e in enumerate(eqs) if j != i]
        eqs = [e for e in eqs if e != 0]; nsub += 1


ok = True
for L, expect in ((4, {'T2': 1, 'T3': 0, 'T3_perturbed': 0}), (5, {'T2': 1, 'T3': 1, 'T3_perturbed': 0})):
    names, eqs, targets, nres = build(L)
    ctx = eqs[0].context()
    red, nsub = pivot_eliminate(eqs, ctx, names, {'k210', 'ux110', 'uz200', 'g', 'h', 's'})
    used = [n for j, n in enumerate(names) if any(e.degrees()[j] for e in red) or n in ('k210', 'ux110', 'uz200', 'g', 'h', 's')]
    script = [singular.ring(0, names), 'option(redSB);', singular.ideal(red, char=0), 'ideal B = std(I);']
    for k, T in targets.items():
        script.append('poly %s = %s;' % (k, singular.poly(T, char=0)))
        script.append(singular.emit(k, 'reduce(%s, B) == 0' % k))
    ans = singular.run('\n'.join(script), timeout=600, cores='0-3', max_rss_gb=2.5)
    if not ans.ok:
        print('L = %d: Singular run not ok: %s' % (L, ans.reason)); sys.exit(3)
    got = {k: int(ans.values[k]) for k in targets}
    print('L = %d: %d unknowns + g, h, s; %d stage-%d coefficient equations + (g - g_1) + W(0); %d constant-pivot '
          'substitutions leave %d equations in %s; Singular std over Q: %s; in I: %s; expected %s'
          % (L, len(names) - 3, nres, L, nsub, len(red), used, ans.summary(), got, expect))
    ok &= (got == expect)
print('RESULT: (2) holds on stage-4 jets, (3) on stage-5 jets (not on stage-4 jets), controls as expected:', ok)
sys.exit(0 if ok else 3)
