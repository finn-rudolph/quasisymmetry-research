"""Check (27) using scalar Frenet coordinates through potential degree five."""
import sys
from frenet_audit import Field, harmonic, motion, k, x, y, w, z, t, check, planar, solve_for, sp

h,En=sp.symbols('h En')
motion.clear()
motion.update({k:k*x,x:(2*y-h)*y-w/4,y:(h-2*y)*x})


def rod(q):
    o=sp.S.Zero
    for (p,),coef in sp.Poly(q,x).terms():
        o+=coef*(En-w/4-y*y)**(p//2)*x**(p%2)
    return sp.expand(o.subs(y,(h+(8*En**2/h-4*En*h)/w)/2))


def main():
    print('SymPy',sp.__version__)
    zero=sp.S.Zero
    chi=[zero,zero,-x*(z*z-t*t)/2-y*z*t]
    for deg in (3,4,5):
        chi,free=harmonic(chi,deg)
        if deg<5:
            field=Field(chi,deg-1)
            eq=field.B(field.F,deg-1)
            for j in range(2):
                v=solve_for(eq.coeff(z,j).coeff(t,deg-1-j),free[1-j])
                chi[deg]=sp.expand(chi[deg].subs(free[1-j],v))
                eq=sp.expand(eq.subs(free[1-j],v))
    field=Field(chi,4)
    for i in range(4):
        check('harmonic through %d'%i,field.lap(i))
        check('G degree %d'%i,rod(field.B(field.F,i)))
    G4=field.B(field.F,4)
    partly=rod(planar(G4)/4)
    print('quadratic of Laplacian /4 on H=0')
    for i in range(3):
        print('coefficient z^%d t^%d:'%(2-i,i),sp.factor(partly.coeff(z,2-i).coeff(t,i)))
    full=rod(planar(planar(G4))/4)
    print('planar bi-Laplacian /4',sp.factor(full))
    check('identity (27)', full+4*En*x*(3*h**2-14*En))
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',str(exc)[:500],file=sys.stderr)
        sys.exit(3)
