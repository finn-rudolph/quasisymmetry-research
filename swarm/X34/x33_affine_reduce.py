"""Exact polynomial automorphisms expose constant directional pivots.

Does not divide by any parameter: each directional pivot is a nonzero
rational constant. Every change and pivot is saved for independent replay.
"""
import argparse,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,fmpq
from x33_certify import primitive_scale
ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--tag',required=True)
a=ap.parse_args();start=time.time();d=json.loads(Path(a.model).read_text());assert d['prime']==0
names=d['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');gens=C.gens()
fs=[fmpq_mpoly(f,C) for f in d['equations']];steps=[]
while True:
    active=[j for j in range(len(names)) if any(f.degrees()[j]>0 for f in fs)]
    table={}
    for i,f in enumerate(fs):
        for col,j in enumerate(active):
            for m,c in f.derivative(j).to_dict().items():
                if any(m):table.setdefault((i,m),[fmpq(0)]*len(active))[col]=c
    mat=fmpq_mat(list(table.values()) or [[0]*len(active)])
    rr,rank=mat.rref();piv=[]
    for i in range(rank):piv.append(next(j for j in range(len(active)) if rr[i,j]))
    free=[j for j in range(len(active)) if j not in piv]
    print('DIRECTIONAL',len(active),len(table),'rank',rank,'free',len(free),flush=True)
    if not free:break
    kk=free[0];k=active[kk];v=[fmpq(0)]*len(names);v[k]=1
    for i,j in enumerate(piv):v[active[j]]=-rr[i,kk]
    sub=[g+v[j]*gens[k] if j!=k else gens[k] for j,g in enumerate(gens)]
    new=[f.compose(*sub) for f in fs]
    assert all(not f.derivative(k) or f.derivative(k).total_degree()==0 for f in new)
    pivot=next((i for i,f in enumerate(new) if f.derivative(k)),None)
    rec={'direction':[str(z) for z in v],'coordinate':k,'pivot':pivot}
    if pivot is not None:
        e=new[pivot];c=e.derivative(k).to_dict()[(0,)*len(names)];rhs=-(e-c*gens[k])/c
        sub2=list(gens);sub2[k]=rhs
        assert not e.compose(*sub2)
        fs=[f.compose(*sub2) for i,f in enumerate(new) if i!=pivot]
        rec['coefficient']=str(c);rec['rhs']=str(rhs)
    else:fs=new
    fs=[f*primitive_scale(f) for f in fs if f]
    steps.append(rec)
active=sorted(set(j for f in fs for j,e in enumerate(f.degrees()) if e))
fs.sort(key=lambda f:(f.total_degree(),len(f),str(f)))
out=dict(d);out.update(variables=[names[j] for j in active],equations=list(map(str,fs)),
                      affine_source=a.model,affine_source_variables=names,affine_steps=steps)
path=Path('swarm/X34/runs')/(a.tag+'.json');path.write_text(json.dumps(out,indent=2)+'\n')
print('EXPORTED',path,'vars',len(active),'eqs',len(fs),'steps',len(steps),'seconds',time.time()-start,flush=True)
