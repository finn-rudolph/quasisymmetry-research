"""Spot checks on the angular minors and the two endpoint orders.
SW_MEM_GB=1 swarm/sw run X146 -u swarm/X146/section_checks.py > swarm/X146/section_checks.txt
"""
from checks import Web, mp, rt, D, J, pi, sn, cn, dn, diff, pr


def minor(web):
    s = 1/web.k-1+D(".002")
    rows = []
    for portion in [D(".17"),D(".63")]:
        p = 1-D(".002")*portion
        q = p+s
        x = web.K-mp.ellipf(mp.asin(p),web.m)
        y = web.K-mp.ellipf(mp.asin(1/(web.k*q)),web.m)
        u,v,z = web.physical(x,y,D(0))
        P,E,det = web.metric(u,v,z)
        A = p+q
        fu = diff(lambda r:web.F(r,v,z),u)
        fv = diff(lambda r:web.F(u,r,z),v)
        fz = diff(lambda r:web.F(u,v,r),z)
        pu = web.c*cn(web.K+x,web.m)*dn(web.K+x,web.m)
        qv = -web.c*web.k*q*q*cn(web.K+y,web.m)*dn(web.K+y,web.m)
        rows.append((fz/A,(pu*fv+qv*fu)/(P*A)))
        assert abs(web.label(x,y,D(0))-s)<mp.mpf("1e-55")
    value = mp.det(mp.matrix(rows))
    print(web.name,"minor",pr(value))
    assert abs(value)>mp.mpf("1e-8")


def endpoint(web, zero):
    s = 1/web.k-1+D(".002")
    r = 1/(web.k*web.c)
    u,v,z = web.physical(-web.K+J*web.Kp,-web.K,D(0))
    P0,E0,D0 = web.metric(u,v,z)
    inv = lambda t: mp.ellipf(mp.asin(1/(web.k*t)),web.m)/web.c
    def coord(t):
        return (u+inv(t),v+inv(t+s),z)
    def metric(t):
        return web.metric(*coord(t))
    if zero == "D":
        # Section eq. (1) has leading coefficient 6 D_1 at a simple zero.
        D1 = diff(lambda w:web.metric(u+r*w,v+r*w,z)[2],0)
        t = D("1e20")
        lhs = 4*metric(t)[2]-(2*t+s)*diff(lambda h:metric(h)[2],t)
        err = abs(t*lhs-6*D1)
        print(web.name,"|D*|, |D1|, scaled LHS error",pr(abs(D0)),pr(abs(D1)),pr(err))
        assert abs(D0)<D("1e-50") and abs(D1)>D(".001") and err<D("1e-15")
    else:
        # The exact differentiated formula including all metric terms,
        # cleared by PD, with P* zero at an aligned phase.
        assert zero == "P"
        t = D("1e20")
        U,V,Z = coord(t)
        P,E,D0t = web.metric(U,V,Z)
        a = -web.c*rt((1-t*t)*(1-web.m*t*t))
        b = -web.c*rt((1-(t+s)**2)*(1-web.m*(t+s)**2))
        c = lambda w:web.c**2*w*(2*web.m*w*w-1-web.m)
        A = 2*t+s
        Du = diff(lambda h:web.metric(h,V,Z)[2],U)
        Dv = diff(lambda h:web.metric(U,h,Z)[2],V)
        Dzz = diff(lambda h:web.metric(U,V,h)[2],Z,2)
        val = (4*P*(a*a+b*b)-8*E*a*b-2*P*A*(c(t)+c(t+s))
               -A*((P*a-E*b)*Du+(P*b-E*a)*Dv+P*A*Dzz)/D0t)
        err = abs(val/t**4+8*(P0+E0)/r**2)
        print(web.name,"|P*|, |D*|, scaled second derivative error",pr(abs(P0)),pr(abs(D0)),pr(err))
        assert abs(P0)<D("1e-50") and abs(D0)>D(".001") and err<D("1e-15")


if __name__ == "__main__":
    print("mpmath",mp.__version__,"digits",mp.mp.dps)
    k = rt(mp.mfrom(q=mp.exp(-5*pi/2)))
    u = mp.acosh(rt(5)/mp.cosh(2*pi/5))
    e = 2*mp.ellipf(pi/4,D(".5"))
    g = 3-2*rt(2)
    f = 2*mp.ellipf(mp.asin(1/rt(21*rt(2)-28)),g*g)
    minor(Web("paper paraboloid",k,None,u,D(0)))
    minor(Web("paper reference ellipsoid",D(".5"),D(".5"),e,e))
    minor(Web("paper exact-transform ellipsoid",g,g*g,f,f))
    endpoint(Web("paraboloid simple zero",k,None,2*pi/5,D(0)),"D")
    endpoint(Web("paraboloid P zero",k,None,pi/5,D(0),D(".5")),"P")
    kg = mp.ellipk(D(".5"))
    k = rt(mp.mfrom(q=mp.exp(-2*pi/3)))
    endpoint(Web("ellipsoid simple zero",k,D(".5"),kg,kg),"D")
    print("PASS")
