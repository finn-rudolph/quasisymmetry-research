"""Center the eliminated variable at a common root to tighten local bounds."""
import argparse,gzip,json,math,time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--shift',type=int,required=True);ap.add_argument('--center',required=True);args=ap.parse_args()
b=Path('swarm/X30/runs');start=time.time();src='resume_z0cert_shift'+str(args.shift).replace('-','m');prefix=src+'_center'+args.center.replace('/','d').replace('-','m');C=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex');center=fmpq(args.center);linear=fmpq_poly([center,1]);F=[];scalars=[]
for tag in ['012','013']:
    d=json.load(gzip.open(b/(src+'_minor_'+tag+'.json.gz'),'rt'));f=fmpq_mpoly(d['resultant'],C);groups={}
    for m,c in zip(f.monoms(),f.coeffs()):groups.setdefault(int(m[1]),{})[int(m[2])]=c
    terms={}
    for exponent,cs in groups.items():
        h=fmpq_poly([])
        for k in range(max(cs),-1,-1):h=h*linear+cs.get(k,0)
        for k,c in enumerate(h.coeffs()):
            if c:terms[(0,exponent,k)]=c
    den=math.lcm(*(int(c.denominator) for c in terms.values()));content=math.gcd(*(abs(int(c*den)) for c in terms.values()));scalar=fmpq(den,content)
    g=C.from_dict({m:c*scalar for m,c in terms.items()});assert all(c.denominator==1 for c in g.coeffs());F.append(g);scalars.append(scalar)
    rec={'source':src+'_minor_'+tag+'.json.gz','center':str(center),'integer_multiplier':str(scalar),'resultant':str(g)}
    (b/(prefix+'_minor_'+tag+'.json.gz')).write_bytes(gzip.compress(json.dumps(rec).encode(),mtime=0))
def extrema(f):
    hi={};lo={}
    for m,c in zip(f.monoms(),f.coeffs()):
        j,k=int(m[2]),int(m[1]);hi[j]=max(hi.get(j,-1),k);lo[j]=min(lo.get(j,10**9),k)
    return hi,lo
m,n=[int(f.degrees()[2]) for f in F];N=m+n;hi=np.full((N,N),-10**6,dtype=np.int64);lo=hi.copy();fh,fl=extrema(F[0]);gh,gl=extrema(F[1])
for i in range(n):
    for j in range(m+1):
        if m-j in fh:hi[i,i+j]=fh[m-j];lo[i,i+j]=-fl[m-j]
for i in range(m):
    for j in range(n+1):
        if n-j in gh:hi[n+i,i+j]=gh[n-j];lo[n+i,i+j]=-gl[n-j]
def dual(W):
    rr,cc=linear_sum_assignment(W,maximize=True);sigma=list(map(int,cc));v=[0]*N
    for _ in range(N):
        changed=False
        for i in range(N):
            j0=sigma[i];w=int(W[i,j0]);assert w>-10**5
            for j in range(N):
                if W[i,j]<=-10**5:continue
                z=v[j0]+int(W[i,j])-w
                if v[j]<z:v[j]=z;changed=True
        if not changed:break
    u=[int(W[i,sigma[i]])-v[sigma[i]] for i in range(N)];assert all(u[i]+v[j]>=int(W[i,j]) for i in range(N) for j in range(N) if W[i,j]>-10**5)
    return {'value':sum(u)+sum(v),'row_potential':u,'column_potential':v,'assignment':sigma}
old=json.load(open(b/(src+'_mod_resultant_012_013_p32003.json')));prime=old['prime'];scale=scalars[0]**n*scalars[1]**m;sm=int(scale.numerator)%prime*pow(int(scale.denominator)%prime,-1,prime)%prime;assert sm
R=fmpq_mpoly(old['normalized_resultant'],C);R=C.from_dict({tuple(mon):(int(c)*sm)%prime for mon,c in zip(R.monoms(),R.coeffs())})
rec=dict(old);rec['bounds']={'w_degrees':[m,n],'degree_upper':dual(hi),'valuation_lower_negative':dual(lo)};rec['normalized_resultant']=str(R);rec['center']=str(center);rec['resultant_multiplier']=str(scale)
(b/(prefix+'_mod_resultant_012_013_p32003.json')).write_text(json.dumps(rec,indent=2))
print('CENTERED',prefix,'valuation',old['mod_valuation'],'lower',-rec['bounds']['valuation_lower_negative']['value'],'gap',old['mod_valuation']+rec['bounds']['valuation_lower_negative']['value'],'seconds',time.time()-start,flush=True)
