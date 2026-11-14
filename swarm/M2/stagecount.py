"""Counts of the conditions that stages N put on the K0-jet, at a saved solution.
Usage: stagecount.py file.npy N0 K0 N1,N2,.. gauge(e|s) [free] [sfix] [es=..]"""
import sys, numpy as np
from m2lib import make_chart, transfer, stage_conditions
f, N0, K0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
Ns = [int(v) for v in sys.argv[4].split(',')]
g = sys.argv[5]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
So = make_chart(N0, gauge=g, free=free, sfix=sfix, es=es)
z = np.load(f)
for N in Ns:
    S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
    y = transfer(So, z, S)
    c = stage_conditions(S, y, K0)
    sv = c['svJ']
    gap = " ".join(f"{v:.1e}" for v in sv[max(c['genuine'] - 3, 0):c['genuine'] + 3])
    print(f"N={N} K0={K0}: |F_low|={c['FL']:.1e} rank M={c['rankM']} (eqH {c['eqH']}, ids {c['nid']}) genuine={c['genuine']} "
          f"dimT={c['dimT']} |r_H|={c['rH']:.1e} svM[r-1]={c['svM'][c['r']-1]:.1e}; svJ around genuine: {gap}", flush=True)
