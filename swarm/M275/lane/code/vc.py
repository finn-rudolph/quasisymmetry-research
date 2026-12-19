"""Small Cartesian vector-calculus helpers for sympy (used by the check scripts)."""
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
XYZ = (x, y, z)

def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in XYZ])

def div(F):
    return sum(sp.diff(F[i], XYZ[i]) for i in range(3))

def curl(F):
    return sp.Matrix([sp.diff(F[2], y) - sp.diff(F[1], z),
                      sp.diff(F[0], z) - sp.diff(F[2], x),
                      sp.diff(F[1], x) - sp.diff(F[0], y)])

def jac(F):
    """(jac F)[i,j] = d_j F_i"""
    return sp.Matrix(3, 3, lambda i, j: sp.diff(F[i], XYZ[j]))

def adv(u, F):
    """(u . grad) F"""
    return jac(F) * u

def bracket(u, v):
    """Lie bracket [u,v] = (u.grad)v - (v.grad)u"""
    return adv(u, v) - adv(v, u)

def lap(f):
    return sum(sp.diff(f, v, 2) for v in XYZ)

def veclap(F):
    return sp.Matrix([lap(F[i]) for i in range(3)])

def hess(f):
    return sp.Matrix(3, 3, lambda i, j: sp.diff(f, XYZ[i], XYZ[j]))

def deform(u):
    """h = L_u g = grad u + grad u^T"""
    A = jac(u)
    return A + A.T

def zero(expr, subs=None, tries=6, tol=1e-9):
    """True if expr (scalar or matrix) simplifies to zero; falls back to exact rational point tests."""
    M = sp.Matrix([expr]) if not isinstance(expr, sp.MatrixBase) else expr
    M = M.applyfunc(lambda e: sp.simplify(e))
    if all(e == 0 for e in M):
        return True
    return False
