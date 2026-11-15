"""Explicit changed guard files; preserve all requested magnetic/rank-two bounds."""
import json
from pathlib import Path
for tag in ['full_b3','mf_s0_retry']:
    p=Path(f'swarm/X12/runs/{tag}.json')
    if p.exists():
        d=json.loads(p.read_text());th=d['thresholds'].copy();th[0]=1e-8
        Path(f'swarm/X12/runs/{tag}_nostrain_bounds.json').write_text(json.dumps(dict(source=str(p),reason='release extra base-point strain floor; preserve G/cross/K3',thresholds=th),indent=2))
p=Path('swarm/X12/runs/mf_fresh0.json');d=json.loads(p.read_text());th=d['thresholds'].copy();th[3]*=.5
Path('swarm/X12/runs/fresh0_halfk_bounds.json').write_text(json.dumps(dict(source=str(p),reason='halve only K3 guard',thresholds=th),indent=2))
