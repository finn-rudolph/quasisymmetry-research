"""Top polynomials at generic k and p infinity, positive G=g k^2."""
from cone_lead import *
def main():
    r,F=allrows()
    for m in (1,2):
        w={"x":1,**{v+str(i):m*i for v in ("P","T") for i in range(4)}}
        for nm,b in (("C",3),("J",4)):
            assert max(group(r,F[nm],**w))==m*b
    Q,C,H=leading(*sign(r,F))
    assert Q==0
    assert sy.expand(C.subs(y,0)+2*(4*g+1))==0
    assert sy.Poly(C,y).LC()==-2*L**3*g
    assert sy.Poly(H.subs({L:0,z:0}),y).LC()==-45*g
    c=sy.factor(-L**2*C.subs({y:2/L,z:0}))
    h=sy.factor(-L**4*H.subs({y:2/L,z:0})/4)
    print("stationary",c,h)
    res=sy.factor(sy.resultant(c,h,g))
    print("resultant",res)
    poly=4*L**3+30*L**2+21*L-9
    assert sy.cancel(res/((L-1)*poly)).is_number and res!=0
    assert c==8*L**2*g+2*L**2-24*L*g-48*g-3
    boxes=[(-7,-6),(-sy.Rational(114,100),-sy.Rational(113,100)),(0,1)]
    for l,b in boxes:
        assert poly.subs(L,l)*poly.subs(L,b)<0
        for f in (3-2*L**2,8*L**2-24*L-48):
            assert sy.Poly(f,L).count_roots(l,b)==0
        g0=sy.cancel((3-2*L**2)/(8*L**2-24*L-48))
        assert g0.subs(L,l)<0
    assert g0.subs(L,1)<0
    print("negative g on all possible stationary real roots",boxes,1)
    print("EXACT_CONE_ALGEBRAICITY_PASS")
if __name__=='__main__':main()
