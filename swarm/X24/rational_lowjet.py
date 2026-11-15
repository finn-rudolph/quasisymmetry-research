"""Build a rational Z5 MHS jet and save it; all arithmetic is exact over Q.

The fixed second jet is shared with core_export.py. No assertion that this
finite jet extends to a field. Use through swarm/sw run X24.
"""
import json
import sys
import time
from fractions import Fraction as Q
import numpy as np
import sympy as sp
sys.path.insert(0,'swarm/M19')
from cart import Cart, Ring

class QRing(Ring):
    def zero(self): return np.zeros(self.n,dtype=object)
    def mul(self,a,b):
        out=self.zero()
        ii=np.flatnonzero(a);jj=np.flatnonzero(b)
        for i in ii:
            mi=self.mons[i]
            for j in jj:
                mj=self.mons[j]
                mm=tuple(mi[k]+mj[k] for k in range(3))
                if sum(mm)<=self.N: out[self.idx[mm]]+=a[i]*b[j]
        return out
    def inverse(self,a):
        # Degreewise exact triangular convolution.
        out=self.zero();out[0]=Q(1)/a[0]
        nz=[i for i in np.flatnonzero(a) if i]
        for k,m in enumerate(self.mons[1:],1):
            v=0
            for i in nz:
                mi=self.mons[i]
                mm=tuple(m[j]-mi[j] for j in range(3))
                if min(mm)>=0: v+=a[i]*out[self.idx[mm]]
            out[k]=-v*out[0]
        return out

def make(L):
    S=Cart(L,p=None,ring=QRing(L));S.dt=object
    return S

def solve(M,b):
    # Fraction-free rational elimination. Free coordinates are set to zero.
    from sympy.polys.matrices import DomainMatrix
    A=sp.Matrix([[sp.Rational(v) for v in row]+[sp.Rational(rhs)] for row,rhs in zip(M,b)])
    rr,piv=DomainMatrix.from_Matrix(A).convert_to(sp.QQ).rref()
    E=rr.to_Matrix();n=M.shape[1]
    assert n not in piv, 'inconsistent affine system'
    ans=np.zeros(n,dtype=object)
    for i,c in enumerate(piv): ans[c]=Q(E[i,n])
    return ans,len(piv)

def main():
    t0=time.time();S=make(5);R=S.R;X=np.zeros(S.nunk,dtype=object)
    generic=len(sys.argv)>1 and sys.argv[1]=='generic'
    pp={(1,0,0):1,(0,1,1):-2,(0,0,2):-1}
    BB=[{(0,1,0):2,(0,0,1):2},{(0,1,0):-1,(0,0,1):2},
        {(0,0,0):1,(1,0,0):1,(0,1,0):2,(0,0,1):1}]
    if generic:
        pp={(1,0,0):1,(2,0,0):1,(1,1,0):2,(0,2,0):3,(1,0,1):-1,(0,1,1):-1,(0,0,2):-1}
        BB=[{(1,0,0):1,(0,1,0):1,(0,0,1):2},
            {(1,0,0):-4,(0,1,0):-2,(0,0,1):2},
            {(0,0,0):1,(1,0,0):1,(0,1,0):2,(0,0,1):1}]
    for i,(name,lev,comp,m) in enumerate(S.cols):
        if lev<=2:
            if name=='p':X[i]=pp.get(R.mons[m],0)
            if name=='B':X[i]=BB[comp].get(R.mons[m],0)
            if name=='c' and lev==1:X[i]=2
            if generic and name=='c' and lev==2:X[i]=1
            if generic and name=='d' and lev==2:X[i]=3
    assert not any(S.residual(X)[S.rowlev<=2])
    for levels in [[3,4],[4,5]]:
        rows=np.flatnonzero(np.isin(S.rowlev,levels));cols=np.flatnonzero(np.isin(S.collev,levels))
        X[cols]=0;r0=S.residual(X)[rows]
        M=np.empty((len(rows),len(cols)),dtype=object)
        for j,c in enumerate(cols):
            Y=X.copy();Y[c]=1;M[:,j]=S.residual(Y)[rows]-r0
        sol,rk=solve(M,-r0);X[cols]=sol
        assert not any(S.residual(X)[S.rowlev<=max(levels)])
        print('Q solve',levels,'matrix',M.shape,'rank',rk,'seconds',round(time.time()-t0,2),flush=True)
    f=S.fields(X);G=S.adv(f['B'],f['F']);gF=S.grad(f['F']);gG=S.grad(G)
    W=gF[0][0]*gG[1][0]-gF[1][0]*gG[0][0]
    data=dict(level=5,values=[str(v) for v in X],G=str(G[0]),W=str(W),
              columns=[list(c[:3])+[list(R.mons[c[3]]) if c[0] in ('B','p') else c[3]] for c in S.cols])
    outpath='swarm/X24/runs/rational_generic_Z5.json' if generic else 'swarm/X24/runs/rational_Z5.json'
    with open(outpath,'w') as out:json.dump(data,out,indent=2)
    print('EXACT Q Z5, G=',G[0],'W=',W,'max coefficient digits=',max(map(len,data['values'])),
          'seconds=',round(time.time()-t0,2),flush=True)

if __name__=='__main__':main()
