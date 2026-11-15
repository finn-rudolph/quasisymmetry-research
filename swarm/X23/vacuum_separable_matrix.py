"""Small invariant V(B) matrices for separable axisymmetric vacuum profiles."""
import sys
import sympy as s
from flint import fmpq_mat


def build(n=6, R0=1, z0=1, symbolic=True, d0=0):
    x,y,d=s.symbols('x y d')
    R=x+s.Rational(R0); z=y+s.Rational(z0)
    mons=[(i,j) for total in range(n+1) for i in range(total+1) for j in [total-i]]
    rows=[(e,i,j) for e in range(4) for total in range(n) for i in range(total+1) for j in [total-i]]
    ridx={a:i for i,a in enumerate(rows)}
    A=s.zeros(len(rows),3*len(mons))
    # Terms (equation, component, derivative direction, polynomial factor).
    terms=[(0,0,0,R),(0,0,None,1),(0,2,1,R),
           (1,0,0,2*(d-R**2)),(1,1,0,R),(1,0,1,2*R*z),(1,2,0,2*R*z),
           (2,0,1,d-R**2),(2,2,0,d-R**2),(2,1,1,R),(2,2,1,4*R*z),
           (3,1,0,R**2*(d-R**2)),(3,1,1,2*R**3*z),(3,0,None,2)]
    for e,k,direction,fac in terms:
        for (ii,jj),coeff in s.Poly(fac,x,y).terms():
            for mi,(i,j) in enumerate(mons):
                coef=1; a=i; b=j
                if direction==0: coef=i; a-=1
                if direction==1: coef=j; b-=1
                if not coef or a<0 or b<0: continue
                row=ridx.get((e,a+ii,b+jj))
                if row is not None:A[row,k*len(mons)+mi]+=coef*coeff
    if not symbolic:A=A.subs(d,d0)
    return A,mons,d


if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 6
    A,mons,d=build(n,symbolic=False,d0=s.Rational(sys.argv[2]) if len(sys.argv)>2 else 0)
    print('shape',A.shape,flush=True)
    M=fmpq_mat([[str(a) for a in row] for row in A.tolist()])
    rr,rank=M.rref()
    print('rank',rank,'nullity',A.cols-rank,flush=True)
    piv=[next(j for j in range(A.cols) if rr[i,j]) for i in range(rank)]
    free=[j for j in range(A.cols) if j not in piv]
    basis=[]
    for j in free:
        v=[0]*A.cols;v[j]=1
        for i,k in enumerate(piv):v[k]=-s.Rational(str(rr[i,j]))
        basis.append(v)
    low=sorted(set((k,mi) for k in range(3) for mi,(i,j) in enumerate(mons) if i+j<=1))
    L=s.Matrix([[v[k*len(mons)+mi] for v in basis] for k,mi in low])
    print('lowdim',L.rank(),flush=True)
