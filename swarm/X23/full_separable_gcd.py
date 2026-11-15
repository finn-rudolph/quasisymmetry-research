import json
from pathlib import Path
from flint import nmod_poly

paths=sorted(Path('swarm/X23/runs').glob('full_separable_profile_*.json'))
records=[json.loads(path.read_text()) for path in paths]
p=records[0]['prime']
assert all(r['prime']==p for r in records)
g=nmod_poly(records[0]['coefficients'],p)
for r in records[1:]:g=g.gcd(nmod_poly(r['coefficients'],p))
degree=json.loads(Path('swarm/X23/runs/full_separable_degree_1_1.json').read_text())
upper=min(r['rank'] for r in degree['records'])
first=next(r for r in records if (r['R0'],r['z0'])==(1,1))
assert first['degree']==upper
data=dict(prime=p,centers=[(r['R0'],r['z0']) for r in records],
          gcd_degree=g.degree(),gcd_coefficients=[int(c) for c in g],
          first_exact_degree=upper,first_degree_preserved=True)
Path('swarm/X23/runs/full_separable_gcd.json').write_text(json.dumps(data,indent=2)+'\n')
print(data)
print('factorization',g.factor())
