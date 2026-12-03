"""Exact Q comparison of the ordinary and strain-projected tests at round Solovev."""
from fractions import Fraction as Q
from math import comb
from flint import fmpz_mat
from rational_rank import Poly,mon,exact_meridional
from query import normalized_flux,query
from meridional import Bivariate,field_ratios

def main():
    ranks=[]
    for L in range(4,11):
        n=L-1;Poly.degree=n+1;Poly.scalar=staticmethod(Q)
        x,y=mon(1,1),mon(1,0,1);r=mon(1)+x
        W=(r*r-1)*(r*r-1)+4*r*r*y*y
        M=exact_meridional(W,n);width=comb(n+2,2);m=M.nrows();N=M.ncols()
        rows=[[M[i,j] for j in range(N)] for i in range(m)];ex=[0]*N;em=ex.copy();ex[1]=1;em[2]=em[width+1]=1
        r0=M.rank();r1=fmpz_mat(rows+[ex,em]).rank();ranks.append(r1-r0)
        print('L',L,'Q meridional rank',r0,'axis J nullity',4*L-1+N-r0,'axis strain image',r1-r0,flush=True)
    assert ranks==sorted(ranks,reverse=True) and ranks[-1]==0
    data=dict(R0=2,f=[0,0,16,8,1],g=[],I=[-3],P=[0,-12])
    W,h=normalized_flux(data,8);x,y=mon(1,1),mon(1,0,1);r=2*(1+x)
    assert h==(32,0,16) and W==((r*r-4)*(r*r-4)+8*r*r*y*y)*Q(-1,6)
    print('arbitrary-radius negative-I check',query(data,9),flush=True)
    F=[0,0,1,Q(2,3),Q(-3,4)];G=[0,Q(1,2),-1];I=[1,-2,Q(1,3)];P=[0,-14,Q(4,3),Q(1,5)]
    def radial(f):
        vals=[Q(0)]*(2*len(f))
        for j,u in enumerate(f):
            for k in range(j+1):vals[j+k]+=u*comb(j,k)*2**(j-k)
        return vals
    W,h=normalized_flux(dict(R0=1,f=radial(F),g=radial(G),I=I,P=P),8);assert h==(8,1,8)
    for p in [40009,40031]:
        tab=Bivariate(7,p);sr,tr,_=field_ratios(tab,1,F,G,I,P)
        for vals,poly in [(sr,W.dy()),(tr,-W.dx())]:
            for i,m in enumerate(tab.mons):
                v=poly.get(m,Q(0));assert vals[i]==v.numerator*pow(v.denominator,-1,p)%p
    print('both varying profiles and tilted Hessian: exact normalized direction jets agree with the original squared-radius GS assembly at both primes.',flush=True)
    print('PASS')
if __name__=='__main__':main()
