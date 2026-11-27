# Last updated 2026-11-27 15:38 by the referee of X55 (Claude Opus 5.5)
# usage: swarm/sw run X55 swarm/X55/review/ref_dump_labels.py swarm/M36/runs/real_jet9_a.json out.json
# Dump the labels (monomials) of cert9's 26 frozen coordinates; labels only, for harmonising the chart (K57).
import runpy, sys, json
from pathlib import Path
m36 = Path('swarm/M36').resolve()
sys.path.insert(0, str(m36))
jet = sys.argv[1]; out = sys.argv[2]
sys.argv = ['cert9.py', jet]
cert = runpy.run_path(str(m36 / 'cert9.py'))
S = cert['S']
frozen = sorted(set(int(i) for i in cert['free']) - set(int(i) for i in cert['cols']))
lab = []
for i in frozen:
    c = S.cols[i]
    lab.append(['chi', list(c[1])] if c[0] == 'chi' else ['u', int(c[1]), list(c[2])])
json.dump({'frozen': lab, 'lam': float(cert['lam'])}, open(out, 'w'))
print(len(lab), 'lam', cert['lam'])
