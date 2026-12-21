"""Finite ordinary Taylor arithmetic for the coefficients of quartic.md.

A real field has axes (radial, line label, magnetic time, component).
A Series adds a leading degree axis. No factorials in the stored coefficients.
No division by the expansion variable. All series in one expression have
the same degree bound. Angular products are evaluated at grid points.
"""
import numpy as np
from scipy import fft
from meridian import av, diff, dot, rot


class Series:
    __array_priority__ = 100

    def __init__(self, a):
        if a.ndim != 5:
            raise ValueError(f"Bad coefficient shape {a.shape}")
        self.a = a
        self.n = len(a)

    @classmethod
    def constant(cls, x, n):
        y = np.asarray(x)
        if y.ndim > 4:
            raise ValueError("Constant has too many axes")
        r = np.zeros((n,)+(1,)*(4-y.ndim)+y.shape, dtype=np.result_type(y,float))
        r[0] = y
        return cls(r)

    def __neg__(self):
        return Series(-self.a)

    def __add__(self, b):
        if isinstance(b, Series):
            if self.n != b.n:
                raise ValueError("Inconsistent truncations")
            return Series(self.a+b.a)
        shape = np.broadcast_shapes(self.a.shape, np.shape(b))
        ans = np.array(np.broadcast_to(self.a, shape), copy=True)
        ans[0] += b
        return Series(ans)

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self)+b

    def __mul__(self, b):
        if not isinstance(b, Series):
            return Series(self.a*b)
        a, b = self.a, b.a
        if len(a) != len(b):
            raise ValueError("Inconsistent truncations")
        out = a*b[0]
        for j in range(1,len(a)):
            out[j:] += a[:-j]*b[j]
        return Series(out)

    __rmul__ = __mul__

    def inverse(self):
        a = self.a
        b = np.empty_like(a)
        b[0] = 1/a[0]
        for j in range(1,self.n):
            b[j] = -np.sum(a[1:j+1]*b[j-1::-1],axis=0)*b[0]
        return Series(b)

    def sqrt(self):
        a = self.a
        b = np.empty_like(a)
        b[0] = np.sqrt(a[0])
        for j in range(1,self.n):
            b[j] = (a[j]-np.sum(b[1:j]*b[j-1:0:-1],axis=0))/(2*b[0])
        return Series(b)

    def sincos(self):
        a = self.a
        s, c = np.empty_like(a), np.empty_like(a)
        s[0], c[0] = np.sin(a[0]), np.cos(a[0])
        da = a[1:]*np.arange(1,self.n).reshape((-1,1,1,1,1))
        for j in range(1,self.n):
            s[j] = np.sum(da[:j]*c[j-1::-1],axis=0)/j
            c[j] = -np.sum(da[:j]*s[j-1::-1],axis=0)/j
        return Series(s), Series(c)

    def exp(self):
        a = self.a
        b = np.empty_like(a)
        b[0] = np.exp(a[0])
        da = a[1:]*np.arange(1,self.n).reshape((-1,1,1,1,1))
        for j in range(1,self.n):
            b[j] = np.sum(da[:j]*b[j-1::-1],axis=0)/j
        return Series(b)

    def __truediv__(self, b):
        return self*b.inverse() if isinstance(b, Series) else Series(self.a/b)

    def __rtruediv__(self, b):
        return self.inverse()*b

    def __pow__(self, n):
        if n == 1:
            return self
        if n == 0:
            return Series.constant(1., self.n)
        if n < 0:
            return self.inverse()**(-n)
        c = self**(n//2)
        return c*c if n%2 == 0 else c*c*self

    def shift(self, n=1):
        """Multiply by epsilon**n and truncate."""
        if n == 0:
            return self
        b = np.zeros_like(self.a)
        b[n:] = self.a[:-n]
        return Series(b)

    def dt(self, order=1, modes=None):
        return Series(diff(self.a, order, modes))

    def rot(self):
        return Series(rot(self.a))

    def av(self):
        return Series(av(self.a))

    def part(self, j):
        return Series(self.a[...,j:j+1])

    def da(self, periods):
        n = self.a.shape[2]
        k = fft.rfftfreq(n, d=1/n)
        if n%2 == 0:
            k[-1] = 0
        y = fft.rfft(self.a,axis=2)*(1j*periods*k)[None,None,:,None,None]
        return Series(fft.irfft(y, n, axis=2))

    def value(self, eps):
        y = np.zeros_like(self.a[0])
        for a in self.a[::-1]:
            y = y*eps + a
        return y


def vec(*args):
    return Series(np.concatenate(np.broadcast_arrays(*(c.a for c in args)),axis=-1))


def cross(x,y):
    a,b,c = (x.part(j) for j in range(3))
    d,e,f = (y.part(j) for j in range(3))
    return vec(b*f-c*e, c*d-a*f, a*e-b*d)


def product(x,y):
    return Series(np.sum((x*y).a,axis=-1,keepdims=True))


def kepler(s, t, k, e02=1/9):
    """Match t = theta + e sin(theta) by Newton in a truncated ring."""
    e = (2*s/k+e02).sqrt()
    I = (1-(1+k*k)*e*e).sqrt()
    theta = e*0+t
    for _ in range(8):
        S,C = theta.sincos()
        theta = theta-(theta+e*S-t)/(1+e*C)
    S,C = theta.sincos()
    return vec(e+C,I*S,-k*e*S)


class RotSurface:
    """Rotational surface operators and scalar directional derivatives."""
    def __init__(self, x):
        T,U = x.dt(), x.rot()
        self.T, self.U = T,U
        tt, ut = T.dt(), T.rot()
        a,b,c = product(T,T), product(T,U), product(U,U)
        h = (a*c-b*b).inverse()
        N = self.N = cross(T,U)*h
        l,m,o = self.l,self.m,self.o = c*h,-b*h,a*h
        f,g = -2*product(tt,N), -2*product(ut,N)
        k1,k2 = l*f+m*g, m*f+o*g
        ra,la = k2.av()/o.av(), -m.av()/o.av()
        mu1,mu2 = k1-ra*m, k2-ra*o
        v1,v2 = self.v1,self.v2 = l+la*m, m+la*o
        self.D,self.Q = mu1.av(),v1.av()
        self.eta1, self.eta2 = (-mu1).dt(-1),(-mu2).dt(-1)
        self.xi1, self.xi2 = (-v1).dt(-1),(-v2).dt(-1)
        self.G = N+T*self.eta1+U*self.eta2
        self.A = T*self.xi1+U*self.xi2
        ic = c.inverse()
        M = ic.av()
        Theta = o.av()/M
        self.BT = h.av()/Theta
        self.H = M/(2*Theta)*(T*m.dt(-1)+U*(o-Theta*ic).dt(-1))
        # Adjoint after moving the time derivative of (delta T,delta U)
        # off the two inputs. The same row is used in meridian.Surface.
        V = T*v1+U*v2
        P = tt*v1+ut*v2
        at,au = T*l+U*m, T*m+U*o
        Z = T*mu1+U*mu2
        pn = 2*product(P,N)
        self.D1 = 2*N*product(P,at)+pn*at-Z*v1-V*mu1+2*(N*v1).dt()
        self.D2 = 2*N*product(P,au)+pn*au-Z*v2-V*mu2+2*(N*v2).dt()

    def dD(self, y):
        return (product(self.D1,y.dt())+product(self.D2,y.rot())).av()

    def velocities(self, fp, Y, yp):
        a,b = fp-self.dD(self.G), yp-2*Y*self.D
        c,d = 2*Y*self.Q, 1+Y*self.BT
        ad,hd = self.dD(self.A), self.dD(self.H)
        den = (ad*d-hd*c).inverse()
        zeta,sigma = (a*d-b*hd)*den, (b*ad-a*c)*den
        beta = -self.D-zeta*self.Q-sigma*self.BT/2
        return self.G+zeta*self.A+sigma*self.H, beta,zeta


class Increment:
    """Surface differences divided by epsilon**power, with the factor kept formal.

    Input x is the rotational surface, y the displacement divided by
    epsilon**power. This evaluates the difference in S between x + e**power y
    and x without separately computing power extra orders. It avoids
    cancellation. Fields with a d prefix are increments and l,m,o,v1,v2
    are full shifted fields.
    """
    def __init__(self, base, y, periods, power=6):
        s = base
        T,U = s.T,s.U
        t = self.T = y.dt()
        u = self.U = y.rot()+y.da(periods)
        tt,ut = t.dt(),u.dt()
        a,b,c = product(T,T),product(T,U),product(U,U)
        da = 2*product(T,t)+product(t,t).shift(power)
        db = product(U,t)+product(T,u)+product(t,u).shift(power)
        dc = 2*product(U,u)+product(u,u).shift(power)
        dh = a*dc+c*da-2*b*db+(da*dc-db*db).shift(power)
        dn = cross(T,u)+cross(t,U)+cross(t,u).shift(power)
        inverse = (a*c-b*b+dh.shift(power)).inverse()
        dn = self.dN = (dn-s.N*dh)*inverse
        dl,dm,do = (dc-s.l*dh)*inverse,(-db-s.m*dh)*inverse,(da-s.o*dh)*inverse
        self.l,self.m,self.o = l,m,o = s.l+dl.shift(power),s.m+dm.shift(power),s.o+do.shift(power)
        Tt,Ut = T.dt(),U.dt()
        f,g = -2*product(Tt,s.N),-2*product(Ut,s.N)
        df = -2*(product(tt,s.N)+product(Tt,dn)+product(tt,dn).shift(power))
        dg = -2*(product(ut,s.N)+product(Ut,dn)+product(ut,dn).shift(power))
        ra = (s.m*f+s.o*g).av()/s.o.av()
        la = -s.m.av()/s.o.av()
        dk1,dk2 = l*df+m*dg+dl*f+dm*g, m*df+o*dg+dm*f+do*g
        dra = (dk2.av()-ra*do.av())/o.av()
        dla = (-dm.av()-la*do.av())/o.av()
        dv1,dv2 = dl+la*dm+dla*m, dm+la*do+dla*o
        mu1,mu2 = dk1-ra*dm-dra*m,dk2-ra*do-dra*o
        self.dD,self.dQ = mu1.av(),dv1.av()
        self.v1,self.v2 = s.v1+dv1.shift(power),s.v2+dv2.shift(power)
        self.deta1,self.deta2 = (-mu1).dt(-1),(-mu2).dt(-1)
        self.dxi1,self.dxi2 = (-dv1).dt(-1),(-dv2).dt(-1)

    def correction(self, gamma1, gamma2, beta, zeta):
        """Here beta and zeta are divided by their common power of epsilon."""
        f = (beta+zeta*self.l)*gamma2-zeta*self.m*gamma1
        g = zeta*(self.m*gamma2-self.o*gamma1)
        scale = g.av()/self.o.av()
        return (f-scale*self.m).dt(-1),(g-scale*self.o).dt(-1)

