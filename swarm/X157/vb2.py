from vbound import *
def check(src):
    r,F=src
    g=r.g
    R=r.red(F['C']-3*g['T0']*F['Q']/2)
    Z0=2*Z/(Y*(3*c-4))
    for t in [rat(101,100),rat(11,10),rat(119,100)]:
        w,v=at(r,R,wt(2-2*t,t,x=3*t-4))
        print('big',t,w,s.factor(coeff(r,v,env(Y,Z,2-2*c,2-2*c,c,Z0))),flush=True)
    B,H,W=s.symbols('b20 c30 W')
    F={n:f.subs(dict(j4=0)) for n,f in F.items()}
    def form(w,env):
        return {n:s.factor(coeff(r,at(r,f,w)[1],env)) for n,f in F.items()}
    E=form(wt(-s.S.Half,1),env(X+Y,X*(-Y/2-X)/2,-s.S.Half,-s.S.Half,1))
    def convert(z):
        f=s.Poly(s.expand(z.subs(Y,X*u)),X)
        m=min(t[0][0] for t in f.terms())
        return sum(v*W**((n-m)//4) for (n,),v in f.terms())
    E={k:convert(t) for k,t in E.items()}
    for n,t in E.items():print(n,s.factor(t))
    f,h,m,y=list(E.values())
    # nonzero X, U ≠ -2 as T matched
    j=s.symbols('j')
    A=s.groebner([f,h,m,y,1-j*W*(u+2)],j,W,H,B,u,order='grevlex')
    print('basis',len(A.polys),A.is_zero_dimensional,flush=True)
    if A.is_zero_dimensional:
        print(s.factor(A.fglm(order="lex").polys[-1].as_expr()),flush=True)
    else:
        for p in A.polys:print(s.factor(p.as_expr()))
    k=(c-2)/2
    E=form(wt(-rat(5,8),rat(3,4)),env(1+u,(k*u-1)/2,k,k,c,dx=1,factor=u))
    for n,t in E.items():print(n,s.factor(t.subs(H,B/3)),flush=True)
    N=[s.factor(E[n].subs(H,B/3)) for n in ['Q','M','N']]
    A=s.groebner(N,u,B,c)
    for p in A.polys:print(s.factor(p.as_expr()))
if __name__=='__main__':check(source())
