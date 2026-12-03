"""Round arbitrary-strength Solovev on the radial midplane at a moving centre.

Choose rho>R0 by 4a rho(rho^2-R0^2)=|I|, scale lengths by rho and normalize
the toroidal field strength. Then A=rho^2/(rho^2-R0^2)>1 and poloidal
slopes satisfy q=R[1+A(R^2-1)+2Az^2], r=2A R^2 z at (R,z)=(1,0).
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'solovev'))
from flint import fmpq, fmpq_poly as QP
import pencil
from reduce import eliminate

def slopes(A,C,rc=1,zc=0):
    p=pencil.poly
    mul,add,scale=pencil.times,pencil.plus,pencil.scale
    R=p({(0,0):rc,(1,0):1})
    Z=p({(0,0):zc,(0,1):1})
    R2,Z2=mul(R,R),mul(Z,Z)
    inner=add(add(p({(0,0):1}),scale(add(R2,p({(0,0):-1})),A)),scale(Z2,C))
    q=mul(R,inner)
    r=scale(mul(R2,Z),C)
    return R,r,q,p({(0,0):1})

if __name__=='__main__':
    j=pencil.T
    rows,cols=pencil.matrix(slopes(j,2*j))
    target=cols-23
    r,guards=eliminate(rows,cols,target,verbose=True)
    print('generic rank, target, guard count',r,target,len(guards),flush=True)
    if r!=target:sys.exit(3)
    for coef in guards:
        f=QP([fmpq(v) for v in coef])
        r,_=eliminate(rows,cols,target,modulus=f)
        print('degree',f.degree(),'factor',list(map(str,f.coeffs())), 'rank',r,flush=True)
        if r!=target:
            from sympy import Poly, Symbol, Rational, oo
            sym=Symbol('A')
            ff=Poly(sum(Rational(str(v))*sym**i for i,v in enumerate(f.coeffs())),sym)
            real=ff.count_roots(1,oo)-int(ff.eval(1)==0)
            print('roots in (1,infinity)',real,flush=True)
            if real:sys.exit(3)
    print('PASS for all A>1.',flush=True)
