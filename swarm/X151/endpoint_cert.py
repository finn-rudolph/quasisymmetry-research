"""Initial pole and zero bounds for real profiles from Q,C,M alone.
Full vertices and recession rays, no sampling of exponents. See endpoints.md.
"""
from endpoint import on_cone,a,b,c,X,Y,Z,n,d,B,K,t,g,r,J
from sympy import symbols,factor,cancel,resultant,Poly,QQ,linear_eq_to_matrix,Rational
def eq(x,y):
    assert cancel(x-y)==0,(x,y)
def block(label,which,mode,sg,V,R,args):
    print(label,flush=True)
    return tuple(on_cone(tag,mode,sg,V,R,args) for tag in which)
def large():
    for sg,a0 in [(1,0),(-1,-2)]:
        q,h=block('ratio '+str(sg),'QC',0,sg,[(a0,a0,a0,2*a0+2)],[(sg,sg,sg,2*sg)],
                  (a,a,2*a+2,t*Y,Y,(t+1)*Y,t*(a-t)*Y**2/(2*n)))
        u=cancel(6*n**2*q/(Y**6*t**2*(t-a)**2))
        v=cancel(-16*n**3*h/(Y**8*t**3*(t-a)**3))
        eq(u,40*a**2-23*a*t+56*a+t**2-22*t+16)
        eq(v-2*u,-(31*a+26)*t)
    h,=block('excess spin','C',0,1,[(0,0,0,1)],[(1,1,1,1)],(a,a,a+1,a*Y,Y,(a+1)*Y,Z))
    eq(h,-Y**2*Z**3*a*(18*a+13)/2)
    # Both signed rows. At k=0 first handle q orders a+2 and -a.
    h,=block('zero a+2','C',1,-1,[(-2,-2,-2,0)],[(-1,-1,-1,-1)],
              (a,a,a+2,a*Y,Y,2*(a+1)*Y,Z))
    eq(h,2*J*Y**4*Z*(a+1)*(3*a+2)*(3*a**2-8*a-4))
    q,h=block('zero -a','QC',1,-1,[(-2,-2,-2,2)],[(-1,-1,-1,1)],
              (a,a,-a,a*Y,Y,2*(a+1)*Y,Z))
    I=symbols("I2")
    K0=I**2-3*J*B
    eq(-3*q/(4*Y**2*a*(a+1)),-K0+2*(a+1)*Y*Z)
    eq(h/(2*J*Y**3*a*(a+1)),(a-1)*K0+(19*a**2+14*a+2)*Y*Z)
    eq((a-1)*2*(a+1)+19*a**2+14*a+2,7*a*(3*a+2))
    h,=block('zero -3a/2','C',3,-1,[(-2,-2,-2,3),(-4,-4,-4,6)],[],
              (a,a,-3*a/2,a*Y,Y,2*(a+1)*Y,Z))
    eq(h,9*J*Y**4*Z*a**2*(a+1)*(13*a+8)/4)
    for sg in [1,-1]:
        a0=2*sg
        q,h,z=block('outside [-2,2] '+str(sg),'QCM',1 if sg==1 else 3,sg,
                          [(a0,a0,a0,2-a0)],[(sg,sg,sg,-sg)],
                          (a,a,2-a,a*Y,Y,2*(a+1)*Y,g/(2*(a+1)*Y)))
        co=[cancel(3*q/(Y**2*a)),cancel(-4*h/(J*Y**3*(a+1))),cancel(-3*z/Y**4)]
        assert all(f.free_symbols<={a,g,d} for f in co)
        M,b0=linear_eq_to_matrix(co,[g,d])
        det=factor(M.row_join(b0).det())
        print('signed determinant',det,flush=True)
        eq(det,9*a**3*(a+2)*(185*a**3+378*a**2+216*a+32))
def spin():
    q,h,m=block('bounded x,L and order 2','QCM',0,1,[(0,0,0,2)],[],
                (0,0,2,X,Y,X+Y,-(X**2+n**2)/(2*n)))
    y=X**2+n**2
    u,v,w=cancel(6*n**2*q/y**2),cancel(-8*n**3*h/y**3),cancel(8*n**4*m/y**4)
    eq(u,X**2-22*X*Y+16*Y**2+4*n**2)
    eq(v-u,-13*X*Y+2*n**2)
    eq(w-11*u,-151*X*Y+168*Y**2+17*n**2)
    q,h=block('bounded x,L and order (1,2)','QC',0,1,[(0,0,0,1),(0,0,0,2)],[],
               (0,0,c,J*n,Y,J*n+Y,Z))
    u=cancel(3*q/(2*Z**2))
    eq(2*h/Z**3-2*u,-13*J*Y*c*n+4*n**2)
    eq(u.subs(Y,-4*J*n/(13*c)),n**2*(24-141*c)/(169*c))
    for spin in [1,c]:
        V=[(0,0,0,1)] if spin==1 else [(0,0,0,0),(0,0,0,1)]
        q,h=block('bounded x,L, spin '+str(spin),'QC',0,1,V,[],
                 (0,0,spin,J*n,Y,J*n+Y,Z))
        sub={Y:J*n*r,symbols("b02"):symbols("b20")+r+J*B+Rational(1,2)}
        if spin==1:sub[symbols('b02')]+=(1+4*r)*Z**2
        eq(q.subs(sub),0)
        eq(q.diff(symbols('b02')),-2*n**2)
        v=factor(h.subs(sub))
        print('after Q',v,flush=True)
        if spin==1:
            eq(v,Z*n**2*(r+1)*(2*Z**2-9*r-4)/4)
        else:
            eq(v,Z*n**2*(c**2*r**2-2*c*r**2-c*r-8*r**2-12*r-4)/4)
def speed():
    q,h=block('fast b in (0,1)','QC',0,1,[(0,0,0,1),(0,1,1,1)],[],(b,b,1,X,Y,Y,Z))
    eq(q,2*Y**2*b*(4*Z**2+1)/3)
    eq(h,Y**2*Z*(16*Z**2*b+7*b+9)/4)
    q,h=block('fast b=1','QC',0,1,[(0,1,1,1)],[],(1,1,1,X,Y,Y,Z))
    eq(q,2*Y**2*(4*Y**2+4*Z**2+1)/3)
    eq(h,4*Y**2*Z*(Y**2+Z**2+1))
    h,=block('fast sublinear spin','C',0,1,[(0,1,1,0),(0,1,1,1)],[],(1,1,c,X,Y,Y,Z))
    eq(h.subs(Y,J/2),-Z*c*(c+2)*(c+3)/16)
    eq(h.subs(Y,-J/2),-Z*c*(c+2)*(c+3)/16)
    h,=block('fast zero signed root','C',2,-1,[(0,-2,-2,2)],[(0,-1,-1,1)],(b,b,-b,X,Y,2*Y,Z))
    eq(h,4*J*Y**4*Z*b**2*(b+2))
    for sg,j in [(1,1),(-1,-2)]:
        q,h=block('fast signed '+str(j),'QC',2,sg,[(0,j,j,2-j)],[(0,sg,sg,-sg)],
                  (b,b,2-b,X,Y,2*Y,Z))
        eq(q,2*Y**2*b*(8*Y*Z+1)/3)
        eq(h.subs(Z,-1/(8*Y)),-J*Y**3*b*(b+1)*(b+2)/2)
def zero():
    q,h,m=block('weak zero','QCM',0,-1,[(-2,-2,-2,-2)],[],
                    (-2,-2,-2,n*X,n*Y,n*(X+Y),n*(1-X**2-2*X*Y)/2))
    H=(X**2+1)*((X+2*Y)**2+1)
    vals=[cancel(6*q/(n**4*H)),cancel(-48*h/(n**5*H)),cancel(24*m/(n**6*H))]
    for f in vals:Poly(f,X,Y,domain=QQ)
    eq(vals[0],X**2+24*X*Y+64*Y**2+1)
    f,g=[Poly(resultant(vals[0],e,Y),X,domain=QQ) for e in vals[1:]]
    z=f.gcd(g).monic().as_expr()
    print('weak cofactor gcd',factor(z),flush=True)
    eq(z,(X**2+1)**3)
if __name__=='__main__':
    large()
    spin()
    speed()
    zero()
    print("ENDPOINT_BOUNDS_PASS",flush=True)
