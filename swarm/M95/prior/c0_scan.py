# Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)
"""Scan the guard plane h0 = 0 mod a small prime p = 1 mod 4 for parameter points (0, g0, s0) whose stage-9 crossing
fibre (M25's engine, constant pivots) is not empty; the curve C0 of M70 (fact 841e645a). Prints the hits with
msolve's answer; rank_test.py is then run at them. (c0_search.py, with g0 symbolic, did not finish: with g0 a
variable almost nothing pivots.) One prime, one engine: CLAIM.

usage: c0_scan.py P s0[,s0,...] [g0_from g0_to]
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import time
sys.path.insert(0, str(Path('swarm/M25').resolve()))
from slice import setup, dedupe
from qslib import msolve as qm

P = int(sys.argv[1])
S_list = [int(x) for x in sys.argv[2].split(',')]
lo, hi = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, P - 1)
work = Path('swarm/M95/prior/work'); work.mkdir(exist_ok=True)
t0 = time.monotonic()
hits = 0
for S in S_list:
    for g in range(lo, hi + 1):
        E = setup(P, 9, 0, 0, g, S, verbose=False)
        for st in range(5, 10):
            E.solve_stage(st)
            E.solve_core_linear()
        E.conditions = dedupe(E.conditions, P)
        conds = [f for st, f in E.conditions]
        if not conds:
            print('POINT', (0, g, S), 'NO CONDITIONS', E.core, E.pending, flush=True)
            hits += 1
            continue
        used = sorted({E.names[i] for f in conds for i, d in enumerate(f.degrees()) if d}, key=E.names.index)
        inp = work / ('c0scan_p%d.ms' % P)
        qm.write_input(inp, conds, P, variables=used)
        run = qm.run_msolve(inp, timeout=120, mode='solve', param=1, executable='msolve')
        a = run.answer
        if not a.ok:
            print('POINT', (0, g, S), 'NO_ANSWER', run.summary(), flush=True)
            continue
        if a.status != qm.UNIT:
            par = a.parametrization()
            print('HIT', (0, g, S), dict(status=a.status, dimension=a.dimension, degree=a.degree,
                                         n_points=par.n_points if par else None, used=used,
                                         free=[n for n in E.pending if n not in used]), flush=True)
            hits += 1
print('DONE hits', hits, 'SECONDS', round(time.monotonic() - t0, 1), flush=True)
