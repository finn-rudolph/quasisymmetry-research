"""M293. Slices mod primes only (CLAIM level: unit mod two primes).  usage: batch3.py <L> <p1,p2,..> <timeout> <case>...
case = rational g or alg=<poly in g>."""
import sys, time
sys.path.insert(0, "swarm/M293")
from loc2 import *
L, primes, timeout = int(sys.argv[1]), [int(x) for x in sys.argv[2].split(',')], int(sys.argv[3])
for spec in sys.argv[4:]:
    opt = dict(den=1, real=True, verbose=0)
    if spec.startswith('alg='):
        opt['alg'] = sp.sympify(spec[4:], locals=dict(g=gS))
    else:
        opt['G'] = spec
    t0 = time.time()
    loc = Loc2(L, **opt)
    for i in range(1, L + 1):
        loc.step()
    loc.linear_units()
    print(spec, '| L', L, '| free:', loc.freed, '| equations:', [k for k, _ in loc.eqs], '| series %.0f s' % (time.time() - t0), flush=True)
    for ch in primes:
        t1 = time.time()
        G = loc.groebner(None, timeout=timeout, show=False, char=ch)
        print('   char', ch, ':', 'NO ANSWER' if G is None else 'UNIT' if G.strip() == '1' else 'NOT UNIT ' + G[:600], '| %.0f s' % (time.time() - t1), flush=True)
