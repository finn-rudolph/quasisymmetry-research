"""Exact checks of the compressed matrix, its gauge and its orbit minors."""
import sympy as s

from matrix import dimensionless, variations


def check():
    r,raw = variations()
    rows = dimensionless(r,raw)
    x,h,X,H = s.symbols("x h x1 h1")
    y = x*x+h*h
    ydot = 2*x*X+2*h*H
    L,B = 4*x*x-y-2*X,x*y-ydot/2
    G = s.symbols("g50 g41 g32 g23 g14 g05 j i")
    p,q,u,v,w,z,j,i = G
    transformed = [10*p-2*u+j,2*q-v,2*u-2*w+j,v-2*z,6*w+5*j,30*p-5*j,i]
    a,b,c,d,e,f,I = s.symbols("a b c d e f I")
    cols = [a,b,c,d,e,f,I]
    change = s.Matrix(transformed).jacobian(G)
    assert change.rank() == 7
    assert change.nullspace() == [s.Matrix([0,1,0,2,0,1,0,0])]
    R = s.Matrix([a+3*x*b+y*c-2*h*I,3*b+4*x*c+5*y*d,
                  c+5*x*d+y*e-6*h*I,L*a+3*B*b+f+6*h*I])
    source = s.Matrix([rows["C52"]/6,rows["C53"]/2,rows["C54"],-rows["Q5"]/4])
    assert (source-R.subs(dict(zip(cols,transformed)))).applyfunc(s.expand) == s.zeros(4,1)
    M = R.jacobian(cols)
    assert M[:,[0,1,2,5]].det() == 3
    print("All four normalized rows match the full variable-curvature variation.")
    print("Constant coordinate change rank = 7; quintic strength gauge = (0,1,0,2,0,1). Pointwise pivot determinant = 3.")

    # With y affine in moving x, the determinant left after using the constant and linear parts of row 2.
    p0,p1,lam,t,sign = s.symbols("p0 p1 lam t sign")
    assert s.factor((3*b+p1*c).subs({b:-5*p0*d/3,c:-5*p1*d/4})) == -5*d*(4*p0+p1**2)/4
    # At either stationary slope h=sign*(x-lam), sign^2=-1, the same e-normalized kernel works at lam=0.
    kernel = s.Matrix([lam**4,-2*lam**3/3,lam**2,-2*lam/5,1,-lam**6,0])
    Mr = M.subs({h:sign*(x-lam),H:sign*X})
    def sr(v):
        return s.rem(s.expand(v),sign**2+1,sign)
    Mr = Mr.applyfunc(sr)
    assert (Mr*kernel).applyfunc(sr) == s.zeros(4,1)
    # Recover in the e=0 section. Row 4 can use any lower xdot at the evaluation point.
    cols6 = [0,1,2,3,5,6]
    block = s.Matrix.vstack(Mr[1,:],Mr[1,:].diff(x),Mr[0,:],Mr[0,:].diff(x),Mr[2,:].diff(x),Mr[3,:])
    det6 = sr(block[:,cols6].det())
    assert det6 != 0
    print("Distinct-root eliminant = -5(4p0+p1^2)d/4.")
    print("Stationary slope kernel including lambda=0 verified. Pivot determinant using d/dx =",det6)
    print("LEVEL_SIX_RANK_CHECK_PASS")


if __name__ == "__main__":
    check()
