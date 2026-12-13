"""Unbounded x at infinity for 0<a<=1."""
from fast_faces import *
from pole import blocks,faces
c=sy.Symbol("c")
def val(r,f,ar,cr):
    env=dict(k=1,ki=1,x=ar*Y,nu=n,ni=1/n,pp=2+2*sy.Symbol("b02")-4*sy.Symbol("b20")-d)
    P=(ar+1)*Y
    T=t
    for i in range(4):
        env[f'P{i}']=P
        env[f'T{i}']=T
        P*=(i+1)*ar*Y
        T*=(cr+i*ar)*Y
    return coeff(r,f,env)
def scan(r,F):
    for name,f in F.items():
        h=blocks(r,f)
        print(name,len(f),flush=True)
        for r1,r2,v1,v2 in [(Fr(1,2),0,a,0),(Fr(1,2),Fr(1,2),a,c),(1,Fr(1,2),1,c),(Fr(1,2),1,a,1),(1,1,1,1)]:
            top,sub=faces(h,r1,r2)
            z=sum(h[s] for s in sub)
            print(r1,r2,top,sub,len(z),val(r,z,v1,v2) if len(z)<80 else "...",flush=True)
if __name__=='__main__':scan(*allrows())
