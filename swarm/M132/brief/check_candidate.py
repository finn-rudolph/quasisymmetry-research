"""M132 brief writer: an independent check of the p = 13 census candidate with X64's quotient model (r4_mod.Model in
'quotient' mode at fixed constants: a different prolongation code path and different coordinates).

Fix point (k = 1, gam, bet, rho) -> section K = 1: t = 1, a = i gam, delta = gb - a = -2 i gam (W), c = i bet,
d = -i bet, u = Q1/Q = rho/(i bet), v = Qb1/Qb = rho/(-i bet), j = 0.
Usage: python check_candidate.py P GAM BET RHO hF hFF omF lFF lGG [--k 18]
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm/X64/lane'))
import r4_mod
args = sys.argv[1:]
korder = 18
if '--k' in args:
    i = args.index('--k'); korder = int(args[i + 1]); args = args[:i] + args[i + 2:]
p, gam, bet, rho, hF, hFF, omF, lFF, lGG = (int(x) for x in args)
from sympy import sqrt_mod
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
params = {'hF': hF % p, 'hFF': hFF % p, 'omF': omF % p, 'omG': 0, 'lFF': lFF % p, 'lFG': 0, 'lGG': lGG % p}
r4_mod.settings = lambda pp, s, killing: (I, dict(params), 1)
delta = (-2 * I * gam) % p
m = r4_mod.Model(p, 0, False, 'quotient', delta=delta)
assert m.names == r4_mod.QUOT, m.names
ibet = pow(I * bet % p, -1, p)
pt = [1, I * gam % p, I * bet % p, (-I * bet) % p, rho * ibet % p, (-rho * ibet) % p, 0]
num, den = m.num0, m.den0
vals = [int(num(*pt))]
for k in range(1, korder + 1):
    num, den = m.prolong(num, den)
    vals.append(int(num(*pt)))
    print('k %d: numerator terms %d, value at the point %d' % (k, len(num), vals[-1]), flush=True)
print('values X^k Xi_4 numerators, k = 0..%d: %s' % (korder, vals))
print('all k >= 1 zero:', all(v == 0 for v in vals[1:]))
