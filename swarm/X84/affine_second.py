"""Second-order compatibility after solving the two affine normal displacements.

L is retained through differentiations. L=0 projects only the coefficients,
so the test includes every approach with L -> 0 when the normal minor is a unit.
"""
from affine_chart import model
from functools import reduce
import sys
from flint import fmpq as Q

def normal(mode):
    ell=0 if mode=='fast' else 1
    K,red,E,ev=model(2,True)
    c,ic,d,id_,U,V,L,n,z,A,T,o,h,g,b,*_=K.gens()
    rr=ev(('W30','W31','H41','H42','H30','H40','H41D','H42D','H43sum','H44sum'))
    for key in ('W30','W31'):rr['D'+key]=E(rr[key])
    def at(f):
        return f.subs({'L':ell})
    rows={k:at(f) for k,f in rr.items()}
    def col(f,index):
        return f.derivative(index).subs({'n':0,'z':0,'A':0,'T':0})
    def d2(c1,c2):
        return red(c1[0]*c2[1]-c1[1]*c2[0])
    co={k:[col(f,i) for i in (7,8,9,10)] for k,f in rows.items()}
    x1,x2=co['W30'],co['W31']
    det=d2(x1,x2)
    assert det
    nn=red(x1[1]*x2[2]-x1[2]*x2[1])
    zn=red(x1[2]*x2[0]-x1[0]*x2[2])
    for k,v in co.items():
        assert red(v[0]*nn+v[1]*zn+v[2]*det)==0,k
    def canon(f):
        if not f:return f
        return red(f*c**int(f.degrees()[1])*d**int(f.degrees()[3]))
    def common(a,b,d0):
        g0=a.gcd(b).gcd(d0)
        return a//g0,b//g0,d0//g0
    def quotient3(a,b,d0):
        cp=max(f.degrees()[1] for f in (a,b,d0));dp=max(f.degrees()[3] for f in (a,b,d0))
        return common(*[red(f*c**cp*d**dp) for f in (a,b,d0)])
    nn,zn,den=quotient3(nn,zn,det)
    print(mode,'first centre denominators',den.factor(),flush=True)
    def quadratic(f):
        vals=[nn,zn,den]
        # constant part in A^2, modulo the two remaining normal columns.
        out=K.constant(0)
        for i,v in enumerate(vals):
            for j,w in enumerate(vals):
                out+=col(f.derivative(7+i),7+j)*v*w/2
        return red(out)
    qs={k:quadratic(f) for k,f in rows.items()}
    def remove(k,lookup):
        a,b0=co[k][:2]
        x,y=lookup['W30'],lookup['W31']
        return red(lookup[k]*det-a*(x2[1]*x-x1[1]*y)-b0*(x1[0]*y-x2[0]*x))
    ts={k:v[3] for k,v in co.items()}
    res={}
    for k in rows:
        qa=remove(k,qs);qt=remove(k,ts)
        # Print exact factorizations after clearing Laurent units separately.
        print(k,'A2',canon(qa).factor() if qa else 0,'T',canon(qt).factor() if qt else 0,flush=True)
        res[k]=qa,red(qt*den**2)
    return K,red,co,res
if __name__=='__main__':
    normal(sys.argv[1])
    print('complete')
