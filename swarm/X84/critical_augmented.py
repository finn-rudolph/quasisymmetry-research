"""Augmented radial-time minor through the second affine determinant locus."""
from affine_vanish import Free
from axial_free import expr
import sympy as s

def main(engine):
    ch=Free(engine,1);y=ch.r;origin=dict.fromkeys(y.small,0)
    fs=[ch.row(k) for k in ('W30','W31','H30')]
    m=[[s.factor(s.sympify(expr(ch,v.derivative(k).subs(origin))).subs(s.Symbol('L'),1)) for k in ('n','z','A','T')] for v in fs]
    M=s.Matrix(m);r,c,d=s.symbols('r c d');U,V=s.symbols('U V')
    a,b=M[0,:2],M[1,:2];det=s.factor(a[0]*b[1]-a[1]*b[0])
    n=s.factor((a[1]*M[1,2]-b[1]*M[0,2])/det)
    z=s.factor((b[0]*M[0,2]-a[0]*M[1,2])/det)
    print('regular displacement denominators',s.factor(n.as_numer_denom()[1]),s.factor(z.as_numer_denom()[1]),flush=True)
    assert all(s.factor(M[i,2]+M[i,0]*n+M[i,1]*z)==0 for i in range(3))
    sub={U:(1+r)/16,V:(1+r)/(16*r)}
    MM=M[:,[0,1,3]].subs(sub)
    aug=s.factor(MM.det())
    target=-(r-1)**2*(r+1)**6/(1048576*c**3*d**2*r**4)
    assert s.factor(aug-target)==0
    print('augmented n,z,T',aug,'ordinary',s.factor(det.subs(sub)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
