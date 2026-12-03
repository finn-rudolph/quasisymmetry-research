"""X79 brief writer: axis rank at stages 9-11 on the circular-Hessian stratum (a = d, b = 0), and Solov'ev c = 4
(a = 8, d = 2c: circular at c = 4). Usage: python swarm/X79/brief/axis_circular_stages.py"""
import json, random, sys, time
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/brief')
from axis_seed import axis_rank          # noqa: E402
from axis_strata import generic          # noqa: E402

rng = random.Random(7)
cases = [('solovev c=4 (circular)', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -16])),
         ('solovev c=4+1/1000', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -16 - Fr(2, 1000)]))]
for r in range(2):
    cases.append((f'circular #{r}', generic(rng, circular=True)[0]))
    cases.append((f'circular + up-down #{r}', generic(rng, circular=True, updown=True)[0]))
for L in (9, 10, 11):
    for name, data in cases:
        for p in (40009, 40031):
            t = time.time(); res = axis_rank(L, p, **data)
            res.update(case=name, sec=round(time.time() - t, 2)); print(json.dumps(res), flush=True)
