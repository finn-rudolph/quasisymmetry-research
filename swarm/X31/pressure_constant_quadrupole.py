"""Exact second-order condition on P=0, T=constant (MHS particular beta branch).

Run only via swarm/sw run X31. Imports the read-only M23 engine; no imported main runs.
"""
import sys
sys.path.insert(0, 'swarm/M23')
from engine_p import EngineP

E = EngineP()
g = E.g
E.setB()
E.first_order()
_, Q2 = E.level(2)
zero = {'P%d' % i: 0 for i in range(E.kmax+1)}
zero.update({'T%d' % i: 0 for i in range(1, E.kmax+1)})
R = E.subs(Q2, zero)
print('Q2 with P=0 and T constant:')
print(R)
print('kappa prime squared coefficient:', R.derivative(E.idx['k1']).derivative(E.idx['k1']) / 2)
print('linear kappa prime coefficient:', R.derivative(E.idx['k1']).subs({'k1':0}))
print('kappa prime free part:', R.subs({'k1':0}))
