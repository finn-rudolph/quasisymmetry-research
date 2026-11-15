"""Magnetic-field-only Euclidean Killing test directly in the chart.

Build the six columns of [a+omega cross X,B] in chart coordinates. This avoids
the false local equivalence between a regular (p,b,e) chart and no symmetry of B.
"""
import argparse
from chart_seed import *

def defect(y,N=11,rho=.3):
    S=mk(6,rho,free=True);So=mk(N,rho,free=True)
    y=rescale(So,y,S);T=Algebra(S.A)
    X,_,_,_=S.unpack(jnp.asarray(y));X=np.asarray(X)
    d=S.parts(jnp.asarray(y));B=np.asarray(d['B'])
    xq=np.asarray(d['Xq']);idt=T.inv(np.asarray(d['Delta']))
    gq=[[T.mul(a,idt) for a in vec] for vec in [T.cross(xq[1],xq[2]),T.cross(xq[2],xq[0]),T.cross(xq[0],xq[1])]]
    db=[[sum(T.mul(T.d(B[k],i),gq[i][j]) for i in range(3)) for j in range(3)] for k in range(3)]
    columns=[]
    for j in range(3):columns.append(np.array([db[k][j] for k in range(3)]))
    for j in range(3):
        w=[T.c(float(i==j)) for i in range(3)]
        K=T.cross(w,X);wB=T.cross(w,B)
        columns.append(np.array([sum(T.mul(K[i],db[k][i]) for i in range(3))-wB[k] for k in range(3)]))
    result={}
    for degree in [1,2,3,4]:
        J=np.column_stack([c[:,S.A.deg<=degree].ravel() for c in columns])
        result[degree]=np.linalg.svd(J,compute_uv=False)
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('file');ap.add_argument('--N',type=int,default=11);args=ap.parse_args()
    for k,sv in defect(load_vec(args.file),args.N).items():print('Killing B degree',k,'sv',sv,'ratio',sv[-1]/sv[0],flush=True)
