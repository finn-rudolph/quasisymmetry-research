"""Validated continuation of the regular j=1 wave with Arb Taylor series."""
from flint import arb, acb, arb_series as series, ctx

def check(b,msg):
    if not b:
        print("INCONCLUSIVE",msg)
        raise SystemExit(3)

def LT(x,U,e):
    b=1+e*(x-U)
    f=1/(1+x*b*b)
    D=1+4*x
    l=b-2
    g=-f*(b*b+2*x*b*e)
    L=2*g+2*e/l-4/D
    Z=4*e*(l-4*x*b)/D-16*b*l/(D*D)-16*b*b/D+4*b*(2*l/D-b)*g
    T=(4+D*Z/(l*l)-2*L)/4
    return L,T

def wave(U,e,N=64):
    ctx.cap=N+2
    Y,P=arb(1),None
    x=arb(0)
    for it in range(300):
        rho=arb(1)/64 if it==0 else min((x+arb(1)/8)/5,x/2).mid()
        h=(rho/4).mid()
        last=(x+h>=U)
        if last:
            h=U-x
        # Complex box enclosing disk of convergence estimate
        pad=arb(0,rho)
        w=acb(x+pad,pad)
        L0,T0=LT(w,U,e)
        if it==0:
            g=2-rho*(abs(T0)+abs(L0))
            check(g>0,"initial analytic bound")
            M=1+(1+rho)*abs(T0)/g
        else:
            R=1+abs(2/w+L0)+abs(T0/w)
            M=(abs(Y)+abs(P))*(R*rho).exp()
        check(M.is_finite() and abs(h/rho)<arb("0.251"),"wave disk")
        err=arb(0,(2*M*(abs(h)/rho)**N).upper())
        L,T=LT(series([x,1]),U,e)
        if it:
            T=T/series([x,1])
            L=L+2/series([x,1])
        check(L.prec>=N and T.prec>=N,"wave truncation")
        yy=[Y]
        pp=[P] if it else []
        for n in range(N if not it else N-1):
            v=sum(T[n-i]*yy[i] for i in range(n+1))
            if it:
                v-=sum(L[n-i]*pp[i] for i in range(n+1))
                pp.append(v/(n+1))
            else:
                v-=sum(L[n-1-i]*pp[i] for i in range(n))
                pp.append(v/(n+2))
            if n<N-1:
                yy.append(pp[n]/(n+1))
        check(len(yy)==len(pp)==N,"Taylor length")
        def ev(a):
            ans=arb(0)
            for t in reversed(a):
                ans=h*ans+t
            return ans+err
        Y,P=ev(yy),ev(pp)
        x+=h
        if last:
            return U.sqrt()*Y,Y+2*U*P
    check(False,"wave step limit")
