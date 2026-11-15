"""Exact triangular first-variation elimination in (x,y,p,w).

Every determinant/denominator is saved; no claim about its zero strata is
made by this generic-branch computation. Run via swarm/sw run X30.
"""
import argparse,json,time,gzip,pickle,itertools
from pathlib import Path
import sympy as s
ap=argparse.ArgumentParser()
ap.add_argument('--source',default='swarm/X30/runs/scope_eta_mode2_e1.json')
ap.add_argument('--prefix',default='swarm/X30/runs/normalized_mode2_branch')
ap.add_argument('--max-order',type=int,default=3)
a=ap.parse_args(); start=time.time()
data=json.loads(Path(a.source).read_text())
x,y,p,w,c20,c2c,c31,c33,c40,c42,c44,J,K,Q=s.symbols('x y p w c20 c2c c31 c33 c40 c42 c44 J K Q')
E={n:[] for n in (2,3,4)}
for rec in data['equations']:
    if (rec['key'][3],rec['key'][2]) in ((0,0),(1,1)):
        E[rec['order']].append(s.sympify(rec['equation'],locals={v:s.Symbol(v) for v in data['variables']}))
print('equation counts',{n:len(rr) for n,rr in E.items()},flush=True)
assert [len(E[n]) for n in E]==[2,4,5]
sub={};dets={};pivots={};compat=[]
def save(stage):
    record={'source':a.source,'parameters':['x','y','p','w'],
        'substitutions':{str(k):str(v) for k,v in sub.items()},
        'determinants':{str(k):str(v) for k,v in dets.items()},
        'pivot_rows':pivots,'compatibilities':[str(f) for f in compat],
        'seconds':time.time()-start,'stage':stage}
    encoded=json.dumps(record,indent=2).encode(); blob=gzip.compress(encoded,mtime=0)
    assert len(blob)<2000000
    Path(a.prefix+'_stage%d.json.gz'%stage).write_bytes(blob)
    with gzip.open(a.prefix+'_stage%d.pkl.gz'%stage,'wb') as fp:
        pickle.dump({'sub':sub,'dets':dets,'pivots':pivots,'compat':compat},fp)
    print('saved stage',stage,'compressed bytes',len(blob),'seconds',time.time()-start,flush=True)
for n,unknowns in [(2,[c20,c2c]),(3,[c31,c33,J,K]),(4,[c40,c42,c44,Q])]:
    if n>a.max_order:break
    # High-profile coefficients are linear before substitution; avoid expanding
    # rational lower substitutions in every matrix entry unnecessarily.
    AA,bb=s.linear_eq_to_matrix(E[n],unknowns)
    AA=AA.applyfunc(lambda f:s.factor(f.subs(sub,simultaneous=True)))
    bb=bb.applyfunc(lambda f:s.cancel(f.subs(sub,simultaneous=True)))
    ids=next(ids for ids in itertools.combinations(range(len(E[n])),len(unknowns))
             if s.factor(AA[list(ids),:].det(method='domain-ge'))!=0)
    A=AA[list(ids),:];b=bb[list(ids),:]
    dets[n]=s.factor(A.det(method='domain-ge'));pivots[str(n)]=list(ids)
    print('stage',n,'determinant',dets[n],flush=True)
    sol=A.inv(method='DM')*b
    for u,f in zip(unknowns,sol):
        sub[u]=s.factor(s.cancel(f))
        print('solved',u,'ops',s.count_ops(sub[u]),'den',s.factor(s.denom(sub[u])),flush=True)
    for i in range(len(E[n])):
        res=s.factor(s.cancel((AA[i,:]*s.Matrix([sub[u] for u in unknowns]))[0]-bb[i]))
        if i in ids:assert res==0,(n,i)
        elif res!=0:
            compat.append(res)
            print('compatibility row',i,'ops',s.count_ops(res),'den',s.factor(s.denom(res)),flush=True)
    save(n)
print('COMPLETE',time.time()-start,flush=True)
