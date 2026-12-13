"""M23's pressure recurrence (engine_p.py, unchanged) on the general jet ring, with the cubic beta source of
engine_g0.py (setB, Tinv3), through level 4.

Rows in M23's naming: level(n) returns (c, ode); C_{n j} = c[j] (j >= 2), Q_n = ode.
Jet coordinates: k0 = kappa, k1 = kappa', L = 1/kappa, P_j = D_s^j P, T_j = D_s^j T,
P = kappa'/kappa - nu sigma, T = tau - I2 + nu/kappa^2. Riccati is built into D k1 (engine_p.py).

Run from the repository root:  swarm/sw run M179 swarm/M179/m23rows.py   (writes swarm/M179/scratch/m23rows.json)
"""
import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, 'swarm/M23')
from engine_p import EngineP  # noqa: E402
from engine_g0 import EngineG0  # noqa: E402

OUT = Path('swarm/M179/scratch')
PMAX = 10   # EngineP's default 7 is exhausted at level 4 on the general jet ring


class General(EngineP):
    setB, Tinv3 = EngineG0.setB, EngineG0.Tinv3


def build(levels=(2, 3, 4), spec=None):
    """spec: optional numeric values of profile constants (substituted inside the engine; mod-p runs)."""
    t0 = time.time()
    E = General(pmax=PMAX)
    if spec:
        g = E.g
        for c, val in spec.items():
            if c in g:
                g[c] = E.ctx.constant(val)
        E.tau = E.red(g['T0'] + g['I2'] - E.nu * g['L'] * g['L'])
        E.iota = {0: E.nu, 2: g['j2'], 4: g['j4']}
    E.setB()
    E.first_order()
    assert E.terminal(2) == 0
    rows = {}
    for n in levels:
        c, ode = E.level(n)
        for j in range(2, n):
            rows['C%d%d' % (n, j)] = c[j]
        rows['Q%d' % n] = ode
        print('level', n, {k: len(v) for k, v in rows.items()}, '%.0fs' % (time.time() - t0), flush=True)
    return E, rows


if __name__ == '__main__':
    E, rows = build()
    OUT.mkdir(exist_ok=True)
    data = {'names': E.names, 'rows': {k: str(v) for k, v in rows.items()}}
    path = OUT / 'm23rows.json'
    path.write_text(json.dumps(data, sort_keys=True, separators=(',', ':')))
    print('sha256', hashlib.sha256(path.read_bytes()).hexdigest(), path.name, path.stat().st_size)
