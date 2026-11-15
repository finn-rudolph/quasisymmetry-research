"""Compact progress from checkpoint text files (no imports from other lanes)."""
import glob
import json
import sys
import os

for fn in sys.argv[1:] or sorted(glob.glob('swarm/X8/runs/*.txt')):
    if not os.path.exists(fn):
        continue
    records = []
    with open(fn) as f:
        for line in f:
            if line.startswith(('START ', 'CHECKPOINT ')):
                records.append(json.loads(line.split(' ', 1)[1]))
    if not records:
        continue
    d = records[-1]
    nf = d['args']['nf']
    tor = d['toroidal']
    lo = sum(v*v for k, v in tor.items() if int(k) <= nf)**.5
    hi = sum(v*v for k, v in tor.items() if int(k) > nf)**.5
    print('%s: it=%s a=%.5f F=%.4e low=%.3e tail=%.3e io=%.7f eta=%.4f zsin=%.5f xmax=%.3g time=%.1fs status=%s grad=%s'
          % (fn, d.get('iteration',d.get('nfev', 0)), d['axis_cos'], d['F'], lo, hi, d['iota'], d['eta'],
             d['axis_zsin'], d['maxcoef'], d.get('elapsed', 0), d.get('status', '-'),d.get('optimality','-')))
