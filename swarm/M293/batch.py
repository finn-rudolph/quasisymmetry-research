"""M293. Slices of the local system (loc2.py): one line per case.
usage: batch.py <case> [<case> ...]   case = g[:den[:L[:complex]]]   or  alg=<poly>[:den[:L]]
"""
import sys, time
sys.path.insert(0, "swarm/M293")
from loc2 import *

KEEP = ['M3', 'M4', 'M5', 'B5', 'M6', 'B6']
for case in sys.argv[1:]:
    parts = case.split(':')
    spec = parts[0]
    den = int(parts[1]) if len(parts) > 1 and parts[1] else 1
    L = int(parts[2]) if len(parts) > 2 and parts[2] else 6
    real = not (len(parts) > 3 and parts[3] == 'complex')
    opt = dict(den=den, real=real, verbose=0)
    if spec.startswith('alg='):
        opt['alg'] = sp.sympify(spec[4:], locals=dict(g=gS))
    else:
        opt['G'] = spec
    t0 = time.time()
    loc = Loc2(L, **opt)
    for i in range(1, L*den + 1):
        loc.step()
    a = loc.a
    if not loc.Hval:
        print(case, '| H = 0 identically at this g: no shear possible | DONE', flush=True)
        continue
    loc.linear_units()
    labs = [k for k, _ in loc.eqs]
    res = None
    generic = (labs[:len(KEEP)] != [] and all(k in labs for k in KEEP) and not [f for f in loc.freed if f[0] not in ('A', 'R')])
    tries = ([KEEP] if generic else []) + [None]
    for t in tries:
        G = loc.groebner(t, timeout=400, show=False)
        res = 'NO ANSWER' if G is None else 'UNIT' if G.strip() == '1' else 'NOT UNIT'
        if res == 'UNIT':
            break
    print(case, '| H =', a.show(loc.Hval), '| free:', [(n, v, str(fmpq(i, den))) for n, v, i in loc.freed],
          '| eliminated:', [v for v, k, _ in loc.sol], '| equations:', labs if res != 'UNIT' or t is None else t,
          '|', res, '| %.0f s' % (time.time() - t0), flush=True)
    if res == 'NOT UNIT':
        print('   basis:', G[:1500], flush=True)
