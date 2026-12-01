"""Re-express the Frenet forms of limit_system.py with l_j = (log kappa)^(j+1), and in hyperbolic variables.
Run: swarm/sw run X59 swarm/X59/brief/to_log.py"""
import os, sys, pickle
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
from fractions import Fraction as Fr
F = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'limit_system.pkl'), 'rb')).items()}
c = lambda x: P.const(Fr(x))
V = P.var
dalg.INV_PAIRS[:] = [('k', 'ki')]
# k_j = k * B_j(l0, l1, ...), B_0 = 1, B_{j+1} = B_j' + l0 B_j   (derivation l_j -> l_{j+1})
def rule(v):
    if v[0] == 'l' and v[1:].isdigit():
        return V('l%d' % (int(v[1:]) + 1))
    return P()
dalg.set_derivation(rule)
B = [c(1)]
for j in range(9):
    B.append(B[-1].D() + V('l0') * B[-1])
sub = {f'k{j}': V('k') * B[j] for j in range(1, 10)}
G = {}
for nm, p in F.items():
    q = p.subs(sub)
    pw = sorted(set(dict(m).get('k', 0) - dict(m).get('ki', 0) for m in q.d))
    G[nm] = q
    print(nm, "terms:", q.nterms(), " powers of kappa:", pw)
pickle.dump({k: v.d for k, v in G.items()}, open(os.path.join(HERE, 'limit_system_log.pkl'), 'wb'))
for nm in ('E3',):
    print(nm, '=', G[nm])
