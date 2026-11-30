"""M121 brief writer: is the raw stage system (to_json.py output, kappa = 1) the unit ideal at a point (h, g, s), mod p?
Control for the probes.  Singular std, degree ordering dp, through qslib.singular.run (fail-closed).

Usage: python3 point_unit.py SYSTEM.json H G S [P] [timeout]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib.singular import run  # noqa: E402

d = json.load(open(sys.argv[1]))
H, G, S = sys.argv[2:5]
P = sys.argv[5] if len(sys.argv) > 5 else '32003'
tmo = float(sys.argv[6]) if len(sys.argv) > 6 else 600
unk = [n for n in d['names'] if n not in ('a', 'b', 'g')]
polys = [p for grp in sorted(d['groups'], key=int) for p in d['groups'][grp]]
script = [f'ring r={P},({",".join(unk)}),dp;', 'option(redSB);',
          f'poly b=({H}); poly g=({G}); poly a=({S});']
script.append('ideal I=' + ',\n'.join(f'({p})' for p in polys) + ';')
script.append('ideal J=std(I); print("UNIT " + string(J[1]==1)); print("SIZE " + string(size(J)));')
script.append('if (J[1]!=1) { print("DIM " + string(dim(J))); }')
r = run('\n'.join(script), timeout=tmo, max_rss_gb=4.0)
print('ok', r.ok, r.reason, 'time', round(r.seconds, 1), 'peak MB', (r.peak_rss_kb or 0) // 1024)
print('\n'.join(l for l in r.output.splitlines() if l.startswith(('UNIT', 'SIZE', 'DIM'))) if r.ok else r)
