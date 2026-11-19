"""M48: print the raw low-level conditions (after constant pivots), g1 a parameter. usage: lowlev.py L h s p [maxlen]"""
import sys
sys.path.insert(0, 'swarm/M48')
import j48
L = int(sys.argv[1]); h = sys.argv[2]; s = sys.argv[3]; p = int(sys.argv[4]); cap = int(sys.argv[5]) if len(sys.argv) > 5 else 60
C, names, eqs, par_idx, info = j48.build_raw(L, h, s, p)
print(info)
print('active', j48.active(eqs, names))
for i, e in enumerate(eqs):
    st = str(e).replace('omega', 'g1')
    print(i, 'terms', len(e), 'deg', e.total_degree(), ':', st if len(e) <= cap else st[:300] + ' ...')
