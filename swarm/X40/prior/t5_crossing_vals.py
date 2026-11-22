"""X40 prior test 5: at the crossing (a0 = 0), how the regular phase coordinates k3 = k''', h2 = h'' (free data on
M25's regular chart) are determined: print their values in the crossing engine after stage L (variables they depend on,
term counts), and the pending (free) top coordinates. Usage: t5_crossing_vals.py L h0 g0 s0 p"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M25'))
from slice import setup
L, h0, g0, s0, p = (int(x) for x in sys.argv[1:6])
E = setup(p, L, h0, 0, g0, s0, verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    print('stage', w, 'eliminated', el, 'core', E.core, 'pending', E.pending)
for n in ['k3', 'h2', 'h3', 'a2', 'a3']:
    if n in E.val:
        f = E.val[n]
        try:
            used = [E.names[i] for i, d in enumerate(f.degrees()) if d]
            print(n, '=', 'terms', len(f), 'vars', used, '|', str(f) if len(f) < 80 else str(f)[:300])
        except Exception as ex:
            print(n, '=', str(f)[:300])
