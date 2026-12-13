from norm_ends import *
def testzero(F):
    t,h=sy.symbols('t h')
    A,B,C=sy.symbols('A B C')
    W,U,V=sy.symbols('W U V')
    r={sy.Symbol('r1'):w,sy.Symbol('r2'):2*w**2+W,sy.Symbol('r3'):6*w**3+7*w*W+U}
    # D^2R = 2w^2+W, D^3R = (2w^2+W)3w+4wW+U.
    r.update({sy.Symbol('f1'):A-w*g,sy.Symbol('f2'):B-w*A-W*g,sy.Symbol('f3'):C-2*W*A-(U+w*W)*g-w**2*A})
    eqs=[sy.factor(F[n].subs(r,simultaneous=True).subs(y,0)) for n in ['Q','C','M']]
    for f in eqs:print(f)
    env={A:2*g+t,B:4*g+t*(2+h),C:8*g+t*(4+2*h+h*h),W:h*w,U:h*h*w}
    # at w=0,g=-1/4, variation g->g+dg, t=h dg.
    for w0 in (0,-1,-2):
        env={A:-sy.Rational(1,2)+(2+h)*(g+sy.Rational(1,4)),B:-1+(2+h)**2*(g+sy.Rational(1,4)),C:-2+(2+h)**3*(g+sy.Rational(1,4)),W:h*(w-w0),U:h*h*(w-w0)}
        jac=sy.Matrix([f.subs(env).subs(t,h*(g+sy.Rational(1,4))) for f in eqs]).jacobian([g,w]).subs({g:-sy.Rational(1,4),w:w0})
        print(w0,jac.applyfunc(sy.factor))
        print('minors',[sy.factor(jac[list(ij),:].det()) for ij in combinations(range(3),2)])
    pol=sy.Symbol('u')
    cp=(m+1)*(m+3)+m*(3+2*m)*(4+m)*pol
    qp=(2-m)*(3-2*m)*pol+m-2
    mp=-(4*a**3*m + 4*a**3 + 4*a**2*m**2 - 18*a**2*m - 7*a**2 - 26*a*m**2 - 10*a*m - 14*a + 42*m**2 + 84*m + 42)/2
    mp=pol*mp.subs(a,2-m)-(15*m**2 + 60*m + 18)/6
    print('unbounded',sy.factor(sy.resultant(cp,qp,pol)),sy.factor(sy.resultant(cp,mp,pol)))
if __name__=='__main__':testzero(get())
