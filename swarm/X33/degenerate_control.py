"""Exact-Q positive finite-jet control on the new L=0, W!=0 divisor."""
import json,time
from pathlib import Path
from model import Model
t=time.time()
fix={f'k3_{i}':0 for i in range(1,10)};fix['k3_6']=42
m=Model(stage=8,prime=0,fix=fix,compact=True)
for lev in (6,7):m.step(lev)
assert not m.eqs
for lev in range(2,8):assert not any(m.residual(lev)),lev
assert str(m.W)=='-120'
m.export('sliceL0_Q_Z7')
record={'field':'Q','identity':'All cleared residual coefficient polynomials through stage7 vanish identically',
        'fixed_third_chart_coordinates':fix,'W':-120,'L':0,
        'limits':'A nonempty rational Z7 family, not a stage10 completion or field.',
        'seconds':round(time.time()-t,3)}
Path('swarm/X33/runs/degenerate_control.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record),flush=True)
