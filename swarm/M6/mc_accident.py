"""(A3) Monte Carlo identity test: on the axisymmetric family, every g_2-line (random rest parameters) carries an
accident (a root of a fixed maximal minor of Q_4 of degree 1 at which rank Q_4 really drops).  A failure of the
identity 'A cap Sym is the graph g_2 = g*(rest)' would make this event have probability <= deg/p per sample.
usage: mc_accident.py nsamples [seed]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from mlib import *
ns = int(sys.argv[1]); sd = int(sys.argv[2]) if len(sys.argv) > 2 else 31
rng = np.random.default_rng(sd); r = lambda: int(rng.integers(1, P))
ok = 0
for s in range(ns):
    par = [r(), r(), [r() for _ in range(5)], [r() for _ in range(5)], [r() for _ in range(4)], [r() for _ in range(4)], r()]
    pp, msg = find_accident(par)
    ok += pp is not None
    print(f'sample {s}: {msg}', flush=True)
print(f'p = {P}: {ok}/{ns} random g_2-lines carry an accident')
