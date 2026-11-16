"""Exact low-order mode comparison without assuming a rescaling law."""
import json
from pathlib import Path
import sympy as s
x,y,p,w,c20,c2c=s.symbols('x y p w c20 c2c')
base=Path('swarm/X30/runs')
D={n:json.loads((base/f'scope_eta_mode{n}_e2.json').read_text()) for n in (2,3,4)}
records={}
for n in (3,4):
    diffs=[]
    for r2,rn in zip(D[2]['equations'][:2],D[n]['equations'][:2]):
        assert r2['order']==rn['order']==2 and r2['key']==rn['key']
        f2=s.sympify(r2['equation']);fn=s.sympify(rn['equation'])
        diff=s.factor(fn-f2)
        diffs.append(str(diff))
    records[n]={'raw_order2_differences':diffs}
    print('mode',n,'order2 differences',diffs,flush=True)
(base/'resume_modes_compare.json').write_text(json.dumps(records,indent=2)+'\n')
