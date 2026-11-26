# Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)
"""Stage-9 crossing jets on the guard plane h0 = 0 along the line s0 = S (g0 unknown), in M25's engine, mod p.

At generic (0, g0, s0) the crossing fibre is empty (rank_test.py: msolve UNIT at four points); M70 (fact 841e645a)
finds jets over a curve C0 of the (g, s)-plane. This finds the points of C0 on s0 = S and prints their g0 values;
rank_test.py is then run at (0, g0, S). One prime, one engine: CLAIM. UNFINISHED on 26 Nov (p 65521, S 7): stopped
after about 10 min, most likely at the 3 GB cap; with g0 a variable almost no pivot is constant. Use c0_scan.py.

usage: c0_search.py P S
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import time
sys.path.insert(0, str(Path('swarm/M25').resolve()))
from pjet import Eng
from slice import dedupe
from qslib import msolve as qm

P, S = int(sys.argv[1]), int(sys.argv[2])
t0 = time.monotonic()
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2', 'g0']
E = Eng(P, 9, {'k0': 1, 'h0': 0, 'a0': 0}, core)
E.val['a1'] = (E.c(4 * S) + E.gen['g0']) * pow(2, -1, P)       # (E0) at h0 = a0 = 0
for st in range(5, 10):
    E.solve_stage(st)
    E.solve_core_linear(allowed=[n for n in E.names if n != 'g0'])
E.conditions = dedupe(E.conditions, P)
conds = [f for st, f in E.conditions]
used = sorted({E.names[i] for f in conds for i, d in enumerate(f.degrees()) if d}, key=E.names.index)
print('SYSTEM', dict(p=P, s0=S, core=E.core, pending=E.pending, conditions=len(conds), used=used,
                     seconds=round(time.monotonic() - t0, 1)), flush=True)
work = Path('swarm/M95/prior/work'); work.mkdir(exist_ok=True)
inp = work / ('c0_p%d_s%d.ms' % (P, S))
qm.write_input(inp, conds, P, variables=used, guards=[E.gen['g0']])
run = qm.run_msolve(inp, timeout=1500, mode='solve', param=1, executable='msolve')
print('MSOLVE', run.summary(), flush=True)
par = run.answer.parametrization()
if par is None:
    print('NO PARAMETRISATION (unit or positive dimension)', flush=True)
    sys.exit(3)
print('PARAM', dict(degree=par.degree, n_points=par.n_points), flush=True)
orbits = qm.galois_orbits(par, check=conds)
print('ORBIT_DEGREES', sorted(o.degree for o in orbits), flush=True)
for o in orbits:
    if o.degree == 1 and o.coordinates is not None:
        print('RATIONAL', dict(g0=o.coordinates['g0'][0], mult=o.multiplicity,
                               low={n: o.coordinates[n][0] for n in used if n != 'g0'}), flush=True)
print('SECONDS', round(time.monotonic() - t0, 1), flush=True)
