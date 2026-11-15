"""Independent polynomial and archived-center checks, all writes in X13."""
import json,sys
from pathlib import Path
from fractions import Fraction
from math import factorial,comb
import mpmath as mp
import numpy as np
from model import Model,laurent_reduce
sys.path.insert(0,'swarm/M16')
from vj import Stage
sys.path.insert(0,'swarm/X12')
from rational import assemble

def mul(f,g,n):
    out={}
    for a,x in f.items():
        for b,y in g.items():
            m=tuple(a[i]+b[i] for i in range(3))
            if sum(m)<=n:out[m]=out.get(m,0)+x*y
    return {m:v for m,v in out.items() if v}
def der(f,i):
    out={}
    for m,v in f.items():
        if m[i]:mm=list(m);mm[i]-=1;out[tuple(mm)]=v*m[i]
    return out
def add(*fs):
    out={}
    for f in fs:
        for m,v in f.items():out[m]=out.get(m,0)+v
    return out
def lap(f):return add(*(der(der(f,k),k) for k in range(3)))
def fields(S,X):
    free=S.R.harmonic_basis()[2];chi={};u=[{} for _ in range(3)]
    for j,c in enumerate(S.cols):
        if c[0]=='u':u[c[2]][S.R.mons[c[3]]]=X[j];continue
        a,b,z=free[c[2]]
        for i in range(a//2+1):
            for k in range(b//2+1):
                m=(a-2*i,b-2*k,z+2*(i+k))
                fac=Fraction((-1)**(i+k)*comb(i+k,i)*factorial(a)*factorial(b)*factorial(z),
                             factorial(m[0])*factorial(m[1])*factorial(m[2]))
                chi[m]=chi.get(m,0)+X[j]*(mp.mpf(fac.numerator)/fac.denominator)
    return chi,u

def archived():
    mp.mp.dps=100;S,terms,linear=assemble(10);result=[]
    for src in ['swarm/X3/runs/certcenter_decimal.json','swarm/X12/runs/optimized_certificate_center.json']:
        d=json.loads(Path(src).read_text());X=list(map(mp.mpf,d['coefficients']));X+= [mp.mpf(0)]*(S.nunk-len(X))
        E=[mp.mpf(0) for _ in range(S.neq)];E[0]=-1
        for (r,c,u),v in terms.items():E[r]+=mp.mpf(v.numerator)/v.denominator*X[c]*X[u]
        for r,c,v in linear:E[r]+=v*X[c]
        chi,u=fields(S,X);B=[der(chi,i) for i in range(3)]
        F=add(*(mul(v,v,9) for v in B))
        phi=lap(add(*(mul(u[i],der(F,i),8) for i in range(3))))
        b0=[v.get((0,0,0),0) for v in B]
        dot={};br=[{} for _ in range(3)]
        for i,c in enumerate(S.rows):
            if c[1]!=10:continue
            if c[0]=='dot':dot[S.R.mons[c[3]]]=E[i]
            if c[0]=='br':br[c[2]][S.R.mons[c[3]]]=E[i]
        cc=lap(add(*({m:b0[i]*v for m,v in der(dot,i).items()} for i in range(3)),
                   *({m:b0[i]*v for m,v in br[i].items()} for i in range(3))))
        mons=[m for m in S.R.mons if sum(m)==6]
        err=max(abs(phi.get(m,0)-cc.get(m,0)) for m in mons)
        small=max(abs(E[i]) for i,c in enumerate(S.rows) if c[1]<=9)
        large=max(abs(phi.get(m,0)) for m in mons)
        assert small<mp.mpf('1e-70') and err<mp.mpf('1e-65') and large>mp.mpf('1e-10')
        r=dict(source=src,stage9_residual=mp.nstr(small,14),phi6_max=mp.nstr(large,14),
               cubic_vs_cokernel_error=mp.nstr(err,14));result.append(r);print(r,flush=True)
    return result

def exact_checks():
    results=[]
    for prime,local in [(0,False),(32003,False),(0,True)]:
        L=7 if local else 6;M=Model(L,[1,0,0,0,1,0,0],prime=prime,localize=['k3v0'] if local else [])
        for lev in range(3,L+1):
            M.step(lev)
            if local and lev==3:M.fix3([0,7])
        assert not M.eqs
        for lev in range(1,L+1):assert not any(laurent_reduce(v,M.pairs,M.ctx) for v in M.residual(lev)),(prime,local,lev)
        # Independent M16 arithmetic at a rational/integer parameter choice.
        if not local:
            vals={name:1 for name in M.names}
            xx=[f.subs(vals) for f in M.X]
            if prime:
                x=np.array([int(f.coefficient(0)) if f else 0 for f in xx],dtype=np.int64)
                assert not Stage(L,prime).residual(x).any()
            else:
                x=np.array([float(f.coefficient(0)) if f else 0. for f in xx]);assert max(abs(Stage(L).residual(x)))<1e-7
        r=dict(prime=prime,localize=local,stage=L,all_raw_rows_zero=True);results.append(r);print(r,flush=True)
    return results

if __name__=='__main__':
    r=dict(exact=exact_checks(),archives=archived())
    Path('swarm/X13/runs/audit.json').write_text(json.dumps(r,indent=2));print('ALL CHECKS PASSED')
