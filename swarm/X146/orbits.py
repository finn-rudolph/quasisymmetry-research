"""Direct magnetic time and full-circuit strength moments on selected closed lines.
Numerical only. Taylor truncation is tested by varying the order, not enclosed.
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X146 -u swarm/X146/orbits.py > swarm/X146/orbits.txt
"""
from flint import arb, arb_series, ctx
from checks import mp, sn, cn, dn, rt, pi, Web, D, pr

ctx.prec = 205


def num(x):
    return arb(mp.nstr(x,60))


def real(x):
    return mp.mpf(x.mid().str(55,radius=False))


def rhs(web, const, vector):
    # Independent variable tau. p+ib and q+ie are the ORIGINAL sn profiles.
    # j+it and l+iw their complex derivatives in their arguments.
    k2,c,g = const
    x,y,p,b,j,t,q,e,l,w,L,dL,V,dV,M,dM,time,phi,moment = vector
    A = p+q
    h = (L+V-2*M)/(L-V)
    dx = (b-h*e)/A
    dy = (e-h*b)/A
    den = (L-M)*(M-V)/4
    f = b*b+e*e-2*h*b*e+A*A
    def profile(P,B,J,T,du):
        # sn''(z) = 2m sn(z)^3 - (1+m)sn(z).
        p2,b2 = P*P,B*B
        dp = (2*k2*(p2-3*b2)-(1+k2))*P
        db = (2*k2*(3*p2-b2)-(1+k2))*B
        return [J*du-T,T*du+J,dp*du-db,db*du+dp]

    if web.g:
        def second(r):
            return 6*r*r-4*(1+g)*r+2*g
        a,d,z = (dx+dy)/(4*c),(dx-dy)/(4*c),1/(2*c)
        geo = [dL*a,second(L)*a,dV*d,second(V)*d,dM*z,-second(M)*z]
    else:
        a,d,z = (dx+dy)/c,(dx-dy)/c,1/c
        geo = [dL*a,L*a,dV*d,V*d,dM*z,-4*M*z]
    return [dx,dy]+profile(p,b,j,t,dx)+profile(q,e,l,w,dy)+geo+[
        den/(c*A),f/(c*A),f*f/(c*A*den)]


def integrate(web,x0,y0,circuits,order,per_quarter):
    c,m = web.c,web.m
    p = lambda x: sn(web.K+x,m)
    q = lambda y: 1/(web.k*sn(web.K+y,m))
    a,d = x0+y0,x0-y0
    speed = 4*c if web.g else c
    geometry = [web.lam(a),mp.diff(web.lam,a)*speed,
                web.nu(d),mp.diff(web.nu,d)*speed,web.mu(0),
                mp.diff(web.mu,0)*(2*c if web.g else c)]
    init = [x0,y0,p(x0),0,mp.diff(p,x0),0,
            q(y0),0,mp.diff(q,y0),0]+geometry+[0,0,0]
    y = list(map(num,init))
    step = num(web.Kp/per_quarter)
    const = (num(m),num(c),num(web.g or 0))
    err = D(0)
    sample = []
    size = 4*web.N*per_quarter
    for n in range(circuits*size):
        if n%size == 0:
            sample.append((real(y[0]),real(y[1])))
        ctx.cap = order+1
        series = [arb_series([v]) for v in y]
        for i in range(order):
            ctx.cap = i+1
            deriv = rhs(web,const,series)
            for f,v in zip(series,deriv):
                f[i+1] = v[i]/(i+1)
        ctx.cap = order+1
        def horner(f):
            value = f[order]
            for j in range(order-1,-1,-1):
                value = value*step+f[j]
            # Discard radii. This is a numerical convergence check.
            return value.mid()
        y = list(map(horner, series))
        if (n+1)%per_quarter == 0:
            tau = ((n+1)//per_quarter)*web.Kp
            err = max(err,abs(web.label(real(y[0]),real(y[1]),tau)-web.label(x0,y0,0)))
    end = list(map(real,y))
    err = max(err,abs(end[-2]-circuits*4*pi*web.N/(c*web.k)),
              *(abs(t-u) for t,u in zip(end[:-3],init[:-3])))
    return err,end[-3],end[-1],sample


def check_case(web,n,per):
    print(web.name,"circuits",n)
    s = 1/web.k-1+D(".012")
    cases = [(web.K-mp.ellipf(mp.asin(1/web.k-s),web.m),D(0)),
             (D(0),web.K-mp.ellipf(mp.asin(1/(web.k*(1+s))),web.m))]
    values=[]
    for x,y in cases:
        first = integrate(web,x,y,n,32,per)
        second = integrate(web,x,y,n,42,per)
        err = max(second[0],first[0],abs(first[1]-second[1]),abs(first[2]-second[2]))
        print("  initial x,y",pr(x),pr(y))
        print("  max defect/change",pr(err))
        print("  magnetic time, integral F^2 dt",pr(second[1]),pr(second[2]))
        if n>1:
            print("  circuit starts",[(pr(a),pr(b)) for a,b in second[-1]])
        assert err < D("1e-24"),"insufficient Taylor precision"
        values.append(second)
    print("  differences",pr(values[0][1]-values[1][1]),pr(values[0][2]-values[1][2]))


if __name__ == "__main__":
    g = 3-2*rt(2)
    f = 2*mp.ellipf(mp.asin(1/rt(21*rt(2)-28)),g*g)
    check_case(Web("aligned elliptic, commensurate",g,g*g,f,f,D(".5")),1,32)
    k = rt(mp.mfrom(q=mp.exp(-5*pi/2)))
    u = mp.acosh(4/mp.cosh(2*pi/5))
    check_case(Web("rational paraboloid",k,None,u,D(0)),4,32)
    print("PASS")
