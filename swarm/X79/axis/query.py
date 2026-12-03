"""Exact projected axis test on rational class-T inputs at any major radius.

Input JSON keys R0, f, g, I, P. Entries are ordinary physical Taylor
coefficients (low to high); give fractions as strings. f(r)=psi(R0+r,0),
g(r)=psi_z(R0+r,0). Omitted higher coefficients are read as zero. Only
the finite orders needed in each requested stage matter.
"""
import argparse,json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from flint import fmpz_mat
from design import Poly,mon,compose,inverse_radius
from rational_rank import exact_meridional

def normalized_flux(inp,n):
    rho=Q(str(inp['R0']))
    if rho<=0:raise ValueError('R0 must be positive')
    def coefficients(name):return ([Q(str(c)) for c in inp[name]]+[Q(0)]*(n+3))[:n+3]
    f,g,I,P=map(coefficients,('f','g','I','P'))
    a,b=2*f[2],g[1];d=-a-I[0]*I[1]-rho**2*P[1]
    if f[0] or f[1] or g[0] or P[0] or not I[0] or not P[1] or a<=0 or a*d-b*b<=0:raise ValueError('input violates the class-T axis data')
    Poly.scalar=staticmethod(Q);Poly.degree=n
    x=mon(1,1);R=mon(1)+x;psi=Poly()
    Ip=[k*I[k] for k in range(1,n+2)];Pp=[k*P[k] for k in range(1,n+2)]
    IIp=[sum(I[j]*Ip[k-j] for j in range(k+1)) for k in range(n)]
    for m in range(2,n+1):
        Poly.degree=m
        rhs=(inverse_radius()*psi.dx()-rho**2*compose(IIp,psi)-rho**4*R*R*compose(Pp,psi)).hom(m-2)
        top=mon(f[m]*rho**m,m)+mon(g[m-1]*rho**m,m-1,1)
        for j in range(m-1):
            i=m-2-j
            t=(rhs.get((i,j),Q(0))-(i+2)*(i+1)*top.get((i+2,j),Q(0)))/((j+2)*(j+1))
            top+=mon(t,i,j+2)
        psi+=top
    reciprocal=[1/I[0]]
    for k in range(1,n):reciprocal.append(-sum(I[j]*reciprocal[k-j] for j in range(1,k+1))/I[0])
    W=compose([Q(0)]+[v/(rho*k) for k,v in enumerate(reciprocal,1)],psi)
    return W,(a,b,d)

def query(inp,L):
    n=L-1
    if n<2:raise ValueError('use a stage of at least three')
    W,h=normalized_flux(inp,n);M=exact_meridional(W,n);m,N=M.nrows(),M.ncols();width=comb(n+2,2)
    rows=[[M[i,j] for j in range(N)] for i in range(m)]
    ex=[0]*N;em=ex.copy();ex[1]=1;em[2]=em[width+1]=1
    r=M.rank();aug=fmpz_mat(rows+[ex,em]).rank();d=aug-r
    return dict(L=L,hessian=list(map(str,h)),meridional_rank=r,full_J_nullity=4*L-1+N-r,strain_image_dimension=d,verdict='regular somewhere' if d==0 else 'undecided at this order')

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('input',nargs='?',help='JSON file; default is round Solovev c=4');ap.add_argument('--stages',nargs='+',type=int,default=[8,9]);a=ap.parse_args()
    inp=json.loads(Path(a.input).read_text()) if a.input else dict(R0=1,f=[0,0,4,4,1],g=[],I=[1],P=[0,-16])
    for l in a.stages:print(json.dumps(query(inp,l)),flush=True)
if __name__=='__main__':main()
