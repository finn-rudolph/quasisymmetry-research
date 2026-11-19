"""M42: the symbolic core specialised at p0 vs the slice core at p0 (same ideal? msolve mod p, reduced GB); supports."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from qslib import msolve
sym = load_sym()
spec = specialise(sym, P0)
sl = load_slice(os.path.join(RUNS, 'core_1_m2_3o2_L10.json'))
print('symbolic supports (x-monomials):', [len(q) for q in sym], ' at p0:', [len(q) for q in spec], ' slice:', [len(q) for q in sl])
# per-polynomial proportionality?
for i, (a, b) in enumerate(zip(spec, sl)):
    prop = None
    if set(a) == set(b):
        r = {a[e] / b[e] for e in a}
        prop = len(r) == 1
    print('poly', i, 'same support', set(a) == set(b), 'proportional', prop)
for p in (65521, 32003):
    res = []
    for tag, polys in (('sym', spec), ('slice', sl)):
        path = os.path.join(RUNS, 'chk_%s_%d.ms' % (tag, p))
        info = msolve.write_input(path, [to_str(q, X, p) for q in polys], p, variables=X)
        r = msolve.run_msolve(info.path, timeout=300, mode='g2', threads=2)
        a = r.answer
        res.append(a.basis if a.ok else None)
        print(p, tag, 'ok', a.ok, 'vdim', a.vdim() if a.ok else None, '%.1fs' % r.seconds)
    print(p, 'same reduced GB:', res[0] == res[1])
