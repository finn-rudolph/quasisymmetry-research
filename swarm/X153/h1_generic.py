"""Isotropic principal limit with u and ell coupled."""
from hnormal import *
def lin():
    q=Normal();q.prepare(1,1,True)
    fs=list(q.iterate(5))
    u,z=sp.symbols("u z")
    env={'z':1/(1+4*u)}
    M=q.matrix(fs,None,env)
    piv=[0,1,2,3,5]
    V=M[:,piv]
    Z=V[:5,:]
    print('vars',set().union(*(h.free_symbols for h in Z)),flush=True)
    det=sp.factor(Z.det(method='domain-ge'))
    print('det',det,flush=True)
    U=Z.inv(method='DM')
    for col in [4,6]:
        for i in [3,4,0,1,2]:
            h=-sum((c*f for c,f in zip(U[i,:],M[:5,col])),sp.S.Zero)
            if col==4:print('sol',col,i,sp.factor(h),flush=True)
            else:
                B=sp.Poly(sp.expand(h),*[k for k in h.free_symbols if k!=u])
                print('sol',col,i,[(j,sp.factor(c)) for j,c in B.terms()][:12],B.gens,flush=True)
if __name__=='__main__':lin()
