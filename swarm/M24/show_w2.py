"""W-line model on a fixed second jet: show the compatibility equations level by level (which level produces what)."""
import sys
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel
from model import constant_eliminate
from wline_model import dyG_series
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3]) if len(sys.argv) > 3 else 0
M = InvariantModel(L, pars, prime=prime)
C = M.ctx; names = M.names
seen = set()
for lev in range(3, L + 1):
    last = (lev == L and lev >= 4)
    M.step(lev, last)
    if not last:
        M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
        M.eqs, M.X, nsub = constant_eliminate(M.eqs, M.X, C, [], [], [])
    eqs = [e for e in M.eqs if e]
    active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
    print('== after level', lev, ': equations', len(eqs), 'active', [names[j] for j in active])
    # distinct up to scalar
    distinct = {}
    for e in eqs:
        lc = e.leading_coefficient() if hasattr(e, 'leading_coefficient') else list(e.to_dict().values())[0]
        key = str(e * (1 / lc)) if not prime else str(e * pow(int(lc), -1, prime))
        distinct.setdefault(key, 0); distinct[key] += 1
    for key, n in distinct.items():
        if key in seen:
            continue
        seen.add(key)
        print('   x%d' % n, key[:260])
