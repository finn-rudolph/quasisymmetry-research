"""Read-only bounded coefficient census on the saved umbilic stage11 model."""
import json,time
from pathlib import Path
from flint import nmod_mpoly,nmod_mpoly_ctx
import sys
sys.path.insert(0,'swarm/X13')
from artifacts import equations
from model import laurent_reduce
start=time.time(); prime=32003
path=Path('swarm/X29/runs/h0_1_p32003_L11.json'); d=json.loads(path.read_text())
names=d['variables'];C=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
iw=names.index('rankW'); ii=names.index('iv_rankW')
fs=[laurent_reduce(nmod_mpoly(e,C),[(iw,ii)],C) for e in equations(d)]
fs=[f for f in fs if f]
records=[]
for name in names:
    if name in ('rankW','iv_rankW'):continue
    j=names.index(name)
    coeffs=[f.derivative(j) for f in fs if f.degrees()[j]==1]
    choices=sorted(coeffs,key=len)
    record=dict(variable=name,max_degree=int(max(f.degrees()[j] for f in fs)),
                linear_occurrences=len(coeffs),small_coefficients=[str(c) for c in choices[:3] if len(c)<15])
    records.append(record);print(record,flush=True)
sub=list(C.gens());sub[names.index('rankW')]=C.constant(prime-2)
sub[names.index('iv_rankW')]=C.constant(pow(prime-2,-1,prime))
ff=[f.compose(*sub) for f in fs];ff=[f for f in ff if f]
active=sorted(set(j for f in ff for j,v in enumerate(f.degrees()) if v>0))
rec=dict(equations=len(ff),active=len(active),variables=[names[j] for j in active],
         terms=sum(len(f) for f in ff),max_degree=int(max(f.total_degree() for f in ff)))
constant_pivots=[]
for j in active:
    for row,f in enumerate(ff):
        if f.degrees()[j]==1:
            coefficient=f.derivative(j)
            if coefficient.is_constant() and coefficient:
                constant_pivots.append(dict(variable=names[j],specialized_row=row,coefficient=str(coefficient),terms=len(f)))
                break
rec['immediate_constant_affine_pivots']=constant_pivots
print('Wminus2',rec,flush=True)
Path('swarm/X29/runs/h0_pivot_census.json').write_text(json.dumps(dict(source=str(path),
    variables=records,Wminus2=rec,seconds=time.time()-start),indent=2))
print('DONE',time.time()-start,flush=True)
