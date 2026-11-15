"""Replace nonfinite rejected-step diagnostic ratios by JSON null; no coefficients changed."""
import json,math
from pathlib import Path
count=0

def clean(x):
    global count
    if isinstance(x,float) and not math.isfinite(x):count+=1;return None
    if isinstance(x,list):return [clean(v) for v in x]
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    return x
for p in Path('swarm/X12/runs').glob('*.json'):
    n=count
    d=clean(json.loads(p.read_text()))
    if count>n:p.write_text(json.dumps(d,indent=2,allow_nan=False))
print('Nonfinite diagnostic entries replaced by null:',count)
