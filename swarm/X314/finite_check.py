"""Exact internal coefficient checks for finite.md, two.md and rotation.md."""
import sys
import sympy as sp

i = sp.I
z = sp.symbols("z", nonzero=True)


def require_zero(expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    for entry in entries:
        val = sp.cancel(sp.expand(entry))
        if val != 0:
            raise ValueError(f"nonzero difference {val}")


def vec(prefix):
    return sp.Matrix(sp.symbols(f"{prefix}0:3"))


def dz(f):
    return i*z*f.diff(z)


def mode(f, k):
    return sp.expand(f).coeff(z, k)


def harmonic_matrix():
    a, b, ac, bc, c = map(vec, ("a", "b", "A", "B", "c"))
    da, db, dac, dbc, dc = map(vec, ("da", "db", "dA", "dB", "dc"))
    h = sp.symbols("h")
    x = c + a*z + ac/z + b*z**2 + bc/z**2
    y = dc + da*z + dac/z + db*z**2 + dbc/z**2
    v = dz(x)
    f = v.dot(v)
    eq = dz(v).dot(y) - v.dot(dz(y)) - h*f
    for n, value in enumerate((4*ac.dot(b), -a.dot(a), -4*a.dot(b), -4*b.dot(b)), 1):
        require_zero(mode(f, n) - value)
    require_zero(mode(f, 0) - 2*a.dot(ac) - 8*b.dot(bc))
    checks = [
        -a.dot(dc) - 3*ac.dot(db) - 6*b.dot(dac) - 4*h*ac.dot(b),
        -4*b.dot(dc) + h*a.dot(a),
        a.dot(db) - 2*b.dot(da) + 4*h*a.dot(b),
        4*h*b.dot(b),
    ]
    for n, val in enumerate(checks, 1):
        require_zero(mode(eq, n) - val)
    omega, u = vec("w"), vec("u")
    motion = v.dot(u+omega.cross(x-c))
    for n, val in enumerate((u.dot(a)+3*omega.dot(ac.cross(b)), 2*u.dot(b), omega.dot(a.cross(b))), 1):
        require_zero(mode(motion, n) - i*val)
    print("All strength coefficients, variation rows 1--4, and rigid-motion rows 1--3 agree.")


def ellipse():
    a, b, p, q, v, s = sp.symbols("a b p q v s")
    c, t = (z+1/z)/2, (z-1/z)/(2*i)
    x = sp.Matrix([a*c,b*t,0])
    y = sp.Matrix([-s*b*t,s*a*c,v+p*c+q*t])
    u = vec("u")*z**2+vec("w")*z+vec("d")
    d = dz(x).cross(y).dot(u)
    require_zero(mode(d, 4)-i*(sp.Matrix([a,-i*b,0])/2).cross(
        sp.Matrix([i*s*b,s*a,p-i*q])/2).dot(vec("u")))
    dy = sp.Matrix([i*s*b, s*a, p-i*q])/2
    require_zero(4*dy.dot(dy) - (s*s*(a*a-b*b)+(p-i*q)**2))
    print("Planar determinant and null-vector test agree.")


def rotational():
    r, x, a, b, c = sp.symbols("r x a b c", nonzero=True)
    s = r*r
    v = 2*(s-c-a*x)/b
    u = (a*v-2*b*x)/(2*r)
    energy = x*x+v**2/4
    mom2 = c*c-(a*a+b*b)*energy
    pressure = -c-2*energy
    def flow(f):
        return u*f.diff(r)+v*f.diff(x)
    require_zero((r*u).diff(r)/r+v.diff(x))
    require_zero(flow(energy))
    require_zero(flow(mom2))
    require_zero(flow(v)+4*x)
    require_zero(flow(u)-mom2/r**3+r)
    require_zero(2*pressure + u*u+v*v+mom2/r**2+r*r+4*x*x)
    print("Oscillator divergence, first integrals, Newton equations and total pressure agree.")


def continuation():
    v, u, r, k, l, n, a, c, dv, dr = sp.symbols("v u r k l n a c dv dr", nonzero=True)
    da = -dv*a+2*u*dr*c/r
    dc = -v*dr*c/r
    du = -u*dr/r
    require_zero(v*dr*c+r*dc)
    require_zero(v*dv*a+v*da+v*du*c+u*dc)
    # Derivative in meridional arclength, using the normal equation.
    require_zero(-2*n*k*dr*(l*n/(k*r**3))+n*n*(2*l*dr/r**3))
    print("Tangential first integrals and normal first integral agree.")


if __name__ == "__main__":
    try:
        harmonic_matrix()
        ellipse()
        rotational()
        continuation()
    except Exception as exc:
        print("Check failed", repr(exc), flush=True)
        sys.exit(3)
    print("All exact checks completed.")
