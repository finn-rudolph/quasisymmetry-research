"""High precision internal checks. From the repository root
SW_MEM_GB=1 swarm/sw run X146 -u swarm/X146/checks.py > swarm/X146/checks.txt
"""
from functools import lru_cache
import itertools
import mpmath as mp

mp.mp.dps = 66
pi, J = +mp.pi, mp.j
sin, cos, sinh, cosh = mp.sin, mp.cos, mp.sinh, mp.cosh
sn, cn, dn = [mp.ellipfun(code) for code in ("sn", "cn", "dn")]
rt, diff, D = mp.sqrt, mp.diff, mp.mpf
pr = lambda value: mp.nstr(value, 14)
errors = {}


def check(group, *values):
    errors[group] = max(errors.get(group, 0), *map(abs, values))


@lru_cache(None)
def nodes(count):
    xs, ws = mp.gauss_quadrature(count, "legendre")
    return [((x+1)/2, w/2) for x, w in zip(xs, ws)]


class Web:
    def __init__(self, name, k, mg, u, v, phase=0, N=1):
        self.name, self.k, self.g = name, k, mg
        self.m, self.u, self.v = k*k, u, v
        self.K, self.Kp = mp.ellipk(k*k), mp.ellipk(1-k*k)
        self.L = 8*mp.ellipk(1-mg) if mg else 2*pi
        self.N, self.delta = N, self.Kp*phase
        self.c = 4*N*self.Kp/self.L

    def cart(self, u, v, z):
        if not self.g:
            return (sinh(u)*cos(z)-sinh(v)*sin(z),
                    sinh(u)*sin(z)-sinh(v)*cos(z),
                    sinh(u)*sinh(v)+sin(2*z)/2)
        g = self.g
        R, S, t = (u+v)/4, (u-v)/4, z/2+self.L/16
        return (cn(R,g)*sn(t,1-g)*dn(S,g)/sn(R,g),
                dn(R,g)*cn(t,1-g)*cn(S,g)/sn(R,g),
                dn(t,1-g)*sn(S,g)/sn(R,g))

    def lam(self, a):
        uv = self.u+self.v+a/self.c
        return 1/sn(uv/4,self.g)**2 if self.g else 2*cosh(uv)

    def nu(self, d):
        uv = self.u-self.v+d/self.c
        return self.g*sn(uv/4,self.g)**2 if self.g else -2*cosh(uv)

    def mu(self, tau):
        z = (tau-self.delta)/self.c
        return dn(z/2+self.L/16,1-self.g)**2 if self.g else 2*sin(2*z)

    def metric(self, u, v, z):
        x, y, tau = self.args(u,v,z)
        l, n, m = self.lam(x+y), self.nu(x-y), self.mu(tau)
        return (l-n)/4, (l+n-2*m)/4, (l-m)*(m-n)/4

    def args(self, u, v, z):
        return self.c*(u-self.u), self.c*(v-self.v), self.c*z+self.delta

    def physical(self, x, y, tau):
        return self.u+x/self.c, self.v+y/self.c, (tau-self.delta)/self.c

    def potential(self, u, v, z):
        x, y, tau = self.args(u,v,z)
        return sum(mp.im(mp.log(dn(t,self.m)-self.k*cn(t,self.m)))
                   for t in (self.K+x+J*tau, self.K+y+J*(tau+self.Kp)))/(self.c*self.k)

    def derivatives(self, x, y, tau):
        s1 = sn(self.K+x+J*tau,self.m)
        s2 = sn(self.K+y+J*(tau+self.Kp),self.m)
        return mp.im(s1), mp.im(s2), mp.re(s1+s2)

    def label(self, x, y, tau):
        p, q = cn(x,self.m)/dn(x,self.m), dn(y,self.m)/(self.k*cn(y,self.m))
        r, c, L = [f(tau,1-self.m) for f in (sn,cn,dn)]
        return L*(q-p)/rt((c*c+self.m*p*p*r*r)*(c*c+self.m*q*q*r*r))

    def field(self, u, v, z):
        b,e,A = self.derivatives(*self.args(u,v,z))
        P,E,det = self.metric(u,v,z)
        return (b-E/P*e)/det, (e-E/P*b)/det, A/det

    def F(self, u, v, z):
        return mp.fdot(self.field(u,v,z), self.derivatives(*self.args(u,v,z)))

    def Q(self, a):
        w = self.K+a/2+J*self.Kp/2
        return -(cn(w,self.m)*dn(w,self.m)/sn(w,self.m))**2

    def local_tests(self):
        x,y,t = D(".071"), D("-.023"), D(".27")*self.Kp
        u,v,z = self.physical(x,y,t)
        P,E,det = self.metric(u,v,z)
        g = mp.matrix([[P**2,P*E,0],[P*E,P**2,0],[0,0,det]])
        point = (u,v,z)
        orders = [(1,0,0),(0,1,0),(0,0,1)]
        jac = mp.matrix([[diff(lambda *p: self.cart(*p)[row],point,i)
                          for i in orders] for row in range(3)])
        check("map metric",mp.norm(jac.T*jac-g),abs(mp.det(jac))-P*det)
        potential_grad = mp.matrix([diff(self.potential,point,i) for i in orders])
        B = mp.matrix(self.field(*point))
        check("potential and field",mp.norm(potential_grad-g*B),
              self.F(*point)-mp.norm(jac*B)**2)

        def flux(p, j):
            P,_,det = self.metric(*p)
            return P*det*self.field(*p)[j]
        check("divergence",sum(diff(lambda *p: flux(p,j),point,i)
                               for j,i in enumerate(orders))/(P*det))
        sx,sy,st = [diff(self.label,(x,y,t),i) for i in orders]
        s = self.label(x,y,t)
        check("label", self.c*mp.fdot(B,[sx,sy,st]),self.label(0,0,t)-(1/self.k-1))
        H = self.m*s*s
        b,e,A = self.derivatives(x,y,t)
        Z = 2*self.K+2*J*(t-self.Kp/2)
        check("Abel squares", ((sx-sy)/A)**2+self.Q(x+y)-H,
              ((sx+sy)/A)**2+self.Q(x-y)-H, -(sx/b)**2+self.Q(Z)-H)
        wa = (B[0]+B[1])*A/(sx-sy)
        wd = (B[0]-B[1])*A/(sx+sy)
        wt = -2*b*B[2]/sx
        check("Abel sums", wa+wd+wt,
              self.lam(x+y)*wa+self.nu(x-y)*wd+self.mu(t)*wt)
        # Direct sample of the two-pole path in sections 3.
        tval = D("1e18")
        residue = 1/(self.k*self.c)
        w = mp.ellipf(mp.asin(1/(self.k*tval)),self.m)
        w2 = mp.ellipf(mp.asin(1/(self.k*(tval+s))),self.m)
        check("pole inverse",1/(self.k*sn(w,self.m)*tval)-1,
              1/(self.k*sn(w2,self.m)*(tval+s))-1,
              tval*w/self.c-residue,(tval+s)*w2/self.c-residue)
        self.jet_test(x,y)

    def jet_test(self, x, y):
        u,v,z = self.physical(x,y,D(0))
        P,E,det = self.metric(u,v,z)
        h=E/P
        h1 = diff(lambda w:self.metric(u,v,z+w)[1],0)/P
        p = lambda w: cn(x+self.c*w,self.m)/dn(x+self.c*w,self.m)
        q = lambda w: dn(y+self.c*w,self.m)/(self.k*cn(y+self.c*w,self.m))
        A = p(0)+q(0)
        a,b,c = diff(p,0),diff(q,0),diff(p,0,2)+diff(q,0,2)
        R = a*a+b*b-2*h*a*b

        # Get the actual line through third order by differentiating its
        # transverse ODE, independently of the displacement expansion.
        def vel(i, U, V, Z):
            f = self.field(U,V,Z)
            return f[i]/f[2]
        second = [diff(lambda w:vel(i,u,v,z+w),0) for i in range(2)]
        third = [diff(lambda w:vel(i,u+second[0]*w*w/2,
                                     v+second[1]*w*w/2,z+w),0,2) for i in range(2)]

        def path(w):
            return (u+second[0]*w*w/2+third[0]*w**3/6,
                    v+second[1]*w*w/2+third[1]*w**3/6,z+w)
        check("ODE displacements",second[0]-(a-h*b)/A,second[1]-(b-h*a)/A,
              third[0]+2*h1*b/A,third[1]+2*h1*a/A)
        C1,C2,C3 = [diff(lambda w:det/self.metric(*path(w))[2],0,j)/mp.factorial(j)
                    for j in range(1,4)]
        ell = C1/A
        T = 2*(2*R-A*c)/A**4+2*C2/A**2
        U = (-20*h1*a*b+6*C1*(2*R-A*c)-C1*(3*R-A*c))/A**5+6*C3/A**3
        direct = lambda w: self.F(*path(w))/self.F(u,v,z)
        phi = lambda w: self.potential(*path(w))
        check("potential-time jets",diff(phi,0)-A,diff(phi,0,2),
              diff(phi,0,3)-(3*R-A*c)/A, ell-diff(direct,0)/A,
              T-diff(direct,0,2)/A**2,
              U-(diff(direct,0,3)-ell*diff(phi,0,3))/A**3)

    def periods(self, count, radius, direct):
        # radius = s - s0. Flux derivatives from the two independent
        # paper ribbons and the separated periods in periods.md.
        k,m,c = self.k,self.m,self.c
        s = (1/k-1)+radius
        alpha,beta,H = (1-k)**2,(1+k)**2,m*s*s
        bar = 4*k/beta
        T = L = tor = pol = circ = D(0)
        for t, wt in nodes(count):
            theta = pi*t/2
            ss,cc = sin(theta),cos(theta)
            value = alpha+(H-alpha)*ss**2
            a = 2*mp.ellipf(mp.asin(rt((value-alpha)/(bar*value))),bar)/rt(beta)
            T += wt*2*pi*(self.lam(a)+self.lam(-a)-self.nu(a)-self.nu(-a))/rt(value*(beta-value))
            if direct:
                p,q = 1-radius*ss**2,1/k+radius*cc**2
                x = self.K-mp.ellipf(mp.asin(p),m)
                y = self.K-mp.ellipf(mp.asin(1/(k*q)),m)
                den = rt((1-p*p)*(1-m*p*p)*(1-q*q)*(1-m*q*q))
                for X,Y in itertools.product((x,-x),(y,-y)):
                    u,v,z = self.physical(X,Y,D(0))
                    P = self.metric(u,v,z)[0]
                    tor += wt*pi*P*(p+q)*radius*ss*cc/den
            for j in range(4*self.N):
                tau = (j+t)*self.Kp
                r,co,Lam = [f(tau,1-m) for f in (sn,cn,dn)]
                w = wt*self.Kp
                omega = 2*r*co/rt(Lam**2-H*r*r*co*co)
                L += w*self.mu(tau)*omega
                if direct:
                    p = (Lam**2/k-s*rt(Lam**2-H*r*r*co*co))/(Lam**2-H*r*r)
                    x = self.K-mp.ellipf(mp.asin(p),m)
                    u,v,z = self.physical(x,0,tau)
                    E = self.metric(u,v,z)[1]
                    sx = -cn(self.K+x,m)*dn(self.K+x,m)*Lam*(co**2+k*p*r*r)/(co**2+m*p*p*r*r)**D("1.5")
                    b = self.derivatives(x,0,tau)[0]
                    pol += w*E*b/sx
                    circ += w*self.derivatives(0,0,tau)[2]/c
        if direct:
            check("flux derivatives", (tor-T/4)/T,(pol-L/4)/T)
            check("circulation", circ/(4*pi*self.N/(c*k))-1)
        return L/T

    def run(self):
        print(self.name)
        self.local_tests()
        radius = D(".0005")
        a = self.periods(58,radius,False)
        b = self.periods(88,radius,True)
        check("quadrature change",a-b)
        at_axis = self.periods(88,D(0),False)
        print("  Lb/T axis and s0+0.0005", pr(at_axis),pr(b))
        if not self.g:
            target = (cos(pi*self.delta/self.Kp)/(cosh(self.u)*cosh(self.v)*cosh(2*self.K/self.c))
                      if self.N==1 else 0)
            check("paraboloid formula",b-target,at_axis-target)
        if self.name.startswith("paper parab"):
            check("paper axis targets",abs(b)-1/rt(5))
        if self.name.startswith("paper exact"):
            check("paper axis targets",abs(at_axis)-rt(2)/7)
        if "aligned" in self.name:
            check("aligned return",b,at_axis)


def main():
    k = rt(mp.mfrom(q=mp.exp(-5*pi/2)))
    u = mp.acosh(rt(5)/cosh(2*pi/5))
    e = 2*mp.ellipf(pi/4,D(".5"))
    g = 3-2*rt(2)
    f = 2*mp.ellipf(mp.asin(1/rt(21*rt(2)-28)),g*g)
    cases = [Web("paper paraboloid",k,None,u,D(0)),
             Web("paper reference ellipsoid",D(".5"),D(".5"),e,e),
             Web("paper exact-transform ellipsoid",g,g*g,f,f),
             Web("aligned commensurate ellipsoid",g,g*g,f,f,D(".5")),
             Web("shifted paraboloid",D(".51"),None,D("1.3"),D("-.21"),D(".137")),
             Web("N=2 paraboloid",D(".51"),None,D("1.3"),D("-.21"),D(".137"),2),
             Web("N=2 ellipsoid",D(".49"),D(".32"),D("1.5"),D("1.3"),D(".137"),2)]
    print("mpmath",mp.__version__,"digits",mp.mp.dps)
    for case in cases:
        case.run()
    for label,error in sorted(errors.items()):
        print(label,pr(error))
    assert max(errors.values()) < D("1e-30"), "check discrepancy"
    print("PASS")


if __name__ == "__main__":
    main()
