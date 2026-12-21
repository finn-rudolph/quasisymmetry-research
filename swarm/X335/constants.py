"""Certified constants for the Kepler core construction. See constants.md.
SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/constants.py
"""
import sys

from flint import acb, acb_series, arb, ctx


def require(test, label):
    if not test:
        print("FAIL or undecided", label, flush=True)
        sys.exit(3)


class Grid:
    """An analytic function on a closed strip.

    At each mesh point / strip box keep a local Taylor series in the angle.
    The values on the boxes certify analyticity and the quadrature error.
    """

    n = 2048
    boxes = 384

    def __init__(self, values):
        self.v = values

    @classmethod
    def trig(cls):
        pi = arb.pi()
        theta = [acb(2*pi*i/cls.n) for i in range(cls.n)]
        theta += [acb((2*i+1)*pi/cls.boxes + arb(0, pi/cls.boxes), arb(0, cls.width))
                  for i in range(cls.boxes)]
        pairs = [acb_series([x, 1]).sin_cos() for x in theta]
        return cls([a for a, _ in pairs]), cls([a for _, a in pairs])

    def __add__(self, other):
        if isinstance(other, Grid):
            return Grid([x+y for x, y in zip(self.v, other.v)])
        return Grid([x+other for x in self.v])

    __radd__ = __add__

    def __neg__(self):
        return Grid([-x for x in self.v])

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return (-self)+other

    def __mul__(self, other):
        if isinstance(other, Grid):
            return Grid([x*y for x, y in zip(self.v, other.v)])
        return Grid([x*other for x in self.v])

    __rmul__ = __mul__

    def inv(self):
        require(all(x.prec > 0 and not x[0].contains(0) for x in self.v), "nonzero strip divisor")
        return Grid([x.inv() for x in self.v])

    def __truediv__(self, other):
        if isinstance(other, Grid):
            return self*other.inv()
        return Grid([x/other for x in self.v])

    def __rtruediv__(self, other):
        return self.inv()*other

    def diff(self):
        require(all(x.prec > 1 for x in self.v), "enough angular jet coefficients")
        return Grid([x.derivative() for x in self.v])

    def av(self):
        require(all(x.prec > 0 and x[0].is_finite() for x in self.v), "analytic grid values")
        y = sum(x[0] for x in self.v[:self.n])/self.n
        require(y.imag.contains(0), "real quadrature")
        bound = max(x[0].abs_upper() for x in self.v[self.n:])
        # Inflate for the aliased modes j = +/-n, +/-2n, ...
        error = 2*bound/((self.n*self.width).exp()-1)
        return y.real + arb(0, error)


class Jet:
    """Coefficients of 1, u, v, uv for u^2=v^2=0, over grids or real balls."""
    def __init__(self, f, u=0, v=0, w=0):
        self.f, self.u, self.v, self.w = f, u, v, w

    def __add__(self, other):
        if isinstance(other, Jet):
            return Jet(self.f+other.f, self.u+other.u, self.v+other.v, self.w+other.w)
        return Jet(self.f+other, self.u, self.v, self.w)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.f, -self.u, -self.v, -self.w)

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return (-self)+other

    def __mul__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.f*b, self.u*b, self.v*b, self.w*b)
        return Jet(self.f*b.f, self.f*b.u+self.u*b.f, self.f*b.v+self.v*b.f,
                   self.f*b.w+self.w*b.f+self.u*b.v+self.v*b.u)

    __rmul__ = __mul__

    def inv(self):
        if isinstance(self.f, arb):
            require(not self.f.contains(0), "nonzero scalar divisor")
        h = 1/self.f
        return Jet(h, -self.u*h*h, -self.v*h*h, (2*self.u*self.v*h-self.w)*h*h)

    def __truediv__(self, other):
        return self*other.inv()

    def diff(self):
        return Jet(*(x.diff() if isinstance(x, Grid) else 0
                     for x in (self.f, self.u, self.v, self.w)))

    def av(self):
        return Jet(*(x.av() if isinstance(x, Grid) else x
                     for x in (self.f, self.u, self.v, self.w)))


def fields(X):
    """D, Q and two vector fields on meridional states (x,z,W)."""
    x, z, W = X
    R, p, q = 2*x, x.diff(), z.diff()
    h = p*p+R*q*q
    u2 = W*W/h
    K = W*(R*(p*q.diff()-q*p.diff())+q*p*p)/(h*h)
    L = K-W*q/h
    M = (W/R).av()
    S = M*M*M+(W*u2/R).av()
    B = (W*u2).av()
    c0 = 2*(W*L/R).av()/S
    c1 = B/S
    D = 2*(W*K).av()-c0*B
    Q = (W*u2*R).av()-c1*B
    G = (W*R*q/h, -W*p/h, W*(2*K-c0*u2-D))
    A = (0*W, 0*W, W*((R-c1)*u2-Q))
    return D, Q, G, A


def central(e, s, c, r, k=1):
    # This calculation is in the azimuthal frame at a=0, X=(e+c,I*s,-k*e*s).
    I = (1-(1+k*k)*e*e).sqrt()
    F, R = 2/r-1, r*r-s*s*e*e*k*k
    den = F*R-I*I
    S11, S12, S22 = R/den, -I/den, F/den
    lam = -(S12*r).av()/(S22*r).av()
    va = S12+S22*lam
    T1, T2, T3 = -s/r, c*I/r, -c*e*k/r
    G1, G2, G3 = (1-s*T1)/(e*k), -(1+k*k)*s/(k*I)-s*T2/(e*k), -s/e-s*T3/(e*k)
    J1, J2 = T1*G1+T2*G2+T3*G3, -s*I*G1+(c+e)*G2
    xi = S11*J1+S12*J2
    eta = S12*J1+S22*J2
    b = xi+eta*lam
    slope = (r*(S22*b*b+2*va*eta*b-va*va/den)).av()
    return slope


def jet(X, Y, Z, V=None):
    if V is None:
        V = [0]*len(X)
    return tuple(Jet(*row) for row in zip(X, Y, Z, V))


def column(V, name):
    return tuple(getattr(x, name) for x in V)


def exercise():
    ctx.prec = 160
    ctx.cap = 7
    Grid.width = arb(1)/20
    print(f"Precision {ctx.prec} bits, grid {Grid.n}, boxes {Grid.boxes}, strip {Grid.width}",
          flush=True)
    s, c = Grid.trig()
    e = arb(1)/3
    r = 1+c*e
    X = ((r*r-s*s*e*e)/2, s*e, r)
    slope = central(e, s, c, r)
    print("r2", slope, flush=True)
    D0, Q0, G, A = fields(X)
    print("D", D0, "Q", Q0, flush=True)
    D, Q, dG, dA = fields(jet(X, G, A))
    a = D.v
    Z = tuple(y.u-x.v for x, y in zip(dG, dA))
    print("AD", a, "GD", D.u, "AD-GQ", a-Q.u, flush=True)
    require(a < 0 and D0.contains(0) and D.u.contains(0) and (a-Q.u).contains(0),
            "zero seed and commutator")
    agd = fields(jet(X, G, A, column(dG, "v")))[0].w
    D2, _, dG2, _ = fields(jet(X, G, Z))
    zd = D2.v
    zgd = fields(jet(X, G, Z, column(dG2, "v")))[0].w
    determinant = zgd-agd*zd/a
    print("A(GD)", agd)
    print("ZD", zd)
    print("Z(GD)", zgd)
    print("R = Z(GD)-A(GD) ZD/AD", determinant)
    print("omega0/zeta at base", -zd)
    print("omega1/zeta at base", -zd-slope)
    print("R/(AD)^2", determinant/(a*a))
    require(-1 < a < -arb(4)/5 and 78 < determinant < 79, "control")
    require(-14 < zd < -13 and 14 < slope < 15 and -1 < -zd-slope < -arb(1)/2, "rates")
    print("PASS certified control and rate inequalities")


if __name__ == "__main__":
    exercise()
