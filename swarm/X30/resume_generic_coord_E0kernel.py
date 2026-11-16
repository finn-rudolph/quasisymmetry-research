"""Prepare exact low-valuation kernel inputs for one preserved E0 projection."""
import argparse,gzip,json,math,time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
ap=argparse.ArgumentParser();ap.add_argument('--pair',default='13');ap.add_argument('--shift',default='0');args=ap.parse_args();start=time.time();b=Path('swarm/X30/runs')
d=json.load(gzip.open(b/'resume_generic_E0module.json.gz','rt'));old=json.load(open(b/('resume_generic_E0_mod_'+args.pair+'_p32003.json')))
O=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');C=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex');shift=fmpq(args.shift);lin=fmpq_poly([shift,1]);prefix='resume_generic_coord_E0r'+args.pair+'_shift'+args.shift.replace('/','d').replace('-','m');F=[];scales=[]
for tag,index in zip(['0','1'],map(int,args.pair)):
    f=fmpq_mpoly(d['minors'][index]['poly'],O);groups={}
    for mon,c in zip(f.monoms(),f.coeffs()):groups.setdefault(int(mon[0]),{})[int(mon[1])]=c
    terms={}
    for exponent,cs in groups.items():
        z=fmpq_poly([])
        for k in range(max(cs),-1,-1):z=z*lin+cs.get(k,0)
        for k,c in enumerate(z.coeffs()):
            if c:terms[(0,k,exponent)]=c
    den=math.lcm(*(int(c.denominator) for c in terms.values()));content=math.gcd(*(abs(int(c*den)) for c in terms.values()));scale=fmpq(den,content)
    g=C.from_dict({m:c*scale for m,c in terms.items()});assert all(c.denominator==1 for c in g.coeffs());F.append(g);scales.append(scale)
    rec={'source':'resume_generic_E0module.json.gz','minor_index':index,'shift':str(shift),'integer_multiplier':str(scale),'resultant':str(g)}
    (b/(prefix+'_minor_'+tag+'.json.gz')).write_bytes(gzip.compress(json.dumps(rec).encode(),mtime=0))
def extremes(f):
    hi={};lo={}
    for mon,c in zip(f.monoms(),f.coeffs()):j,k=int(mon[2]),int(mon[1]);hi[j]=max(hi.get(j,-1),k);lo[j]=min(lo.get(j,10**9),k)
    return hi,lo
m,n=[int(f.degrees()[2]) for f in F];N=m+n;hi=np.full((N,N),-10**6,dtype=np.int64);lo=hi.copy();fh,fl=extremes(F[0]);gh,gl=extremes(F[1])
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
prime=32003;R=nmod_poly(old['raw_resultant_ascending'],prime);sm=int(shift.numerator)%prime*pow(int(shift.denominator),-1,prime)%prime;linear=nmod_poly([sm,1],prime);RR=nmod_poly([],prime)
for c in reversed(R.coeffs()):RR=RR*linear+int(c)
scale=scales[0]**n*scales[1]**m;RR*=int(scale.numerator)%prime*pow(int(scale.denominator),-1,prime)%prime
val=next(i for i,c in enumerate(RR.coeffs()) if c);normal=RR//nmod_poly([0,1],prime)**val;norm=C.from_dict({(0,i,0):int(c) for i,c in enumerate(normal.coeffs()) if c})
rec={'pairs':['0','1'],'prime':prime,'bounds':{'w_degrees':[m,n],'degree_upper':dual(hi),'valuation_lower_negative':dual(lo)},'mod_degree':RR.degree(),'mod_valuation':val,'normalized_resultant':str(norm),'source_pair':args.pair,'shift':str(shift)}
(b/(prefix+'_mod_resultant_0_1_p32003.json')).write_text(json.dumps(rec,indent=2))
print('E0_KERNEL_PREP',prefix,'size',N,'degree',RR.degree(),'highgap',rec['bounds']['degree_upper']['value']-RR.degree(),'valuation',val,'lowgap',val+rec['bounds']['valuation_lower_negative']['value'],'seconds',time.time()-start,flush=True)
