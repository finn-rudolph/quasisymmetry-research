"""Factor necessary fifth-order conditions independent of new profile constants."""
import json,pickle,sympy as s
from pathlib import Path
d=json.load(open('swarm/X31/runs/fifth_model.json'))
A,nu,I2,Ai,nui=s.symbols('A nu I2 Ai nui')
new=s.symbols('g50 g41 g32 g23 g14 g05 j4 I6')
rows={k:s.factor(s.sympify(v).subs({Ai:1/A,nui:1/nu})) for k,v in d['rows'].items()}
pure={k:v for k,v in rows.items() if not v.has(*new)}
for k,v in pure.items(): print(k,':',v,flush=True)
json.dump({k:str(v) for k,v in pure.items()},open('swarm/X31/runs/fifth_pure.json','w'),indent=2)
cr=pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl','rb'))
print('F4:',cr['F4']);print('D4:',cr['D4'])
