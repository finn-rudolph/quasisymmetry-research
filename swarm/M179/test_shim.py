"""Smoke test of the flint stand-in against M23's own controls (engine.py helical control, engine_p.py circular
pressure control and vacuum limit)."""
import sys
import time
sys.path.insert(0, 'swarm/M23')
import flint  # noqa: E402
assert flint.__file__.endswith('swarm/M179/shim/flint.py'), flint.__file__

t0 = time.time()
import engine  # noqa: E402
engine.selftest()
print('engine.py selftest %.1fs' % (time.time() - t0), flush=True)

from engine_p import EngineP  # noqa: E402
from flint import fmpq  # noqa: E402
E = EngineP()
E.setB(); E.first_order()
print('R2', E.terminal(2))
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
ctrl = {'L': 1, 'nui': 1, 'k0': 1, 'k1': 0, 'nu': 1, 'I2': 1, 'pp': 1, 'I4': 0, 'pp2': 0,
        'b20': fmpq(-1, 2), 'b11': 0, 'b02': 0, 'c30': fmpq(1, 3), 'c21': 0, 'c12': 0, 'c03': 0, 'j2': fmpq(-3, 4)}
for i in range(E.kmax + 1):
    ctrl['P%d' % i] = 0
    ctrl['T%d' % i] = 0


def sub(p):
    imgs = [E.ctx.constant(ctrl[n]) if n in ctrl else g for n, g in zip(E.names, E.ctx.gens())]
    return p.compose(*imgs)


print('circular pressure control level 2:', sub(c2[0]), sub(c2[1]), sub(Q2))
print('circular pressure control level 3:', [str(sub(x)) for x in c3], sub(Q3))
print('terms Q2 %d C32 %d Q3 %d, %.1fs' % (len(Q2), len(c3[2]), len(Q3), time.time() - t0))
