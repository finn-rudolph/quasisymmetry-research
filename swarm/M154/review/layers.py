"""Layers of the ten equations in the referee's wall chart (reng.py); pickles the series.

Usage: layers.py PREC NAME[,NAME...] [h]     (h: substitute h_F = 0; default symbolic h_F)
Writes scratch/M154review/layers_<name>_<prec>_<h>.pkl (not in git; regenerable).
"""
import pickle
import sys
import time
from pathlib import Path

sys.path.insert(0, 'swarm/M154/review')
import reng

prec = int(sys.argv[1])
names = sys.argv[2].split(',')
hval = 0 if len(sys.argv) > 3 and sys.argv[3] == '0' else None
out = Path('scratch/M154review')
out.mkdir(parents=True, exist_ok=True)
eqs, _ = reng.load_equations()
eng = reng.Engine(prec, h=hval)
zi = reng.IDX['Z']
for nm in names:
    t0 = time.time()
    Nc, Nd, s = eng.convert(eqs[nm], verbose=True)
    s = s.normalize()
    print(f'{nm}: Nc={Nc} Nd={Nd} lowest T-power {s.o}, known layers {s.n}, {time.time()-t0:.1f}s', flush=True)
    for i, f in enumerate(s.c):
        if f.is_zero():
            print(f'   layer {i}: 0')
            continue
        zdeg = sorted({m[zi] for m in f.monoms()})
        par = sorted({z % 2 for z in zdeg})
        print(f'   layer {i}: {len(f)} terms, Z-degrees {zdeg[:3]}..{zdeg[-1]}, parities {par}', flush=True)
    data = {'Nc': Nc, 'Nd': Nd, 'o': s.o, 'c': [str(f) for f in s.c]}
    with open(out / f'layers_{nm}_{prec}_{"0" if hval == 0 else "h"}.pkl', 'wb') as fh:
        pickle.dump(data, fh)
