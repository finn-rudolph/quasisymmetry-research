"""print the compatibility equations of the line model at a small stage (for inspection)."""
import sys
sys.path.insert(0, 'swarm/M22')
from line_model import build, u2_coords
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3]) if len(sys.argv) > 3 else 32003
M = build(L, pars, prime, verbose=False)
for e in M.eqs:
    f = e.factor()
    print('EQ deg', e.total_degree(), 'terms', len(e), ':', e if len(e) < 40 else '(long)')
    print('   factors:', [(str(g) if len(g) < 30 else f'(poly {len(g)} terms)', k) for g, k in f[1]])
print('u2', {k: str(v) for k, v in u2_coords(M).items() if v})
print('W', M.ranktwo())
