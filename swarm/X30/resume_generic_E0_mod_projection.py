"""Exact modular E0 main projection and exact support/assignment bounds.

This forecasts a rational resultant certificate; modular factors alone
do not classify the characteristic-zero zero set. Run via sw X30.
"""
import argparse,gzip,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq_mpoly,fmpq_mpoly_ctx,fmpz_mod_mpoly_ctx,nmod_poly
ap=argparse.ArgumentParser();ap.add_argument('--pairs',default='01,12,13,14,23')
ap.add_argument('--prime',type=int,default=32003);a=ap.parse_args();t=time.time();base=Path('swarm/X30/runs')
d=json.loads(gzip.decompress((base/'resume_generic_E0module.json.gz').read_bytes()))
Q=fmpq_mpoly_ctx.get(('x','y'),ordering='lex');C=fmpz_mod_mpoly_ctx.get(('x','y'),a.prime,ordering='lex')
fs=[fmpq_mpoly(rec['poly'],Q) for rec in d['minors']]
fs.extend([fs[1]+fs[2],fs[3]+fs[4]])
def modular(f):
    return C.from_dict({m:int(c.p)%a.prime*pow(int(c.q),-1,a.prime)%a.prime for m,c in f.to_dict().items()})
def certificate(W):
    N=len(W);r,c=linear_sum_assignment(W,maximize=True);sigma=list(map(int,c))
    assert list(r)==list(range(N)) and all(W[i,sigma[i]]>-10**5 for i in range(N))
    v=[0]*N
    for _ in range(N):
        changed=False
        for i in range(N):
            k=sigma[i];aik=int(W[i,k])
            for j in range(N):
                if W[i,j]<-10**5:continue
                lower=v[k]+int(W[i,j])-aik
                if v[j]<lower:v[j]=lower;changed=True
        if not changed:break
    u=[int(W[i,sigma[i]])-v[sigma[i]] for i in range(N)]
    assert all(u[i]+v[j]>=int(W[i,j]) for i in range(N) for j in range(N) if W[i,j]>-10**5)
    value=sum(u)+sum(v);assert value==sum(int(W[i,sigma[i]]) for i in range(N))
    return {'value':value,'assignment':sigma,'row_potential':u,'column_potential':v}
def bounds(f,g):
    m,n=int(f.degrees()[0]),int(g.degrees()[0]);N=m+n
    hi=np.full((N,N),-10**6,dtype=np.int64);lo=np.full((N,N),-10**6,dtype=np.int64)
    for offset,repeat,degree,poly in [(0,n,m,f),(n,m,n,g)]:
        highs={};lows={}
        for ex,c in poly.to_dict().items():
            j,k=map(int,ex);highs[j]=max(highs.get(j,-1),k);lows[j]=min(lows.get(j,10**6),k)
        for i in range(repeat):
            for j in range(degree+1):
                if degree-j in highs:
                    hi[offset+i,i+j]=highs[degree-j];lo[offset+i,i+j]=-lows[degree-j]
    return {'x_degrees':[m,n],'size':N,'degree_upper':certificate(hi),'negative_valuation_lower':certificate(lo)}
records=[];common=None
for pair in a.pairs.split(','):
    i,j=map(int,pair);gcd=fs[i].gcd(fs[j]);gd=list(map(int,gcd.degrees()))
    if int(gcd.total_degree())>0:
        rec={'pair':pair,'nontrivial_exact_pair_gcd_degrees':gd,'gcd':str(gcd)};records.append(rec)
        print('PAIR_GCD_NONTRIVIAL',pair,gd,flush=True);continue
    bb=bounds(fs[i],fs[j]);f,g=modular(fs[i]),modular(fs[j])
    assert list(map(int,f.degrees()))==list(map(int,fs[i].degrees()))
    assert list(map(int,g.degrees()))==list(map(int,fs[j].degrees()))
    R=f.resultant(g,'x');assert R
    degree=int(R.degrees()[1]);valuation=min(int(m[1]) for m in R.to_dict())
    coefficients=[0]*(degree+1)
    for m,c in R.to_dict().items():assert m[0]==0;coefficients[int(m[1])]=int(c)
    H=nmod_poly(coefficients[valuation:],a.prime)
    common=H if common is None else common.gcd(H)
    rec={'pair':pair,'bounds':bb,'mod_degree':degree,'mod_valuation':valuation,
         'degree_gap':bb['degree_upper']['value']-degree,
         'valuation_gap':valuation+bb['negative_valuation_lower']['value'],
         'raw_resultant_ascending':coefficients,'seconds':time.time()-t}
    records.append(rec)
    (base/('resume_generic_E0_mod_'+pair+'_p'+str(a.prime)+'.json')).write_text(json.dumps(rec,indent=2))
    print('PROJECTED',pair,'degree',degree,'highgap',rec['degree_gap'],'valuation',valuation,
          'lowgap',rec['valuation_gap'],'common_degree',common.degree(),'seconds',time.time()-t,flush=True)
    summary={'source':'resume_generic_E0module.json.gz','prime':a.prime,
             'combination_definitions':{'5':'minor1+minor2','6':'minor3+minor4'},
             'records':[{k:v for k,v in r.items() if k!='raw_resultant_ascending'} for r in records],
             'common_normalized_mod_ascending':list(map(int,common.coeffs())),
             'evidence':'exact finite-field resultants plus exact Q support bounds; Q degree/valuation cancellations not yet certified'}
    (base/'resume_generic_E0_mod_projection.json').write_text(json.dumps(summary,indent=2))
if common is not None:
    residual=common;removed=[]
    for unit in [nmod_poly([-1,1],a.prime),nmod_poly([-2,5],a.prime)]:
        k=0
        while residual:
            q,r=divmod(residual,unit)
            if r:break
            residual=q;k+=1
        removed.append(k)
    factors=residual.factor()
    summary.update(guard_multiplicities_y1_y2over5=removed,remaining_degree=residual.degree(),
                   remaining_ascending=list(map(int,residual.coeffs())),
                   remaining_factors=[{'degree':int(f.degree()),'power':int(e),'ascending':list(map(int,f.coeffs()))} for f,e in factors[1]],
                   seconds=time.time()-t)
    (base/'resume_generic_E0_mod_projection.json').write_text(json.dumps(summary,indent=2))
    print('FINAL_REMAINDER',residual.degree(),[(int(f.degree()),int(e)) for f,e in factors[1]],time.time()-t,flush=True)
else:
    summary={'source':'resume_generic_E0module.json.gz','prime':a.prime,'records':records,
             'complete':False,'status':'all chosen pairs have nontrivial exact common factors',
             'combination_definitions':{'5':'minor1+minor2','6':'minor3+minor4'},'seconds':time.time()-t}
    (base/'resume_generic_E0_mod_projection.json').write_text(json.dumps(summary,indent=2))
    print('NO_NONZERO_PROJECTION',time.time()-t,flush=True)
