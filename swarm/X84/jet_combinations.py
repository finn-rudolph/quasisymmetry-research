"""Compare characteristic supports of exact differential consequences.

All combinations are taken in the full Frenet ring before valuation.
"""
from fractions import Fraction as Q
from functools import lru_cache
from super_faces import group, NAMES, R, exact_rows
from irregular_jets import deriv,G
from flint import fmpq
t,x,s,y,bb=(G[k] for k in ('t','x','s','y','b'))

@lru_cache(None)
def consequences():
    field,(c,h,p,w)=exact_rows(('C3','H30','W31','L4_W11'))
    def D(f):return deriv(f,field)
    def product(f,degree,roots,i,j):
        # Shifted Euler operators after clearing t^-i x^-j in the leading model.
        for k,root in enumerate(roots):
            f=D(f)+(2*i+j+k-root)*x*f
        return degree*f
    ordinary=t*D(D(D(c)))+3*D(h)+p
    euler=(t*product(c,4,[5,4,3,2,fmpq(13,2)],1,2)
           +product(h,12,[5,fmpq(13,2),fmpq(1,2)],2,4)
           +product(p,4,[3,fmpq(1,2)],2,5))
    return {'short':ordinary,'euler':euler}

@lru_cache(None)
def parts(key,o=0):
    f=consequences()[key]
    if o:f=f.subs({'omF':4})
    return group(f)
def face(key,p,m,o=0):
    ps=parts(key,o)
    w=min(i-a*m-j*p for i,a,j in ps)
    inds=[k for k in ps if k[0]-k[1]*m-k[2]*p==w]
    f=sum((ps[k] for k in inds),R.constant(0))
    print(key,'o4',o,'p,m',p,m,'w',w,'weights',inds,'face',f if len(f)<25 else str(len(f))+' terms',flush=True)
    return w,f
if __name__=='__main__':
    for k in ('short','euler'):
        for o in (0,1):
            for p,m in ((1,Q(1,4)),(1,Q(1,2)),(1,Q(3,4)),(1,Q(11,12)),(Q(5,4),0),(2,0),(Q(3,2),Q(3,4)),(Q(3,2),1),(2,Q(3,2)),(3,2),(3,Q(11,4))):
                face(k,p,m,o)
    print('complete')
