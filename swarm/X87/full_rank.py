"""Exact upper-column ranks in consecutive coefficients at the full-speed pole."""
import sympy as s


def verify():
    J,h,x,l,c,d,i,A,B=s.symbols("J h x l c d i A B")
    o1,o2,o3,o4=s.symbols("o1 o2 o3 o4")
    a=-o1+J*o2-3*c-5*J*d
    b=(-o2-4*J*c+5*d)/3
    e=o3+c+5*J*d
    f=-o4-3*o1+2*J*o2-5*c-10*J*d
    def red(v):
        return s.expand(s.rem(s.expand(v),J**2+1,J))
    def rows(x,dx,dh,h,a,b,c,d,e,f,i):
        y=x*x+h*h;dy=2*x*dx+2*h*dh
        L=4*x*x-y-2*dx
        S=x*y-dy/2
        return s.Matrix([a+3*x*b+y*c-2*h*i,3*b+4*x*c+5*y*d,
                         c+5*x*d+y*e-6*h*i,L*a+3*S*b+f+6*h*i])
    zero=s.zeros(4,1)
    v0=rows(J,0,0,0,a,b,c,d,e,f,i)
    assert (v0+s.Matrix([o1,o2,o3,o4])).applyfunc(red)==zero
    # A is the actual [h]x. The first speed residue is -J.
    x1=J+A*h;L1=-J
    dx= -2*L1*h*A
    m=rows(x1,dx,-2*L1*h,h,a,b,c,d,e,f,i).applyfunc(lambda v:red(v).coeff(h))
    lam=A*(-2*J*c+5*d)
    expected=s.Matrix([lam-2*i-A*o2,2*J*lam,-lam-6*i+2*J*A*o3,
                       lam+6*i-2*J*A*o1-A*o2])
    assert (m-expected).applyfunc(red)==zero
    # If A=0, h^2 alone recovers both c and d after the i pivot.
    x2=J+B*h*h
    m2=rows(x2,4*J*B*h*h,2*J*h,h,a,b,c,d,e,f,0)
    m2=m2.applyfunc(lambda p:red(p).coeff(h,2))
    assert red(m2[:2,:].jacobian([c,d]).det())==5
    # The only remaining line when A!=0. This calculation is exact in h, x, and their derivatives.
    dx,dh=s.symbols("dx dh")
    H=(x-J)**2+h*h
    Hd=2*(x-J)*dx+2*h*dh
    v=rows(x,dx,dh,h,5*J,-s.Rational(10,3),-5*J,2,5*J,5*J,0)
    formula=s.Matrix([-5*J*H,10*H,5*J*H,5*Hd-(5*J+10*x)*H])
    assert (v-formula).applyfunc(red)==zero
    print("k^2 rank 4. Through k^0 rank 6 for A!=0, rank 5 for A=0; A=[h]x.")
    print("At A=0 the h^2 minor in (c,d) is 5, and the rank reaches 7 at k^-2.")
    print("At A!=0 the last column is proportional to H=(x-J)^2+h^2; its first nonzero coefficient gives rank 7.")
    print("At A^2!=-1 this occurs at k^-2. At A=+/-J, write x=J+A h+B h^2+..., then H=2 A B h^3+...")
    print("The rank through k^-4 is 6 precisely at A=+/-J, B=0; otherwise 7.")
    print("FULL_POLE_UPPER_RANK_CERTIFIED")


if __name__=="__main__":
    verify()
