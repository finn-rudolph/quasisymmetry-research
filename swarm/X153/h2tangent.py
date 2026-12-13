"""On d=-3/4, leading order of delta w consistency."""
from h2odd import *
def beta(Y=1):
 q=Odd();q.build(1,True)
 F=list(q.iterate(5))
 M=q.matrix(F,None,{'m':0})
 y=sp.Symbol("y")
 V=M[:,[0,1,2,3,5]]
 if Y:
    det=sp.factor(V[:5,:].det(method='domain-ge'))
    print('det',det,flush=True)
 if Y==0:return
 U=V[:5,:].inv(method='DM')
 for i in [3,4]:
    print('inv',i,[sp.factor(z) for z in U[i,:]],flush=True)
    val=-sum((c*z for c,z in zip(U[i,:],M[:5,6])),sp.S.Zero)
    # extract each part in y
    P=sp.Poly(sp.expand(val),*[z for z in val.free_symbols if z!=y])
    print('coeffs',i,{sp.factor(c) for c in P.coeffs()},flush=True)
if __name__=='__main__':beta()
