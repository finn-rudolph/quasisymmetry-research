"""M293. Exceptional slices of the local system (loc2.py), first mod a prime (fast), then over Q if the prime gives [1].
usage: batch2.py <L> <prime> <timeout> <case> [<case> ...]     case = rational g  or  alg=<poly in g>
A [1] mod p is evidence (CLAIM); the run over Q is the exact check."""
import sys, time
sys.path.insert(0, "swarm/M293")
from loc2 import *
L, prime, timeout = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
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
    a = loc.a
    loc.linear_units()
    labs = [k for k, _ in loc.eqs]
    print(spec, '| L', L, '| H =', a.show(loc.Hval) if len(loc.Hval) < 40 else len(loc.Hval), '| free:', loc.freed,
          '| eliminated:', [v for v, k, _ in loc.sol], '| equations:', labs, '| series %.0f s' % (time.time() - t0), flush=True)
    for ch in (prime, 0):
        t1 = time.time()
        G = loc.groebner(None, timeout=timeout, show=False, char=ch)
        res = 'NO ANSWER' if G is None else 'UNIT' if G.strip() == '1' else 'NOT UNIT'
        print('   char', ch, ':', res, '| %.0f s' % (time.time() - t1), flush=True)
        if res == 'NOT UNIT':
            print('   basis:', G[:1200], flush=True)
        if res != 'UNIT':
            break
