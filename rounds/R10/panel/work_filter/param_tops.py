"""Filter check: the x-free parts of maximal parameter degree of CORE10's rows (their tops for any weighting in which
the parameters dominate), factored over Q.  Written 2026-11-22 by the panel filter (Claude Opus 5.5).
usage: .venv/bin/python rounds/R10/panel/work_filter/param_tops.py"""
import sys
sys.path.insert(0, '.'); sys.path.insert(0, 'swarm/M46')
import m46lib, sympy as sp
core = m46lib.load_core('stage10')
h, g, s = sp.symbols('h g s')
for j in (0, 1, 2, 3, 4, 5, 6, 8, 9, 17):
    full = {}
    for e, cp in core[j].items():
        for a, c in cp.items():
            full[tuple(e) + tuple(a)] = c
    d = max(sum(m) for m in full)              # uniform total degree
    top = [(m, c) for m, c in full.items() if sum(m) == d]
    assert all(m[:5] == (0, 0, 0, 0, 0) for m, c in top), j
    P = sum(c * h**m[5] * g**m[6] * s**m[7] for m, c in top)
    dmax_x0 = max(sum(m[5:]) for m in full if m[:5] == (0,) * 5)
    print('row %2d: total degree %d, top = x-free form of degree %d: %s' % (j, d, d, sp.factor(P)), flush=True)
