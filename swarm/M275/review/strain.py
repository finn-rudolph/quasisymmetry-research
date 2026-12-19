"""Independent Cartesian O1 check. No lane imports.
Use two scalar strains and polynomial Saint-Venant equations. All arithmetic over Q.
Run with swarm/sw run M275 -u swarm/M275/review/strain.py
"""
from itertools import combinations_with_replacement
from math import factorial
from flint import fmpq as Q, fmpq_mat

zero = (0,0,0)
units = [(1,0,0),(0,1,0),(0,0,1)]
top = 8

class Jet(dict):
    def __init__(self,a):
        super().__init__(a if isinstance(a,dict) else {zero:Q(a)})
    def __add__(self,b):
        t = Jet(self)
        for i,v in Jet(b).items():
            t[i] = t.get(i,0)+v
            if not t[i]: del t[i]
        return t
    __radd__=__add__
    def __neg__(self): return Jet({i:-v for i,v in self.items()})
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return (-self)+b
    def __mul__(self,b):
        t=Jet({})
        b=Jet(b)
        for (i,j,k),v in self.items():
            for (l,m,n),w in b.items():
                if i+j+k+l+m+n<=top:
                    a=i+l,j+m,k+n
                    t[a]=t.get(a,0)+v*w
        return Jet({i:v for i,v in t.items() if v})
    __rmul__=__mul__
    def __pow__(self,n):
        return Jet(1) if n==0 else self*(self**(n-1))

X,Y,Z=[Jet({e:Q(1)}) for e in units]
def field(i):
    # Cartesian component formulas. Multiplication by a unit preserves the strain system.
    if i<=2:
        x,y,z=X+Q(1,3),Y-Q(1,2),Z+Q(1,5)
        if i==1:
            return [2*x*x+z+2*y*z-3*x, x*y+x*x+2*z-4*x*y-1, 3*x*x+3*z-x*z+6*y*y]
        return [1+y+2*x+3*x*x-3*y*y+y*z+4*x**3-12*x*z*z,
                2+x+3*z-6*x*y+6*y*y-6*z*z+x*z,
                -1+3*y-2*z-12*y*z+x*y-12*x*x*z+4*z**3]
    if i==3:
        s=lambda t:sum(t**n*Q((-1)**(n//2),factorial(n)) for n in range(1,top+1,2))
        c=lambda t:sum(t**n*Q((-1)**(n//2),factorial(n)) for n in range(0,top+1,2))
        return [s(Z)+c(Y)*Q(1,3),s(X)*Q(1,2)+c(Z),s(Y)*Q(1,3)+c(X)*Q(1,2)]
    if i==6:
        x,y=X+1,Y
        a,b=Jet(1),Jet(0)
        L=Jet(Q(1,2))
        for n in range(1,top+1):
            a,b=a*X-b*Y,a*Y+b*X
            L+=(b+a*Q(2,3))*Q((-1)**(n+1),n)
        return [-y,x,(x*x+y*y)*L*Q(3,2)]
    x,y,z=X+Q(6,5),Y+Q(1,4),Z+Q(1,7)
    r=x*x+y*y
    if i in (4,5,8):
        d=int(i==5)
        F=Jet(3 if i==4 else 0)
        if i==5:
            u=(r-1)**2+(r+Q(1,2))*z*z
            # F^2 = 4-2 delta u. Newton's homogeneous recursion.
            val=4-2*(u-u[zero])
            F=Jet(2)
            for n in range(1,top+1):
                F+=Jet({e:v/4 for e,v in (val-F*F).items() if sum(e)==n})
            assert not (val-F*F)
        return [-x*z*(2*r+d)-y*F,-y*z*(2*r+d)+x*F,r*(4*(r-1)+2*z*z)]
    if i==7: return [-y,x,Jet(0)]
    if i==9: return [-x,-y,2*z]
    if i==10: return [r-2*y,-2*x*y-1,Jet(0)]
    raise ValueError(i)

def cross(v,w):
    return [v[j]*w[k]-v[k]*w[j] for j,k in [(1,2),(2,0),(0,1)]]

def mons(d):
    return [(x,y,n-x-y) for n in range(d+1) for x in range(n+1) for y in range(n+1-x)]

def audit(i,d):
    B=field(i)
    V=cross(B,[0,0,1])
    W=cross(B,V)
    assert any(v.get(zero) for v in V)
    norm=sum(b*b for b in B)
    # h = f (ww^T - |B|^2 vv^T) + g (vw^T + wv^T)
    ij=list(combinations_with_replacement(range(3),2))
    basis=[{(a,b):W[a]*W[b]-norm*V[a]*V[b] for a,b in ij},
           {(a,b):V[a]*W[b]+W[a]*V[b] for a,b in ij}]
    unknown=mons(d-1)
    target=mons(d-3)
    rowid={v:n for n,v in enumerate(target)}
    out=fmpq_mat(6*len(target),2*len(unknown))
    # (inc h)_ab = eps_aiJ eps_bkL partial_i partial_k h_JL
    for block,(a,b) in enumerate(ij):
        for di,si in ((1,1),(2,-1)):
            for dk,sk in ((1,1),(2,-1)):
                j,l=(a-di)%3,(b-dk)%3
                p,q=(a+di)%3,(b+dk)%3
                for m,h in enumerate(basis):
                    for c,expo in enumerate(unknown):
                        col=2*c+m
                        for term,value in h[tuple(sorted((j,l)))].items():
                            if sum(term)+sum(expo)>d-1: continue
                            v=[expo[e]+term[e] for e in range(3)]
                            factor=v[p]
                            v[p]-=1
                            factor*=v[q]
                            v[q]-=1
                            if factor:
                                row=len(target)*block+rowid[tuple(v)]
                                out[row,col]+=si*sk*factor*value
    rank=out.rank()
    nullity=out.ncols()-rank
    print(i,d,out.nrows(),out.ncols(),rank,nullity,6+nullity,flush=True)
    if i<=5: assert nullity==d+9
    if i==6: assert nullity==d+10

if __name__=='__main__':
    print('field d rows columns rank nullity dim_Td')
    for d in (8,9):
        for i in range(1,11):
            audit(i,d)
