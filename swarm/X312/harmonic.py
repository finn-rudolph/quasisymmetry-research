"""Exact rotation, connection, and semisimple-endpoint identities for harmonic.md."""
import sys
import traceback
import sympy as s


def check():
    q, omega, alpha, a = s.symbols("q omega alpha a", nonzero=True)
    b = 1/a
    A, d = (a*a+b*b)/2, (a*a-b*b)/2
    sn, cs = (q-1/q)/(2*s.I), (q+1/q)/2
    v, w = a*cs, b*sn
    K = A + d*(2*cs**2-1)

    def red(f):
        return s.factor(s.cancel(f))

    def D(f):
        return s.I*omega*q*s.diff(f, q)

    assert red(v**2+w**2-K) == 0
    assert red(v*D(w)-w*D(v)-omega) == 0
    # Change of frame in Frenet order N,L,T. C/sqrt(K) is applied
    # to the first two columns, and the same T is retained.
    C = s.Matrix([[v, -w], [w, v]])
    J = s.Matrix([[0, -1], [1, 0]])
    assert (C.T*C-K*s.eye(2)).applyfunc(red) == s.zeros(2)
    Dn = (C.T*(C.applyfunc(D)+(alpha-omega/K)*J*C)/K
          -s.eye(2)*D(K)/(2*K))
    assert (Dn - alpha*J).applyfunc(red) == s.zeros(2)
    assert C.T[:, 0] == s.Matrix([v, -w])
    print("Frenet to harmonic frame, speed factors and constant normal spin verified.")

    def se(g, t):
        x, y, z = list(g)
        return s.Matrix([[0, -z, y, t[0]], [z, 0, -x, t[1]],
                         [-y, x, 0, t[2]], [0, 0, 0, 0]])

    e = s.Matrix([0, 0, 1])
    zero = s.zeros(3, 1)
    g = s.Matrix([w, v, alpha])
    ap = s.Matrix([-s.I*b/2, a/2, 0])
    am = s.Matrix([s.I*b/2, a/2, 0])
    C0 = se(alpha*e, e)
    Cp, Cm = se(ap, zero), se(am, zero)
    assert (se(g, e)-C0-q*Cp-Cm/q).applyfunc(red) == s.zeros(4)
    for endpoint, E in ((ap, Cp), (am, Cm)):
        g2 = endpoint.dot(endpoint)
        assert red(g2-d/2) == 0
        assert (E**3 + g2*E).applyfunc(red) == s.zeros(4)
        h = e.cross(endpoint)/g2
        B = se(alpha*h, h)
        assert (E*B-B*E-C0).applyfunc(red) == s.zeros(4)
    assert red(ap.cross(am)[2]+s.I/2) == 0
    print("Two semisimple endpoint matrices with norm (a^2-a^-2)/4.")
    print("Constant rotation and translation = bracket with either endpoint.")
    print("PASS. Nonzero endpoint cross product = -i e3/2.")


if __name__ == "__main__":
    try:
        check()
    except Exception:
        traceback.print_exc()
        print("FAIL. Harmonic-frame test not verified.")
        sys.exit(3)

