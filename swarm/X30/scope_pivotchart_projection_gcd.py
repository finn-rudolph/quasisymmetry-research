"""Combine only modular projections with proved unchanged Q degree."""
import json
from pathlib import Path
from flint import fmpz_mod_mpoly_ctx, fmpz_mod_mpoly

prime = 32003
ctx = fmpz_mod_mpoly_ctx.get(['x','y'],prime,ordering='lex')
common = None
records = []
for path in sorted(Path('swarm/X30/runs').glob('scope_pivotchart_mod_*_p32003.json')):
    data = json.loads(path.read_text())
    if data['degree_gap'] != 0:
        continue
    f = fmpz_mod_mpoly(data['normalized_modular_resultant'],ctx)
    common = f if common is None else common.gcd(f)
    records.append({'source':str(path),'degree':int(f.degrees()[1]),
                    'common_degree':int(common.degrees()[1]),
                    'valuation_gaps':data['valuation_gaps']})
    print('UNCHANGED DEGREE PROJECTION',data['indices'],'gcd degree',common.degrees(),flush=True)
out = {'prime':prime,'records':records,'normalized_gcd':str(common),
       'warning':'Full guard valuation divisibility still needs certification before a Q conclusion.'}
Path('swarm/X30/runs/scope_pivotchart_projection_gcd.json').write_text(json.dumps(out,indent=2)+'\n')
