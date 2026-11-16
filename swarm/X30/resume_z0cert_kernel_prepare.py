"""Prepare weighted projection bounds and small exact-kernel jobs for Z0.

Reuse the independently verified coordinate scaling to obtain the modular
R012,013 after b=x(y-1)/y. Root shifts expose its guarded/boundary factors.
Every kernel job uses cert_factor_kernel.py with the recorded prefix.
"""
import argparse,gzip,json,math,time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
ap=argparse.ArgumentParser();ap.add_argument('--shift',type=int,default=0);args=ap.parse_args()
base=Path('swarm/X30/runs');start=time.time();prime=32003
prefix='resume_z0cert_shift'+str(args.shift).replace('-','m')
C=fmpq_mpoly_ctx.get(['y','a'],ordering='lex');D=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex')
F=[]
for tag in ['012','013']:
    old=json.load(gzip.open(base/('resume_z0cert_scaled_'+tag+'.json.gz'),'rt'));f=fmpq_mpoly(old['resultant'],C);terms={}
    for m,c in zip(f.monoms(),f.coeffs()):
        assert c.denominator==1
        for k in range(int(m[0])+1):
            v=int(c)*math.comb(int(m[0]),k)*args.shift**(int(m[0])-k)
            if v: key=(0,k,int(m[1]));terms[key]=terms.get(key,0)+v
    g=D.from_dict(terms);F.append(g)
    rec={'source':'resume_z0cert_scaled_'+tag+'.json.gz','shift':args.shift,'resultant':str(g)}
    (base/(prefix+'_minor_'+tag+'.json.gz')).write_bytes(gzip.compress(json.dumps(rec).encode(),mtime=0))

def bound(f,g):
    m,n=int(f.degrees()[2]),int(g.degrees()[2]);N=m+n
    def extremes(f):
        hi={};lo={}
        for mon,c in zip(f.monoms(),f.coeffs()):
            j,k=int(mon[2]),int(mon[1]);hi[j]=max(hi.get(j,-1),k);lo[j]=min(lo.get(j,10**9),k)
        return hi,lo
    fh,fl=extremes(f);gh,gl=extremes(g)
    hi=np.full((N,N),-10**6,dtype=np.int64);lo=np.full((N,N),-10**6,dtype=np.int64)
    for i in range(n):
        for j in range(m+1):
            if m-j in fh:hi[i,i+j]=fh[m-j];lo[i,i+j]=-fl[m-j]
    for i in range(m):
        for j in range(n+1):
            if n-j in gh:hi[n+i,i+j]=gh[n-j];lo[n+i,i+j]=-gl[n-j]
    def dual(W):
        rr,cc=linear_sum_assignment(W,maximize=True);sigma=list(map(int,cc));assert list(rr)==list(range(N));v=[0]*N
        for _ in range(N):
            changed=False
            for i in range(N):
                j0=sigma[i];basevalue=int(W[i,j0]);assert basevalue>-10**5
                for j in range(N):
                    if W[i,j]<=-10**5:continue
                    z=v[j0]+int(W[i,j])-basevalue
                    if v[j]<z:v[j]=z;changed=True
            if not changed:break
        u=[int(W[i,sigma[i]])-v[sigma[i]] for i in range(N)]
        assert all(u[i]+v[j]>=int(W[i,j]) for i in range(N) for j in range(N) if W[i,j]>-10**5)
        return {'value':sum(u)+sum(v),'row_potential':u,'column_potential':v,'assignment':sigma}
    return {'w_degrees':[m,n],'degree_upper':dual(hi),'valuation_lower_negative':dual(lo)}
bb=bound(*F)

old=json.load(open(base/'cert_z0_modx_resultant_012_013_p32003.json'))
O=fmpq_mpoly_ctx.get(['y'],ordering='lex');r=fmpq_mpoly(old['normalized_resultant'],O);cs=[0]*(int(r.degrees()[0])+1)
for m,c in zip(r.monoms(),r.coeffs()):cs[int(m[0])]=int(c)%prime
R=nmod_poly(cs,prime)*nmod_poly([0,1],prime)**old['mod_valuation']
R,rem=divmod(R,nmod_poly([0,1],prime)**641*nmod_poly([-1,1],prime)**1604);assert not rem
linear=nmod_poly([args.shift,1],prime); shifted=nmod_poly([],prime)
for c in reversed(R.coeffs()):shifted=shifted*linear+int(c)
valuation=next(i for i,c in enumerate(shifted.coeffs()) if c)
normalized=shifted//nmod_poly([0,1],prime)**valuation
poly=D.from_dict({(0,i,0):int(c) for i,c in enumerate(normalized.coeffs()) if c})
record={'pairs':['012','013'],'bounds':bb,'prime':prime,'mod_degree':shifted.degree(),'mod_valuation':valuation,
        'normalized_resultant':str(poly),'shift':args.shift,'source':'scaled exact determinant relation',
        'degree_attained':shifted.degree()==bb['degree_upper']['value'],'valuation_attained':valuation==-bb['valuation_lower_negative']['value']}
(base/(prefix+'_mod_resultant_012_013_p32003.json')).write_text(json.dumps(record,indent=2))
print('PREPARED',prefix,'degree',shifted.degree(),'upper',bb['degree_upper']['value'],'highgap',bb['degree_upper']['value']-shifted.degree(),
      'valuation',valuation,'lower',-bb['valuation_lower_negative']['value'],'lowgap',valuation+bb['valuation_lower_negative']['value'],'seconds',time.time()-start,flush=True)
