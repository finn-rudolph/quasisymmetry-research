"""X3 affine variable projection for vacuum jets; imports M16 read-only.
Sparse quadratic system independently assembled from the monomial definitions.
Stage L is affine in levels > (L+1)/2, NOT > L/2 at odd L.
"""
import sys
sys.path.insert(0,'swarm/M16')
import numpy as np
from scipy.linalg import svd
from vj import Stage
from cont import scales

class SparseStage:
    def __init__(self,L):
        self.S=S=Stage(L); R=S.R
        self.cs,self.rs=scales(S)
        rows={r:i for i,r in enumerate(S.rows)}
        terms={}; linear=[]
        def term(row,c,u,v):
            if v:
                key=(row,c,u); terms[key]=terms.get(key,0.)+v
        for comp in range(3):
            for uc in S.u_cols[comp]:
                m=R.mons[S.cols[uc][3]]
                if m[comp]:
                    n=list(m); n[comp]-=1
                    row=rows.get(('div',sum(m)+1,0,R.idx[tuple(n)]))
                    if row is not None: linear.append((row,uc,m[comp]))
        for cc in S.chi_cols:
            hc=S.cols[cc][2]
            for mi in np.flatnonzero(S.H[:,hc]):
                m=R.mons[mi]; h=S.H[mi,hc]
                for comp in range(3):
                    if not m[comp]: continue
                    bm=list(m); bm[comp]-=1; bv=h*m[comp]
                    for uc in S.u_cols[comp]:
                        um=R.mons[S.cols[uc][3]]
                        dm=tuple(bm[j]+um[j] for j in range(3)); lev=sum(dm)+1
                        if lev<=L: term(rows[('dot',lev,0,R.idx[dm])],cc,uc,bv)
                    for adv in range(3):
                        if bm[adv]:
                            hm=bm.copy(); hm[adv]-=1
                            for uc in S.u_cols[adv]:
                                um=R.mons[S.cols[uc][3]]
                                dm=tuple(hm[j]+um[j] for j in range(3)); lev=sum(dm)+2
                                if lev<=L: term(rows[('br',lev,comp,R.idx[dm])],cc,uc,bv*bm[adv])
                    for target in range(3):
                        for uc in S.u_cols[target]:
                            um=list(R.mons[S.cols[uc][3]])
                            if not um[comp]: continue
                            uv=um[comp]; um[comp]-=1
                            dm=tuple(bm[j]+um[j] for j in range(3)); lev=sum(dm)+2
                            if lev<=L: term(rows[('br',lev,target,R.idx[dm])],cc,uc,-bv*uv)
        terms={k:v for k,v in terms.items() if v}
        key=np.array(list(terms)); self.ri,self.ci,self.ui=key.T
        self.val=np.array(list(terms.values()))*self.rs[self.ri]*self.cs[self.ci]*self.cs[self.ui]
        lin=np.array(linear); self.lr,self.lc=lin[:,:2].astype(int).T
        self.lv=lin[:,2]*self.rs[self.lr]*self.cs[self.lc]
        self.constant=np.zeros(S.neq); self.constant[0]=-1
    def residual(self,z):
        f=np.bincount(self.ri,weights=self.val*z[self.ci]*z[self.ui],minlength=self.S.neq)
        f+=np.bincount(self.lr,weights=self.lv*z[self.lc],minlength=self.S.neq)
        return f+self.constant
    def jacobian(self,z):
        J=np.zeros((self.S.neq,self.S.nunk))
        np.add.at(J,(self.ri,self.ci),self.val*z[self.ui])
        np.add.at(J,(self.ri,self.ui),self.val*z[self.ci])
        np.add.at(J,(self.lr,self.lc),self.lv)
        return J
    def hessian(self,r):
        H=np.zeros((self.S.nunk,self.S.nunk)); v=self.val*r[self.ri]
        np.add.at(H,(self.ci,self.ui),v); np.add.at(H,(self.ui,self.ci),v)
        return H

class Reduced:
    def __init__(self,L,X,fixed1=True,cut=1e-11):
        self.Q=Q=SparseStage(L); self.S=S=Q.S; self.cut=cut
        self.high=S.collev>(L+1)//2
        self.low=~self.high
        if fixed1:self.low &= S.collev>1
        self.z0=X/Q.cs; self.z0[self.high]=0
        self.last=None
    def evaluate(self,y,derivative=True):
        Q=self.Q; z=self.z0.copy(); z[self.low]=y
        b=Q.residual(z); J=Q.jacobian(z); A=J[:,self.high]
        U,s,Vt=svd(A,full_matrices=False,check_finite=False,lapack_driver='gesdd')
        k=np.count_nonzero(s>self.cut*s[0]); U=U[:,:k]; Vt=Vt[:k]; s=s[:k]
        Ap=(Vt.T/s)@U.T
        z[self.high]=-Ap@b
        r=Q.residual(z)
        if derivative:
            Jl=Q.jacobian(z)[:,self.low]
            H=Q.hessian(r)[np.ix_(self.high,self.low)]
            D=Jl-U@(U.T@Jl)-Ap.T@H
        else:D=None
        self.last=(z,r,D,k,float(s[-1]/s[0]))
        return r,D

def normalize(S,X):
    chi,u=S.fields(X); R=S.R
    b=np.linalg.norm([R.d(chi,k)[0] for k in range(3)])
    X=S.pack(chi/b,[v*b for v in u]); chi,_=S.fields(X)
    H=np.array([[R.d(R.d(chi,i),j)[0] for j in range(3)] for i in range(3)])
    h=np.linalg.norm(H)
    return X*h**(1.-S.collev)

class LowMetrics:
    """Polynomial base-point invariants, with complex-step derivatives supported."""
    def __init__(self,Q):
        S=Q.S; R=S.R; n=S.nunk
        self.b=np.zeros((3,n)); self.h=np.zeros((9,n)); self.t=np.zeros((27,n)); self.g=np.zeros((9,n))
        for j,c in enumerate(S.cols):
            if c[1]>3:continue
            if c[0]=='chi':
                v=S.H[:,c[2]]*Q.cs[j]
                for i in range(3):
                    vi=R.d(v,i); self.b[i,j]=vi[0]
                    for k in range(3):
                        vik=R.d(vi,k); self.h[3*i+k,j]=vik[0]
                        for l in range(3):self.t[9*i+3*k+l,j]=R.d(vik,l)[0]
            elif c[1]==2:
                m=R.mons[c[3]]; k=m.index(1); self.g[3*c[2]+k,j]=Q.cs[j]
    def values(self,z):
        b=self.b@z; H=(self.h@z).reshape(3,3); T=(self.t@z).reshape(3,3,3)
        gu=(self.g@z).reshape(3,3); St=(gu+gu.T)/2
        gF=2*H@b; G=b@gF
        gG=4*H@H@b+2*np.einsum('ijk,j,k->i',T,b,b)
        e=np.cross(gF,gG)
        return np.array([np.sqrt(np.sum(H*H)),np.sqrt(np.sum(St*St)),G,np.sqrt(e@e)])
    def jac(self,z,sel):
        ans=[]
        for j in np.flatnonzero(sel):
            zz=z.astype(complex); zz[j]+=1e-25j
            ans.append(np.imag(self.values(zz))/1e-25)
        return np.array(ans).T
