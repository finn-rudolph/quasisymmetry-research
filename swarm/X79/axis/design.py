"""Exact normalized-flux GS and invariant-mode recursion.

Run from repository root through swarm/sw run X79. All Taylor coefficients are
ordinary coefficients (no factorials), in x=R-1,y=z or in W.
"""

import argparse
import json
from fractions import Fraction as Q


class Poly(dict):
    """Sparse bivariate polynomials with a fixed total-degree truncation."""

    degree = 10
    scalar = staticmethod(Q)

    def __add__(self, rhs):
        if not isinstance(rhs, Poly):
            rhs = mon(rhs)
        out = Poly(self)
        for k, v in rhs.items():
            out[k] = out.get(k, 0) + v
            if not out[k]:
                del out[k]
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly((m, -v) for m, v in self.items())

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return (-self) + lhs

    def __mul__(self, rhs):
        if not isinstance(rhs, Poly):
            return Poly((m, v*rhs) for m, v in self.items() if v*rhs)
        out = {}
        for (a, b), v in self.items():
            for (c, d), w in rhs.items():
                i, j = a+c, b+d
                if i+j <= self.degree:
                    out[i, j] = out.get((i, j), 0) + v*w
        return Poly((m, v) for m, v in out.items() if v)

    __rmul__ = __mul__

    def dx(self):
        return Poly(((a-1, b), a*v) for (a, b), v in self.items() if a)

    def dy(self):
        return Poly(((a, b-1), b*v) for (a, b), v in self.items() if b)

    def int_y(self):
        return Poly(((a, b+1), v/(b+1)) for (a, b), v in self.items()
                    if a+b < self.degree)

    def hom(self, n):
        return Poly((m, v) for m, v in self.items() if sum(m) == n)

    def tr(self, n):
        return Poly((m, v) for m, v in self.items() if sum(m) <= n)


def mon(v, i=0, j=0):
    return Poly({(i, j): Poly.scalar(v)}) if v else Poly()


def compose(coef, arg):
    result = Poly()
    for v in reversed(coef):
        result = result*arg + v
    return result


def inverse_radius():
    return Poly(((k, 0), Poly.scalar((-1)**k)) for k in range(Poly.degree+1))


def extend(W, A, Z, S, V, m, fnew, profnew, h, slope_factor=1):
    """Complete W_(m+1), A_m, Z_m and the degree m-1 curl residual.

    S=U+V. For m even the fresh profile is V_((m-2)/2).
    For m odd it is S_((m-1)/2).
    """
    N = m+1
    S, V = list(S), list(V)
    if m % 2:
        S[(m-1)//2] = profnew
    else:
        V[(m-2)//2] = profnew
    R = mon(1) + mon(1, 1)
    Ri = inverse_radius()
    q, r = W.dx(), W.dy()
    slope = (q*q+r*r)*slope_factor
    sw = compose(S, W)
    vw = compose(V, W)
    rhs = (Ri*q - sw*(1+slope) - vw*(mon(2,1)+mon(1,2)-slope)).hom(N-2)
    top = mon(fnew, N)
    for j in range(0, N-1, 2):
        i = N-2-j
        val = (rhs.get((i, j), 0) - (i+2)*(i+1)*top.get((i+2, j), 0))
        top += mon(Poly.scalar(val)/((j+2)*(j+1)), i, j+2)
    W = W+top
    q, r = W.dx(), W.dy()
    A = A+(R*(r*r*A.dx()-q*r*(A.dy()+Z.dx())+q*q*Z.dy())*slope_factor).hom(m)
    Z = Z+(-A.dx()-Ri*A).hom(m-1).int_y()+mon(h, m)
    twist_x = Ri*(q*(A.dy()+Z.dx())-2*r*A.dx())
    twist_y = Ri*(-r*(A.dy()+Z.dx())+2*q*Z.dy())
    closure = (twist_x.dy()-twist_y.dx()).hom(m-1)
    return W, A, Z, S, V, closure


def solve_square(rows):
    """Small exact augmented matrix with a unique solution."""
    n = len(rows)
    rows = [[Q(v) for v in row] for row in rows]
    for i in range(n):
        k = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[k] = rows[k], rows[i]
        piv = rows[i][i]
        rows[i] = [v/piv for v in rows[i]]
        for j in range(n):
            if j != i:
                fac = rows[j][i]
                rows[j] = [v-fac*w for v, w in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def design(n=8, a=Q(1), d=Q(2), initial=None):
    """Return the canonically chosen family member up to the requested degree.

    Optional mapping gives initially free data (m,"f") or (m,"p").
    Past m=7, the function reports every unused compatibility; the selected
    equations still recursively fix the fresh Cauchy/profile coefficients.
    """
    assert a and d and n >= 3
    Poly.degree = n+2
    Poly.scalar = staticmethod(Q)
    initial = {} if initial is None else initial
    W = mon(a/2, 2) + mon(d/2, 0, 2)
    A = Poly()
    Z = mon(1, 1)
    S = [Q(0)]*(n//2+2)
    V = [Q(0)]*(n//2+2)
    S[0] = -a-d
    steps = []
    for m in range(2, n):
        origins = [
            Q(0), Q(initial.get((m, "f"), 0)),
            Q(initial.get((m, "p"), -1 if m == 2 else 0)),
        ]
        def run(values):
            h, f, prof = values
            return extend(W, A, Z, S, V, m, f, prof, h)
        first = run(origins)[-1]
        slots = [(m-1-j, j) for j in range(1, min(5, m-1)+1, 2)]
        columns = []
        for col in range(len(slots)):
            vals = list(origins)
            vals[col] += 1
            columns.append(run(vals)[-1]-first)
        rows = [[col.get(slot, 0) for col in columns]+[-first.get(slot, 0)]
                for slot in slots]
        values = list(origins)
        for i, delta in enumerate(solve_square(rows)):
            values[i] += delta
        W, A, Z, S, V, rem = run(values)
        assert all(rem.get(slot, 0) == 0 for slot in slots)
        steps.append(dict(m=m, h=str(values[0]), f=str(values[1]), p=str(values[2]),
                          residual={str(k): str(v) for k, v in rem.items()}))
    # Lift the remaining degree-n terms. The new flux only enters subsequent
    # compatibility equations; at degree n add A_n,Z_n to satisfy divergence.
    R = mon(1)+mon(1, 1)
    Ri = inverse_radius()
    q, r = W.dx(), W.dy()
    A += (R*(r*r*A.dx()-q*r*(A.dy()+Z.dx())+q*q*Z.dy())).hom(n)
    Z += (-A.dx()-Ri*A).hom(n-1).int_y()
    ex = Ri*(q*(A.dy()+Z.dx())-2*r*A.dx())
    ey = Ri*(-r*(A.dy()+Z.dx())+2*q*Z.dy())
    e = ey.tr(n-1).int_y()
    for (i, j), val in ex.tr(n-1).items():
        if j == 0:
            e += mon(val/(i+1), i+1)
    return W, A, Z, e, S, V, steps


def verify(n, W, A, Z, e, S, V):
    R = mon(1)+mon(1, 1)
    Ri = inverse_radius()
    q, r = W.dx(), W.dy()
    slope = q*q+r*r
    gs = (q.dx()+r.dy()-Ri*q+compose(S, W)*(1+slope)
          +compose(V, W)*(R*R-1-slope)).tr(n-2)
    # Original four invariant-component equations from cylindrical strain.
    residual = [A.dx()+Ri*A+Z.dy(),
                R*e.dx()-q*(A.dy()+Z.dx())+2*r*A.dx(),
                R*e.dy()+r*(A.dy()+Z.dx())-2*q*Z.dy(),
                R*R*(r*e.dx()-q*e.dy())+2*A]
    assert not gs
    return [res.tr(n-1) for res in residual]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n", default=8, type=int)
    p.add_argument("--a", default="1")
    p.add_argument("--d", default="2")
    args = p.parse_args()
    n = args.n
    W, A, Z, e, S, V, steps = design(n, Q(args.a), Q(args.d))
    residual = verify(n, W, A, Z, e, S, V)
    print(json.dumps(dict(n=n, a=args.a, d=args.d, steps=steps,
                          W_radial=[str(W.get((i, 0), 0)) for i in range(n+1)],
                          S=[str(v) for v in S], V=[str(v) for v in V],
                          raw_strain_residual=[{str(k): str(v) for k, v in eq.items()}
                                               for eq in residual],
                          shear=str((A.dy()+Z.dx()).get((0, 0), 0))),
                     indent=2), flush=True)
    if n <= 8:
        assert all(not row for row in residual)
    print("PASS")


if __name__ == "__main__":
    main()
