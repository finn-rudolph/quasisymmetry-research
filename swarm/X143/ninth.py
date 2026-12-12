"""Cartesian field check of the published input.  Run via swarm/sw run X143."""
from sympy import I, Matrix, Rational as Q, expand, symbols


def main():
    # q = exp(i*t), u = exp(i*alpha), s = sqrt(-p/2).
    q, u, s, e = symbols("q u s epsilon", nonzero=True)
    R = Matrix([(q + q**-1)/2, (q - q**-1)/(2*I), 0])
    P = Matrix([-R[1], R[0], 0])
    Z = Matrix([0, 0, 1])
    z, zb = q**2*u, q**-2/u
    x, y = (z+zb)/2, (z-zb)/(2*I)
    g = (q**3 + q**-3)/2 + (q**5 - q**-5)/(2*I)
    # Planar free part of (2.8). Compute the tangential periodic primitive directly.
    b = expand(e*g*(z*z + zb*zb)/4)
    c = expand(-e*g*(z*z - zb*zb)/(4*I))
    d = expand(sum(-2*f/(I*f.as_powers_dict()[q]) for f in b.as_ordered_terms()))
    assert not expand(I*q*d.diff(q) + 2*b)
    # r=s+h*s^2 from Appendix A's cubic pressure. h actually drops out of f9.
    h = Q(7,24)*e**2*(u - u**-1)/(2*I)
    X1 = x*R - y*P + y*Z
    X2 = (b-Q(1,2))*R + d*P + c*Z
    B0, B1, B2 = [(I*q*X.diff(q)).applyfunc(expand) for X in (R, X1, X2+h*X1)]
    F = expand(B0.dot(B0) + 2*s*B0.dot(B1) + s*s*(B1.dot(B1) + 2*B0.dot(B2)))
    f2 = F.coeff(q, 2)
    f9 = F.coeff(q, 9)
    assert expand(f2 + (s+h*s*s)*u) == 0
    assert expand(f9 - I*e*s*s*u*u/4) == 0
    assert expand(F - (1 - 2*(s+h*s*s)*x + s*s*(4*x*x-2*b))) == 0
    print("u=exp(i*alpha), s=sqrt(-p/2), through order 2")
    print("f2 =", f2)
    print("f9 =", f9)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
