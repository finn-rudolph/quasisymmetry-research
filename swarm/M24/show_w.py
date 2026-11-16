"""print the stage-L W-line core equations on a fixed second jet (compatibility-only top level, as wline_model.build)"""
import sys
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from wline_model import build
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3]) if len(sys.argv) > 3 else 0
M = build(L, pars, prime, 'all', False, verbose=False)
names = M.names
eqs = [e for e in M.eqs if e]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
print('active', [names[j] for j in active], 'equations', len(eqs))
for e in sorted(eqs, key=lambda e: (e.total_degree(), len(e))):
    s = str(e)
    print(' deg', e.total_degree(), 'terms', len(e), ':', s[:300])
