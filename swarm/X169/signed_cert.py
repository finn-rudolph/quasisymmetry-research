"""Arb enclosing the signed cubic test at both quadratic brackets."""
import sympy as s
import signed as sy
import mixed_cert as m
from flint import arb,arb_mat,ctx
import sys
def sym(M):
    return arb_mat([[arb(str(v)) for v in row] for row in M.tolist()])
def aff(M,g):
    A=M.subs(sy.L,0)
    B=M.subs(sy.L,1)-A
    assert (M-A-sy.L*B).applyfunc(s.expand).is_zero_matrix
    return sym(A)+g*sym(B)
def check(p,q,j,lo,hi,dec):
    assert q==p+1
    ctx.prec=6*dec+512
    def dif(g):
        return m.ratio(p,q,g,p,j)-m.ratio(p,q,g,q,1)
    x=arb(lo)/1000
    y=arb(hi)/1000
    f=dif(x)
    # secant at high precision, then prove the new bracket by endpoints
    for count in range(40):
        h=dif(y)
        if (abs(h)<arb(10)**(-dec-40)):break
        x,y,f=y,(y-h*(y-x)/(h-f)).mid(),h
    print("p",p,"secant steps",count,"center",y.str(dec+12),flush=True)
    radius=arb(10)**(-dec)
    z=arb(y.str(dec+12).split()[0].lstrip('['))
    g=arb(z,radius)
    assert arb(lo)/1000 < g and g<arb(hi)/1000
    fl=dif(z-radius)
    fr=dif(z+radius)
    print("left/right mixed",fl.str(9),fr.str(9),flush=True)
    assert fl*fr<0
    a=m.crossing(q,1,g)
    b=m.crossing(p,j,g)
    M,seed=m.matrix(p,p,g)
    # m.matrix acts on d^2,dW,Wd,W^2 followed by pure double.
    # source of pure double is half that for mixed.
    E=(b*M).exp()
    den=E[5,4]+seed*E[5,5]
    assert den>0
    r=-E[5,3]/(2*den)
    print("pure seed",r.str(10),flush=True)
    A,B,C,D,*_=sy.data(p,q)
    total=A.row_join(s.zeros(10,D.rows)).col_join(B.row_join(D))
    matrix=aff(total,g)
    # Start at the step with the regular past, in corrected variables.
    col=arb_mat(total.rows,1)
    col[5,0]=1
    col[7,0]=r
    col[9,0]=r*seed
    if p==2:
        # purely cubic forcing proportional to exp((2p+q-4)x),
        # double cross term proportional to exp((2p+q-2)x)
        D0=D.subs(sy.L,0)
        B0=B.subs(sy.L,0)
        f=sym(((2*p+q-4)*s.eye(2)-D0).inv()*B0[:,5])
        h=sym(((2*p+q-2)*s.eye(2)-D0).inv()*(B0[:,7]+p*(p+4)*B0[:,9]))
        col[10,0]=f[0,0]+r*h[0,0]
        col[11,0]=f[1,0]+r*h[1,0]
        hom=arb_mat(total.rows,1)
        hom[10,0]=1
        hom[11,0]=4
    else:
        # the general regular scalar f has arbitrary constant
        hom=arb_mat(total.rows,1)
        hom[10,0]=1
    # The correction in the last row vanishes at both crossings.
    W=sy.W
    assert all(s.expand(C[-1,i])==0 for i in range(10) if i!=5)
    def trace(x):
        E=(x*matrix).exp()
        return (E*col)[total.rows-1,0],(E*hom)[total.rows-1,0]
    u,w=trace(a)
    v,zeta=trace(b)
    det=u*zeta-v*w
    print("particular and homogeneous",u.str(8),w.str(8),v.str(8),zeta.str(8))
    print("signed determinant",det.str(12),flush=True)
    assert not det.contains(0)
if __name__=='__main__':
    dec=int(sys.argv[1]) if len(sys.argv)>1 else 120
    for p,q,i,lo,hi in (m.cases[0],m.cases[2]):
        check(p,q,i,lo,hi,dec)
    print('both tests passed with Arb')

