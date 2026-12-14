"""Elementary Cartesian identities for the three witness designs.

Run with the repository's swarm/sw run X171. This does not check topology,
construct angle charts, or prove any of the Lean statements.
"""

from sympy import Matrix, cancel, diff, sqrt, symbols

x, y, z, p0, t = symbols("x y z p0 t", real=True)
coords = (x, y, z)
q = x**2 + y**2
K = Matrix([-y, x, 0])
zero = Matrix([0, 0, 0])
s = (q - 1)**2 + q*z**2
u = (q - 1)**2 + 4*(2 - q)*z**2


def grad(f):
    return Matrix([diff(f, a) for a in coords])


def vanish(name, *expressions):
    for expr in expressions:
        result = cancel(expr)
        if result != 0:
            raise ValueError(f"{name} residual {result}")


def check(name, label, field, p, current, pairing, speed, at_midplane):
    # Each derivative row is the gradient of a component of B.
    jac = field.jacobian(coords)
    curl = Matrix([jac[2, 1] - jac[1, 2], jac[0, 2] - jac[2, 0], jac[1, 0] - jac[0, 1]])
    vanish(name, jac.trace(), field.dot(grad(label)), *(curl - current))
    vanish(name, *(current.cross(field) - grad(p)), field.dot(K) - pairing)
    vanish(name, *(field.cross(K) - speed*grad(label)))
    vanish(name, (field.dot(field) - at_midplane).subs(z, 0))
    print(f"{name} passed divergence, tangency, curl, force, pairing, speed and midplane strength")


# On each solid, q > 1/2. In the last example H > 0 as u < 1/4.
vacuum = K/q
check("resonant", s, vacuum, p0, zero, 1, 0, 1/q)
active = vacuum + Matrix([-2*x*z, -2*y*z, 4*(q - 1) + 2*z**2])
check("varying pressure", s, active, p0 - 10*s, -10*K, 1, -1, 16*s + 1/q)
H = 4*sqrt(1 - 2*t)
h = H.subs(t, u)
force_free = h*vacuum + Matrix([-8*x*(2 - q)*z/q, -8*y*(2 - q)*z/q, 4*(q - 1) - 8*z**2])
vanish("multiplier", diff(H, t) + 16/H)
check("force-free", u, force_free, 0, -16*force_free/h, h, -1, 16*u + h**2/q)
