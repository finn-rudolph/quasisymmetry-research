# Last updated 2026-11-19 08:37 by M53
"""Probe: size of the model-J core of (AX0)(ii) (s = 0) at stage L with h symbolic and g1 a parameter (M48 j48.py,
mod p), and of the targets after the same elimination.  usage: probe_j_ii.py L p [h]"""
import sys, time
sys.path.insert(0, 'swarm/M48')
import j48
L, p = int(sys.argv[1]), int(sys.argv[2]); h = sys.argv[3] if len(sys.argv) > 3 else 'sym'
t0 = time.time()
C, names, eqs, par_idx, info = j48.build_raw(L, h=h, s='0', p=p, g1par=True, quiet=True)
print('raw', info['raw'], 'eqs', info['terms'], 'terms', info['seconds'], 's; active', j48.active(eqs, names))
core, piv, guards, nonmono = j48.eliminate(eqs, C, names, par_idx, order='top', verbose=False)
print('core: %d eqs, active %s, terms %d, max deg %d, guards %s, %.1f s' % (len(core), j48.active(core, names),
      sum(len(f) for f in core), max(int(f.total_degree()) for f in core), guards, time.time() - t0))
print('pivots', [(a, b) for a, b, c in piv])
print('nonmono', nonmono[:5])
for f in sorted(core, key=len)[:6]:
    print('  ', len(f), int(f.total_degree()), str(f)[:150])
