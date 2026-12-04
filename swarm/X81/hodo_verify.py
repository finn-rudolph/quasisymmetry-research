"""Compare the full low obstruction polynomial across the physical and hodograph systems."""
from fractions import Fraction as Q
import argparse
from hodograph import context,generate
from physical_shear import make

def compare(ell,p):
    names,var,cast=context(p,ell)
    rows,fields=generate(10,var,cast,report=False)
    q=fields[0]
    f3=(q[2,0]+q[0,1]*cast(ell/2))/3
    f4=(q[3,0]+q[1,1]*cast(ell/2)+q[0,1]*f3)/4
    data={k:var[k] for k in ('g','v0','s1','v1','c')}
    data.update(f3=f3,f4=f4)
    _,ref,_=make(10,p,ell,data=(names,cast,data),report=False,check=True)
    first,second=[r[2] for r in rows]
    assert first*ref[0].leading_coefficient()==ref[0]*first.leading_coefficient()
    # At the next weight the alternative choice of pivot slots may change
    # the equation by the preceding one. Compare after exact division.
    a=divmod(second,first)[1]
    b=divmod(ref[1],first)[1]
    assert a and b and a*b.leading_coefficient()==b*a.leading_coefficient()
    print('ell',ell,'char',p,'all parameters symbolic; first ratio',ref[0].leading_coefficient()/first.leading_coefficient(),
          'second remainder ratio',b.leading_coefficient()/a.leading_coefficient(),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=0)
    a=ap.parse_args()
    for ell in (Q(1),Q(3,2),Q(2,3)):compare(ell,a.prime)
    print('PASS')
