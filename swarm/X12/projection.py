"""Exact constant compatibility operator, preserving the old weighted objective.
Only canonical B0=e_z. See compatibility.md; no level10 variable enters Phi.
"""
import numpy as np
from scipy.linalg import qr
from flint import arb,arb_mat

def sub(A,rows,cols):return arb_mat([[A[int(i),int(j)] for j in cols] for i in rows])
def col(x):return arb_mat([[v] for v in x])
def upper(A):return max(float(abs(A[i,j]).upper()) for i in range(A.nrows()) for j in range(A.ncols()))

def cholesky(A):
    n=A.nrows();L=arb_mat(n,n)
    for i in range(n):
        for j in range(i+1):
            v=A[i,j]-sum(L[i,k]*L[j,k] for k in range(j))
            L[i,j]=v.sqrt() if i==j else v/L[j,j]
    assert upper(L*L.transpose()-A)<1e-50
    return L

class Explicit:
    def __init__(self,S,Q,J):
        self.rows=np.flatnonzero(S.rowlev==10).tolist();self.top=np.flatnonzero(S.collev==10).tolist()
        mons=S.R.mons;p7=[m for m in mons if sum(m)==7];p6=[m for m in mons if sum(m)==6]
        i7={m:i for i,m in enumerate(p7)};i6={m:i for i,m in enumerate(p6)}
        Sy=np.zeros((36,235),int);C=np.zeros((28,235),int)
        for j,r in enumerate(self.rows):
            name,lev,comp,mi=S.rows[r];m=mons[mi]
            axis=comp if name=='br' else 2
            if name in ('br','div') and m[axis]:
                n=list(m);n[axis]-=1;Sy[i7[tuple(n)],j]+=m[axis]
            if name=='dot' or (name=='br' and comp==2):
                n=list(m);v=1
                if name=='dot':v=n[2];n[2]-=1
                if v:
                    for k in range(3):
                        if n[k]>=2:
                            mm=n.copy();mm[k]-=2;C[i6[tuple(mm)],j]+=v*n[k]*(n[k]-1)
        self.C=arb_mat(C.tolist());self.T=arb_mat(np.vstack([Sy,C]).tolist())
        self.d2=[1/arb(float(Q.rs[i]))**2 for i in self.rows]
        self.TD=arb_mat([[self.T[i,j]*self.d2[j] for j in range(235)] for i in range(64)])
        self.GI=(self.TD*self.T.transpose()).inv()
        H=sub(self.GI,range(36,64),range(36,64));self.R=cholesky(H).transpose()*self.C
        self.Rfloat=np.array([[float(self.R[i,j].mid()) for j in range(235)] for i in range(28)])
        A=J[np.ix_(self.rows,self.top)];_,_,p=qr(A,pivoting=True,mode='economic');self.liftcols=np.array(self.top)[p[:171]].tolist()
        _,_,p=qr(A[:,p[:171]].T,pivoting=True,mode='economic');self.liftrows=np.array(self.rows)[p[:171]].tolist();self.liftlocal=p[:171].tolist()
    def values(self,F,J):
        f=self.R*col([F[i] for i in self.rows])
        return f,self.R*sub(J,self.rows,range(J.ncols()))
    def rowweights(self,r):return self.R.transpose()*r
    def lift(self,P,c):
        if 'lifted' in c:return c['lifted']
        F,J=P.equations(c['x'],True);f=col([F[i] for i in self.rows]);phi=self.C*f
        rhs=col([arb(0)]*36+[phi[i,0] for i in range(28)])
        target=self.TD.transpose()*self.GI*rhs
        diff=target-f;step=sub(J,self.liftrows,self.liftcols).solve(sub(diff,self.liftlocal,[0]))
        x=c['x'].copy()
        for k,i in enumerate(self.liftcols):x[i]=(x[i]+step[k,0]).mid()
        F,_=P.equations(x);r=col([F[i]*arb(float(P.Q.rs[i])) for i in self.rows])
        res=(r.transpose()*r)[0,0].sqrt();defect=float(abs(res-c['res']).upper())
        assert defect<1e-35,('explicit/full residual mismatch',defect)
        out=c.copy();out['x']=x;out['raw']=max(abs(v).upper() for v in F);out['lift_residual']=str(res);out['lift_defect']=defect
        c['lifted']=out
        return out
