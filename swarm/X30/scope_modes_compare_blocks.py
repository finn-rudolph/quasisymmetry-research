"""Compare scalar coefficient blocks across modes by exact row identities."""
import json
from pathlib import Path
import sympy as s

base = Path('swarm/X30/runs')
original = json.loads((base/'normalized_pivots.json').read_text())
result = {}
for mode in (3,4):
    data = json.loads((base/('scope_mode%d_pivots.json'%mode)).read_text())['blocks']
    records = {}
    for order in ('2','3','4'):
        left = [[s.sympify(v) for v in row] for row in original[order]['matrix']]
        right = [[s.sympify(v) for v in row] for row in data[order]['matrix']]
        assert len(left) == len(right)
        scales = []
        for a,b in zip(left,right):
            assert len(a) == len(b)
            nonzero = next(i for i,value in enumerate(a) if value != 0)
            scale = s.cancel(b[nonzero]/a[nonzero])
            assert scale.is_Rational and scale != 0
            assert all(s.expand(v-scale*u) == 0 for u,v in zip(a,b))
            scales.append(str(scale))
        records[order] = {'exact_rational_row_scales':scales,'all_entries_verified':True}
        print('MODE',mode,'ORDER',order,'ROW SCALES',scales,flush=True)
    result[str(mode)] = records
output = {'verified':True,'reference_mode':2,'modes':result,
          'conclusion':'all scalar-block ranks and exceptional loci equal those for mode2 on every parameter value'}
(base/'scope_modes_compare_blocks.json').write_text(json.dumps(output,indent=2)+'\n')
print('EXACT MODE SCALAR-BLOCK IDENTITIES PASS',flush=True)
