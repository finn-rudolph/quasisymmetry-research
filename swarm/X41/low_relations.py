# Last updated 2026-11-22 15:48 by X41 (Codex)
"""Exact bounded-support membership certificates for three observed low relations."""
import json,gzip,time,sys,os
from pathlib import Path
from fractions import Fraction
from flint import nmod_mat,fmpq,fmpq_mat,fmpq_mpoly_ctx,Ordering
from bounded_inverse import parse_specialized,multiplier_monomials
H=Path(__file__).resolve().parent
d=json.load(gzip.open(H/'runs'/'reduced_L11.json.gz','rt'));av=d['par'][2:]
c=fmpq_mpoly_ctx.get(av,ordering=Ordering.lex);z=c.constant(0);o=c.constant(1);a=c.gens()[0]
rr=[r for r in d['residual'] if r['st']<=10]
A=[[parse_specialized(r['r'].get(v,'0'),c,av,Fraction(1),Fraction(6)) for v in ['s1v','nr2','nr3','s0']] for r in rr]
T=[[o,z,z,-(4*a+56)/3],[z,o,z,-o],[z,z,o,-(2*a+13)/3]]
active=[i for i in range(len(av)) if any(f.degrees()[i]>0 for r in A for f in r)]
zero=(0,)*len(av)
pmod=int(os.environ.get('LOW_P','0'))
def cv(x):return int(x.p)%pmod*pow(int(x.q)%pmod,-1,pmod)%pmod if pmod else x
for deg in range(int(sys.argv[1])+1 if len(sys.argv)>1 else 3):
    mons=multiplier_monomials(deg,len(av),active)
    columns=[];labels=set((k,m) for row in T for k,f in enumerate(row) for m in f.to_dict())
    for row in A:
        for shift in mons:
            col={}
            for k,f in enumerate(row):
                for mon,co in f.to_dict().items():
                    key=(k,tuple(e+s for e,s in zip(mon,shift)));col[key]=co;labels.add(key)
            columns.append(col)
    labels=sorted(labels);ix={a:i for i,a in enumerate(labels)};n=len(columns)
    M=nmod_mat(len(labels),n+3,pmod) if pmod else fmpq_mat(len(labels),n+3)
    for j,co in enumerate(columns):
        for lab,x in co.items():M[ix[lab],j]=cv(x)
    for j,row in enumerate(T):
        for k,f in enumerate(row):
            for mon,co in f.to_dict().items():M[ix[(k,mon)],n+j]=cv(co)
    print('D',deg,'matrix',len(labels),n,flush=True);t=time.time();R,r=M.rref();piv=[]
    for i in range(r):piv.append(next(j for j in range(n+3) if R[i,j]))
    print('ranks',sum(j<n for j in piv),r,'seconds',time.time()-t,flush=True)
    if any(j>=n for j in piv):continue
    if pmod:
        print('MODULAR SUPPORT EXISTS',pmod,deg,flush=True);break
    polys=[]
    for target in range(3):
        sol=[fmpq(0)]*n
        for i,j in enumerate(piv):sol[j]=R[i,n+target]
        mult=[c.from_dict({m:sol[q*len(mons)+j] for j,m in enumerate(mons) if sol[q*len(mons)+j]}) for q in range(len(A))]
        for k in range(4):assert sum((f*row[k] for f,row in zip(mult,A)),z)==T[target][k]
        polys.append([str(f) for f in mult])
    out={'degree':deg,'labels':[(r['st'],r['lab']) for r in rr],'targets':[[str(f) for f in r] for r in T],'multipliers':polys}
    p=H/'runs'/'low_relation_certificate.json';p.write_text(json.dumps(out)+'\n');print('VERIFIED',p,p.stat().st_size,flush=True);break
else:print('NO certificate in tested support',flush=True)
