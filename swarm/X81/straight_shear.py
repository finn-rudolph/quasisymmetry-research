"""Characteristic-zero inverse shear test with zero Goursat data on the two null lines."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X79'/'axis'))
from higher import setup, columns
from design import Poly,mon,extend
from qslib import singular

def corner(w):
    return sum(z*(-1)**(j//2) for (i,j),z in w.items())

def make(n):
    names=('g','v','s')
    cast,(g,v,s)=setup(list(names),0)
    Poly.scalar=staticmethod(cast)
    Poly.degree=n+1
    W=mon(Q(1,2),2)+mon(Q(1,2),0,2)
    A,Z=Poly(),mon(1,1)
    S,V=[cast(0)]*(n+2),[cast(0)]*(n+2)
    S[0]=cast(-2)
    defects=[]
    for m in range(2,n):
        N=m+1
        Poly.degree=N
        init={2:v,3:s}.get(m,cast(0))
        W,A,Z,S,V,rem=extend(W,A,Z,S,V,m,cast(0),init,cast(0),g)
        wh,wp,hh,pp=columns(m,Q(1),Q(1))
        # First project both the known term and the fresh profile column to zero null-line data.
        Lh=corner(wh)
        assert Lh==2**(N-1)
        u=-corner(W.hom(N))/int(Lh)
        mix=-corner(wp)/Lh
        def slot(j):
            return rem.get((m-1-j,j),cast(0))+cast(hh.get(j,0))*u
        col={j:pp.get(j,0)+mix*hh.get(j,0) for j in range(1,m,2)}
        w=-slot(3)*cast(1/col[3]) if m>=4 else cast(0)
        u+=w*cast(mix)
        for (i,j),h in wh.items(): W+=mon(u*cast(h),i,j)
        for (i,j),h in wp.items(): W+=mon(w*cast(h),i,j)
        assert not corner(W.hom(N))
        (S if m%2 else V)[(m-1)//2 if m%2 else (m-2)//2]+=w
        res=lambda j: rem.get((m-1-j,j),cast(0))+cast(hh.get(j,0))*u+cast(pp.get(j,0))*w
        Z+=mon(-res(1)/(m*(m-1)),m)
        if m>=4: assert not res(3)
        for j in range(5,m,2): defects.append(res(j))
        print('flux degree',N,'number of residuals',len(defects),flush=True)
    return names,defects

def main(n):
    names,rows=make(n)
    data=singular.ring(0,names)+'\n'+singular.ideal(rows,variables=names)+'\nideal G=std(I);\n'+singular.emit('basis','G')+'\n'
    out=singular.run(data,timeout=60,max_rss_gb=1)
    if not out.ok:
        print(out.reason,flush=True);sys.exit(3)
    print('Q standard basis',out.values['basis'],flush=True)
    print('PASS')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int,default=11,nargs='?')
    main(ap.parse_args().n)
