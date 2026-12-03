"""Exact Q comparison of the ordinary and strain-projected tests at round Solovev."""
from fractions import Fraction as Q
from math import comb
from flint import fmpz_mat
from rational_rank import Poly,mon,exact_meridional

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
    print('PASS')
if __name__=='__main__':main()
