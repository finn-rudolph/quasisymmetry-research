"""Check the differential identities for poloidal.md (no numerical PDE solver)."""
import sys
import traceback
import sympy as s


def test():
    R,z = s.symbols("R z", real=True, positive=True)
    t = s.Function("t")(R,z)
    A = s.Function("A")(t)
    a = s.diff(A,t)

    def L(f):
        return s.diff(f,R,2)-s.diff(f,R)/R+s.diff(f,z,2)

    T = (R**2-1)**2/12+z**2*R**2/6
    assert s.expand(L(T)-R**2) == 0
    assert s.hessian(T, (R,z)).subs({R:1,z:0}) == s.diag(s.Rational(2,3),s.Rational(1,3))
    assert s.expand(L(R**2*t)/R**2 - (s.diff(t,R,2)+3*s.diff(t,R)/R+s.diff(t,z,2))) == 0
    grad = s.Matrix([s.diff(t,R),0,s.diff(t,z)])
    K = s.Matrix([0,R,0])
    B = (K.cross(grad)+A*K)/R**2
    assert (B.cross(K)-grad).applyfunc(s.expand) == s.zeros(3,1)
    assert s.expand(B.dot(K)-A) == 0
    assert s.expand(s.diff(R*B[0],R)/R+s.diff(B[2],z)) == 0
    J = s.Matrix([-s.diff(B[1],z),s.diff(B[0],z)-s.diff(B[2],R),s.diff(R*B[1],R)/R])
    assert (J+a*B-(L(t)+A*a)*K/R**2).applyfunc(s.expand) == s.zeros(3,1)
    assert (J.cross(B)+(L(t)+A*a)*grad/R**2).applyfunc(s.expand) == s.zeros(3,1)
    assert s.expand(B.dot(B)-(A**2+grad.dot(grad))/R**2) == 0
    print("PASS. Grad-Shafranov sign, dimension-five potential, base Hessian and both action rows.")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        test()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

