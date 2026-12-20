"""M278. Do the four P4 resultants S_i(c, M) of sinusoid_p4.py have a common zero?  Exact, over Z.

R_ab(c) = Res_M(S_a, S_b).  A common zero (c, M) of all S_i is a common root of every R_ab.  Print the gcd.
"""
import json
import time
import sympy as s
import flint
from flint import fmpz_mpoly_ctx, Ordering

t0 = time.time()
def log(msg):
    print(f'[{time.time() - t0:7.1f}s] {msg}', flush=True)

c, M = s.symbols('c M')
d = json.load(open('swarm/M278/review/rerun/sinusoid_p4.json'))
ctx = fmpz_mpoly_ctx.get(['c', 'M'], Ordering.lex)
S = {}
for key, fac in d.items():
    big = [s.sympify(f) for f, mult in fac if s.sympify(f).has(c) and s.sympify(f).has(M)]
    assert len(big) == 1
    p = s.Poly(big[0], c, M)
    S[key] = ctx.from_dict({tuple(int(e) for e in mon): int(co) for mon, co in p.terms()})
    log(f'{key}: degrees {S[key].degrees()} terms {len(S[key])}')
log(f'python-flint {flint.__version__}; mpoly resultant available: {hasattr(S[key], "resultant")}')
keys = sorted(S, key=lambda k: S[k].degrees())
base = keys[0]
g = None
for other in keys[1:]:
    R = S[base].resultant(S[other], 'M') if hasattr(S[base], 'resultant') else None
    assert R is not None
    log(f'Res_M({base}, {other}): degree in c {R.degrees()[0]}, terms {len(R)}')
    g = R if g is None else g.gcd(R)
    log(f'  running gcd: degree in c {g.degrees()[0]}  :: {str(g)[:300]}')
print('FINAL gcd of the three resultants:', g if len(str(g)) < 2000 else str(g)[:2000])
if g.degrees()[0] > 0:
    fl = g.factor()
    print('factors:', [(str(f)[:200], m) for f, m in fl[1]])
