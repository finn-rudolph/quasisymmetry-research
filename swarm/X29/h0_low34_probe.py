"""Small necessary low-coordinate subsystem and bounded Macaulay rank tests.
No Groebner solver, no characteristic-zero inference from modular ranks.
"""
import json,time
from pathlib import Path
from flint import nmod_mpoly,nmod_mpoly_ctx,nmod_mat
start=time.time();prime=32003
path=Path('swarm/X29/runs/h0_Wm2_p32003.json');d=json.loads(path.read_text())
names=d['variables'];C=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
fs=[nmod_mpoly(s,C) for s in d['equations']]
chosen=[]
for i,f in enumerate(fs):
    act=[n for n,v in zip(names,f.degrees()) if v>0]
    if all(n.startswith(('k3','k4')) for n in act):chosen.append(i)
lowvars=[n for n in names if n.startswith(('k3','k4'))]
CC=nmod_mpoly_ctx.get(lowvars,prime,ordering='degrevlex')
ff=[nmod_mpoly(str(fs[i]),CC) for i in chosen]
# Remove exact scalar duplicates only; preserve necessity without new guards.
unique={}
for source,f in zip(chosen,ff):
    lead=next(iter(f.to_dict().values())); norm=f*pow(int(lead),-1,prime)
    unique.setdefault(str(norm),(source,norm))
chosen=[s for s,f in unique.values()];ff=[f for s,f in unique.values()]
model=dict(prime=prime,variables=lowvars,equations=list(map(str,ff)),ranktwo='-2',
           necessary_subsystem=True,source=str(path),source_equation_indices=chosen,
           scope='Necessary low-coordinate equations only; nonunit does not prove the full model solvable')
Path('swarm/X29/runs/h0_Wm2_low34_p32003.json').write_text(json.dumps(model,indent=2))
def monomials(n,d):
    if n==0:
        yield ();return
    if n==1:
        for k in range(d+1):yield(k,)
        return
    for k in range(d+1):
        for tail in monomials(n-1,d-k):yield(k,)+tail
rows=[]
for degree in (4,5,6,7):
    products=[]
    for f in ff:
        deg=int(f.total_degree())
        if deg>degree:continue
        for m in monomials(len(lowvars),degree-deg):
            products.append({tuple(a+b for a,b in zip(mon,m)):int(c) for mon,c in f.to_dict().items()})
    mons=sorted(set().union(*(set(p) for p in products),{(0,)*len(lowvars)}))
    if len(products)>1600 or len(mons)>1600:
        rows.append(dict(total_degree=degree,rows=len(products),columns=len(mons),result='explicit size cap'))
        break
    A=[[p.get(m,0) for m in mons] for p in products]
    rank=nmod_mat(A,prime).rank()
    target=[int(m==(0,)*len(lowvars)) for m in mons]
    aug=nmod_mat(A+[target],prime).rank()
    rec=dict(total_degree=degree,rows=len(products),columns=len(mons),rank=rank,rank_with_one=aug,
             constant_in_macaulay_span=(rank==aug))
    rows.append(rec);print(rec,flush=True)
    if rank==aug:break
result=dict(source=str(path),necessary_subsystem_equations=len(ff),variables=lowvars,
            tests=rows,seconds=time.time()-start)
point={name:0 for name in lowvars};point['k4v1']=1;point['k4v2']=(-43*pow(3,-1,prime))%prime
values=[point[n] for n in lowvars]
assert not any(f(*values) for f in ff)
cubics=[f for f in ff if int(f.total_degree())==3]
assert len(cubics)==2
base=[]
for f in cubics:
    for m in monomials(len(lowvars),1):
        base.append({tuple(a+b for a,b in zip(mon,m)):int(c) for mon,c in f.to_dict().items()})
allmons=sorted(set().union(*(set(p) for p in base),*(set(f.to_dict()) for f in ff)))
AA=[[p.get(m,0) for m in allmons] for p in base]
base_rank=nmod_mat(AA,prime).rank()
extra=[[int(f.to_dict().get(m,0)) for m in allmons] for f in ff]
assert nmod_mat(AA+extra,prime).rank()==base_rank==14
result['entire_low34_subsystem_generated_by_two_cubics']=True
result['cubic_multiplier_degree_needed']=1
result['known_prime_field_point']=point
print('ALL LOW34 ROWS ARE DEGREE1 MULTIPLES OF TWO CUBICS; KNOWN POINT PASSES',flush=True)
Path('swarm/X29/runs/h0_Wm2_low34_probe.json').write_text(json.dumps(result,indent=2))
print('DONE',time.time()-start,flush=True)
