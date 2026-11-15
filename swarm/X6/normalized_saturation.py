"""Explicit saturated-image columns for A8 with direction B(0)=e_z.
This replaces curve defects with a fixed polynomial source in divergence rows.
"""
import pickle,sys
import numpy as np
import sympy as s
from reduced_top import a,b,p,q,r,t,c,d,params
sys.path.insert(0,'swarm/M8')
from zj import P,Layout,inv_mod,S3,build

def normalized(B):
    # This helper uses the fixed GS base B0=(-1,2,2), norm3.
    H=np.array([[2,2,-1],[2,-1,2],[-1,2,2]],dtype=np.int64)*inv_mod(3)%P
    n=B[0].n; xx=[S3.var(j,n) for j in range(3)]
    yy=[sum((xx[j]*int(H[i,j]) for j in range(3)),S3.const(0,n)) for i in range(3)]
    bc=[bi.comp(yy) for bi in B]
    br=[sum((bc[i]*int(H[i,j]) for i in range(3)),S3.const(0,n)) for j in range(3)]
    zi=br[2].inv();out=[bi*zi for bi in br]
    assert [int(v.a[0,0,0])%P for v in out]==[0,0,1]
    return out

def saturated_columns(B,lay=None):
    lay=lay or Layout(8)
    obj=pickle.load(open('swarm/X6/runs/saturation.pkl','rb'))
    def co(comp,mon):return int(B[comp].a[mon])%P
    sub={a:co(0,(0,0,1)),b:co(1,(0,0,1)),p:co(0,(1,0,0)),q:co(0,(0,1,0)),r:co(1,(1,0,0)),t:co(1,(0,1,0))}
    ms=[(2,0,0),(1,1,0),(0,2,0),(1,0,1),(0,1,1),(0,0,2)]
    for j,m in enumerate(ms):sub[c[j]]=co(0,m);sub[d[j]]=co(1,m)
    den=((sub[p]-sub[t])**2+(sub[q]+sub[r])**2)%P
    def evaluate(mat):
        vals=mat.subs(sub)
        return np.array([[int(s.numer(v))%P*inv_mod(int(s.denom(v)))%P for v in vals.row(i)] for i in range(vals.rows)],dtype=np.int64)
    if den:
        fn=obj['F'].applyfunc(lambda v:s.cancel(((p-t)**2+(q+r)**2)*v))
        F=evaluate(fn)*inv_mod(den)%P
        G=np.vstack([np.eye(10,dtype=np.int64),F])
    else:
        from fast_limits import ker
        D=pickle.load(open('swarm/X6/runs/shear_saturation.pkl','rb'))
        G=ker(evaluate(D))
        assert G.shape==(14,10)
    W=np.zeros((lay.nrow,16),dtype=np.int64)
    def source(mon,vec):
        mo=(mon[0],mon[1],mon[2]+2); row=3*lay.nr1+lay.rtab[mo]
        W[row]=(-vec*inv_mod((mon[2]+1)*(mon[2]+2)))%P
    # rho block, degree4 compatibility -> degree6 divergence.
    for j in range(5):
        vec=np.zeros(16,dtype=np.int64);vec[:10]=G[j];source((j,4-j,0),vec)
    # eta block is H's z^1 coefficient.
    for j in range(5):
        vec=np.zeros(16,dtype=np.int64);vec[:10]=G[5+j];source((j,4-j,1),vec)
    for j in range(4):
        vec=np.zeros(16,dtype=np.int64);vec[:10]=G[10+j];source((j,3-j,2),vec)
    # Arbitrary z-free lower compatibility.
    for j in range(6):
        vec=np.zeros(16,dtype=np.int64);vec[10+j]=1;source((j,5-j,0),vec)
    return W
