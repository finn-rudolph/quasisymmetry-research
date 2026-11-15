"""Inspect a global first quadratic-row pivot, without discarding its zeros."""
import json,time
from pathlib import Path
import sympy as s
start=time.time();d=json.loads(Path('swarm/X30/runs/normalized_mode2_generic.json').read_text())
loc={v:s.Symbol(v) for v in d['variables']};p,x,y,w,K2,T=[loc[v] for v in ['p','x','y','w','K2','T']]
f=s.sympify(d['equations'][1].replace('^','**'),locals=loc)
A=s.factor(f.diff(K2));B=s.factor(f.diff(T));C=s.factor(f.subs({K2:0,T:0}))
assert s.expand(f-A*K2-B*T-C)==0
print('A',A,flush=True);print('B',B,flush=True)
ratio=s.factor(-A.diff(p)/B.diff(p))
L=s.factor(A+ratio*B)
print('cancel-pressure ratio',ratio,flush=True);print('pivot',L,flush=True)
for r in (w,w-y+1,w-2*y+2):print('combo',r,s.factor(A+r*B),flush=True)
out={'A':str(A),'B':str(B),'C':str(C),'ratio':str(ratio),'pivot':str(L),'evidence':'exact identity; zero set not discarded'}
Path('swarm/X30/runs/generic_geometry_pivot.json').write_text(json.dumps(out,indent=2))
print('COMPLETE',time.time()-start,flush=True)
