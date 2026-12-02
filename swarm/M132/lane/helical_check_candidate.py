"""M132: the candidate (exact_point.json) satisfies the helical system (helical_system.json)?
EXACT over L = Q(sqrt D, i)(gam) (exact_check.L arithmetic), both conjugates sqrt(D) -> +-sqrt(D).
Unknowns: w = gam - 2 bet, y = gam, constants. Also prints C = hF - y^2 + 2 w y (= KC1) and j(0)."""
import json, sys
from pathlib import Path
from fractions import Fraction
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.argv = [sys.argv[0], '0', '0']
import exact_check as E
from flint import fmpq_mpoly_ctx, fmpq, fmpq_poly
S = json.loads((HERE / 'helical_system.json').read_text())
VARS = ('x',) + tuple(S['vars'])
R = fmpq_mpoly_ctx.get(VARS, 'lex')


def parse(s):
    return R.from_dict(eval_poly(s))


def eval_poly(s):
    # use sympy only for parsing into a dict
    import sympy as sp
    syms = sp.symbols(VARS)
    P = sp.Poly(sp.sympify(s.replace('^', '**'), locals=dict(zip(VARS, syms))), *syms)
    return {m: fmpq(int(c.p), int(c.q)) for m, c in zip(P.monoms(), P.coeffs())}


def ev(polyd, vals):
    tot = E.L(E.ZERO)
    cache = {}
    for m, c in polyd.items():
        t = E.L(E.ONE)
        for k, e in enumerate(m):
            for _ in range(e):
                t = t * vals[k]
        tot = tot + t * c
    return tot


for emb in (1, -1):
    G = E.Fval('gam*gam', emb) % E.m
    E.L.G = G
    s = E.L(E.ZERO, E.ONE)
    gb = E.L(E.Fval('gam*bet', emb) % E.m)
    bet = gb * s * E.L(G).inv()
    w = s - bet * fmpq(2)
    vals = [E.L(E.ZERO), w, s] + [E.L(E.Fval(k, emb) % E.m) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
    allz = True
    for name, eqs in S['eqs'].items():
        z = [ev(eval_poly(e), vals).iszero() for e in eqs]
        print('emb %+d %s: %d equations, all exactly zero: %s' % (emb, name, len(z), all(z)), flush=True)
        allz &= all(z)
    Cv = vals[3] - s * s + w * s * fmpq(2)
    print('emb %+d: C = KC1 zero? %s ; all helical equations exactly zero: %s' % (emb, Cv.iszero(), allz))

# rho = q1(0) and J(0) = j(0) = 0 at the candidate (exact)
for emb in (1, -1):
    G = E.Fval('gam*gam', emb) % E.m
    E.L.G = G
    s = E.L(E.ZERO, E.ONE)
    gbv = E.L(E.Fval('gam*bet', emb) % E.m)
    bet = gbv * s * E.L(G).inv()
    w = s - bet * fmpq(2)
    hFv = E.L(E.Fval('hF', emb) % E.m)
    Cv = hFv - s * s + w * s * fmpq(2)
    q10 = (w * w) - w * s + Cv * fmpq(1, 2)
    rho = E.L(E.Fval('rho', emb) % E.m)
    vals = [E.L(E.ZERO), w, s] + [E.L(E.Fval(k, emb) % E.m) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
    jz = [ev(eval_poly(sj), vals).iszero() for sj in S['j_num']]
    print('emb %+d: rho == q1(0) exactly: %s ; j(0) numerator (re, im parts) zero: %s' % (emb, (q10 - rho).iszero(), jz))
