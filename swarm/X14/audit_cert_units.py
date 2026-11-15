"""Directed-decimal lower bounds for the physical units in certificate boxes."""
import sys,json
from pathlib import Path
from decimal import Decimal as D,localcontext,ROUND_CEILING,ROUND_FLOOR
sys.path.insert(0,'swarm/X1')
from exact_tower import Tower
records=[]
for path in sorted(Path('swarm/X14/runs').glob('certificate_control_N5_K*.json')):
 c=json.loads(path.read_text());data=json.loads(Path(c['source']).read_text())
 tw=Tower(5,c['K'],0,True);radius=D(c['radius']);selected=set(c['selected_full_columns'])
 units={'sig1':tw.sl['sig'].start+1,**{n+'0' if n=='kap' else n:tw.sl[n].start for n in ['kap','j1','P1']}}
 out={}
 for name,col in units.items():
  center=D(data['xf'][col]);mag=center.copy_abs()
  with localcontext() as ctx:
   ctx.prec=400;ctx.rounding=ROUND_CEILING
   delta=radius*max(D(1),mag) if col in selected else D(0)
  with localcontext() as ctx:
   ctx.prec=400;ctx.rounding=ROUND_FLOOR
   lower=mag-delta
  assert lower>0
  out[name]=dict(center=str(center),radius_bound=str(delta),absolute_lower_bound=str(lower))
 record=dict(K=c['K'],certificate=str(path),units=out);records.append(record)
 print('BOX UNITS PASS',c['K'],{n:float(D(v['absolute_lower_bound'])) for n,v in out.items()})
json.dump(records,open('swarm/X14/runs/certificate_unit_bounds.json','w'),indent=2)
