"""Exact Taylor check of P5-P9 from cylindrical transport and pressure (4).

This checks the limiting algebra, not passage to the limit in the PDE.
Ordinary monomial coefficients are used throughout.  Each ordinary derivative
decreases the cap by one.  Every asserted component must have sufficient cap.
"""
import math
import sys

import sympy as sp


CAP = 7
total = 0


def require(condition, name):
    global total
    if not condition:
        print("FAIL", name, flush=True)
        sys.exit(1)
    total += 1


def indices(low, high):
    for degree in range(low, high+1):
        for j in range(degree+1):
            yield degree-j, j


class Jet:
    """Sparse two-variable series. Products are truncated only at known caps."""

    def __init__(self, data, cap=CAP):
        self.cap = cap
        self.data = {q: v for q, v in data.items() if sum(q) <= cap and v != 0}

    def at(self, i, j):
        if i+j > self.cap:
            raise ValueError(f"requested {(i, j)} after cap dropped to {self.cap}")
        return self.data.get((i, j), 0)

    def __add__(self, other):
        other = lift(other)
        data = self.data.copy()
        for q, v in other.data.items():
            data[q] = data.get(q, 0)+v
        return Jet(data, min(self.cap, other.cap))

    __radd__ = __add__

    def __neg__(self):
        return Jet({q: -v for q, v in self.data.items()}, self.cap)

    def __sub__(self, other):
        return self+(-lift(other))

    def __rsub__(self, other):
        return lift(other)+(-self)

    def __mul__(self, other):
        other = lift(other)
        cap = min(self.cap, other.cap)
        data = {}
        for (i, j), v in self.data.items():
            for (r, s), w in other.data.items():
                if i+j+r+s <= cap:
                    q = i+r, j+s
                    data[q] = data.get(q, 0)+v*w
        return Jet(data, cap)

    __rmul__ = __mul__

    def dx(self):
        return Jet({(i-1, j): i*v for (i, j), v in self.data.items() if i}, self.cap-1)

    def dy(self):
        return Jet({(i, j-1): j*v for (i, j), v in self.data.items() if j}, self.cap-1)

    def lap(self):
        return self.dx().dx()+self.dy().dy()

    def expanded(self):
        return Jet({q: sp.expand(v) for q, v in self.data.items()}, self.cap)


def lift(value):
    return value if isinstance(value, Jet) else Jet({(0, 0): value})


def variable(name, low=0, high=CAP):
    return Jet({q: sp.Symbol(name+str(q[0])+str(q[1]), real=True)
                for q in indices(low, high)})


def zeros(expr, degree, tag):
    for i, j in indices(0, degree):
        value = sp.expand(expr.at(i, j))
        if value != 0:
            print("nonzero coefficient", (i, j), value)
        require(value == 0, tag)


def rho_power(k):
    # Binomial expansion works for negative k as well.
    return Jet({(i, 0): int(sp.binomial(k, i)) for i in range(CAP+1)})


rho, r2, r3, r4 = (rho_power(k) for k in range(1, 5))
h, h2, h3 = (rho_power(-k) for k in range(1, 4))
# The unused higher coefficients can be set to zero because P8 starts
# from data through degree 4. Keep a general degree 5 as a check.
S, Z = variable("S", 3, 5), variable("Z", 3, 5)
F = h2+S*S+Z*Z
sigma = a, f, v, w = tuple(variable(ch) for ch in "afvw")


def tangential(row):
    # B.V=-UF/2, with U_r=a, U_z=f. H=1/(2 rho^2).
    a, f, v, w = row
    return -rho*(a*F.dx()+f*F.dy())*sp.Rational(1, 2)-h*(S*v+Z*w)


def magnetic(row):
    """rho^2 D on the scalar components, from (2) in the physical basis."""
    a, f, v, w = row
    u = -h3*a
    t = tangential(row)
    return (v+r2*(S.dx()*a+S.dy()*f),
            w+r2*(Z.dx()*a+Z.dy()*f),
            2*rho*S*v+r4*(-u.dx()+2*h2*t-h2*(S.dx()*v+S.dy()*w)),
            2*rho*S*w+r4*(-u.dy()-h2*(Z.dx()*v+Z.dy()*w)))


def drift(q):
    return r2*(S*q.dx()+Z*q.dy())


def angular(row):
    return tuple((a1-drift(q)).expanded() for a1, q in zip(magnetic(row), row))


def pressure(row, phi, phiphi):
    """Negative rho cubed times the original Cartesian (4)."""
    a, f, v, w = row
    u = -h3*a
    t = tangential(row)
    rvel, zvel = h2*v, h2*w
    db = ((S.dx(), -h2, S.dy()), (-h2, h*S, 0), (Z.dx(), 0, Z.dy()))
    dv = ((rvel.dx(), h*(h2*phi[2]-t), rvel.dy()),
          (t.dx(), h*(tangential(phi)+rvel), t.dy()),
          (zvel.dx(), h3*phi[3], zvel.dy()))
    tr = sum(db[i][j]*dv[j][i] for i in range(3) for j in range(3))
    lap_u = u.lap()+h*u.dx()-h2*h3*phiphi[0]
    return (-r3*(lap_u+2*tr)).expanded()


require(all(type(q) is int and q >= 0 for q in (CAP,)), "integer cap")
zeros(r3*h3-1, CAP, "radial reciprocal")
Prow = magnetic(sigma)
zeros(Prow[2]-(rho*a.dx()-a-r2*(S.dx()*v+S.dy()*w)-2*rho*Z*w), 3, "P5 v")
zeros(Prow[3]-(rho*a.dy()-r2*(Z.dx()*v+Z.dy()*w)+2*rho*S*w), 3, "P5 w")
P2a = angular(sigma)[2]+r2*(S.dx()*angular(sigma)[0]+S.dy()*angular(sigma)[1])+drift(Prow[0])
zeros(P2a-(rho*a.dx()-a-2*rho*Z*w), 3, "P6")
print("ok  cylindrical transports P5 and P6 with general meridional cubic", flush=True)

jets = [sigma]
for _ in range(4):
    jets.append(angular(jets[-1]))
rows = [pressure(*jets[i:i+3]) for i in range(3)]
E = 2*(S.dx()*v.dx()+S.dy()*w.dx()+Z.dx()*v.dy()+Z.dy()*w.dy()+(Z.dx()-S.dy())*w)
zeros(rows[0]-a.lap()+E, 2, "P7 degree-two remainder")
print("ok  P7 through degree two. Only magnetic variations v,w and their first jets enter the error", flush=True)
# P^2 q = d_phi^2 q + 2 drift(d_phi q) + drift^2(q).
# Remove (rho d_rho - 1)q.  All flow derivatives here use the transports,
# and the pressure row is formed before collecting by variation degree.
cross = rows[2]+2*drift(rows[1])+drift(drift(rows[0]))-rho*rows[0].dx()+rows[0]
target = 2*a.dx().dx()+rho*E.dx()-2*Z.lap()*w-2*(S.lap()*v.dx()+Z.lap()*v.dy())
zeros(cross-target, 1, "P8 differentiated pressure")
print("ok  P8 full constant, radial, vertical outputs. Remaining cap", cross.cap, flush=True)

n = sp.Symbol("n", real=True)
l = sp.I*n
values = {
    a.at(2, 1): (1+l**2)*l**4/2,
    v.at(0, 0): 0, v.at(1, 0): 0, v.at(0, 1): l**3,
    w.at(0, 0): l, w.at(1, 0): l*(l**2+2), w.at(0, 1): 0,
}
vertical = sp.expand(cross.at(0, 1)).subs(values)
expected = 2*(1+l**2)*(l**4+l*(2*S.at(1, 2)-6*Z.at(0, 3)))
require(sp.expand(vertical-expected) == 0, "vertical tested mode")
require(sp.expand(sp.re(vertical)-2*(1-n**2)*n**4) == 0, "P9 real part")
# Crossed radial equation for the value a(0,0).
require(sp.expand(cross.at(0, 0)).subs(a.at(2, 0), (1+l**2)*l**2/2)
        .expand() == sp.expand(2*(1+l**2)*l**2), "P9 radial test")
print("vertical equation after f=1:", sp.factor(expected))
print("real part:", sp.factor(sp.re(vertical)))
print("PASS", total, "symbolic coefficient checks")
