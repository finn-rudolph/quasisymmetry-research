# Last updated 2026-11-23 10:09 by the referee of M76 (Claude Opus 5.5)
"""Referee check of Theorem B's step (c) input (theorem.md Sec. 5): the irreducible factors common to the final-row
factor sets of chart2_elim.py's eight orders, recomputed by a GCD test instead of string equality: phi (from order
s0) counts as common iff for every other order some recorded psi has a non-constant gcd with phi (over Z[r, z]).
Factor strings are parsed with sympy (own parser, not FLINT's printer round trip).
usage: chart_common_gcd.py json [json ...]   (the JSON files of chart2_elim.py)"""
import sys, json
import sympy
from flint import fmpz_mpoly_ctx, Ordering
R = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex)
r, z = sympy.symbols('r z')
cache = {}
def P(s):
    if s not in cache:
        p = sympy.Poly(sympy.sympify(s.replace('^', '**'), locals={'r': r, 'z': z}), r, z)
        cache[s] = R.from_dict({m: int(c) for m, c in p.terms()})
    return cache[s]
runs = [x for fn in sys.argv[1:] for x in json.load(open(fn))['runs']]
for t in sorted(set(x['target'] for x in runs)):
    rs = sorted((x for x in runs if x['target'] == t), key=lambda x: x['seed'])
    assert all(x['last_row_e_u'] for x in rs)
    sets = [list(x['factors']) for x in rs]
    common = []
    for f in sets[0]:
        if all(any(not P(f).gcd(P(g)).is_constant() for g in S) for S in sets[1:]):
            common.append(f)
    print('%s: %d orders (seeds %s); factors of seed %d with a non-constant gcd against a factor of every other order: %s'
          % (t, len(rs), [x['seed'] for x in rs], rs[0]['seed'], common), flush=True)
