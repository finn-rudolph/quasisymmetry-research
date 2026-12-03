"""X79 brief writer: is the axis drop tied to a round Hessian (a = d AND b = 0)? Rotated ellipses (a = d, b != 0),
and circular members with R0 != 1, I0 != 1. L = 9, two primes."""
import json, random, sys
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/brief')
from axis_seed import axis_rank   # noqa: E402
from axis_strata import generic   # noqa: E402
rng = random.Random(9)
cases = []
for r in range(2):
    d, h = generic(rng, circular=True); d['G'][1] = Fr(rng.randint(1, 5), 7)     # a = d, b != 0 (P1 depends on a, I1 only)
    cases.append(('a = d, b != 0', d))
for R0, I0 in [(Fr(3, 2), 2), (Fr(1, 3), Fr(-5, 4))]:
    d, h = generic(rng); I1 = d['I'][1]; F2 = d['F'][2]
    # circular in general units: a = 8 R0^2 F2, d = -a - I0 I1 - R0^2 P1, b = 2 R0 G1 = 0
    a = 8 * R0 ** 2 * F2
    d['R0'] = R0; d['I'][0] = I0; d['G'][1] = 0; d['P'][1] = (-2 * a - I0 * I1) / R0 ** 2
    cases.append((f'circular R0={R0} I0={I0}', d))
    e = dict(d); e['P'] = list(d['P']); e['P'][1] = d['P'][1] - Fr(1, 5)
    cases.append((f'near-circular R0={R0} I0={I0}', e))
for name, data in cases:
    for p in (40009, 40031):
        res = axis_rank(9, p, **data); res['case'] = name; print(json.dumps(res), flush=True)
