"""Exact sanity checks for theorem.md; run only through swarm/sw run X10."""
import sympy as s


def zero(expr, label):
    entries = list(expr) if isinstance(expr, s.MatrixBase) else [expr]
    assert all(s.simplify(e) == 0 for e in entries), label
    print("PASS", label, flush=True)


R, phi, z = s.symbols("R phi z", real=True)
a, R0 = s.symbols("a R0", nonzero=True, real=True)


def cyl_div(v):
    return s.diff(R * v[0], R) / R + s.diff(v[1], phi) / R + s.diff(v[2], z)


def cyl_curl(v):
    return s.Matrix([
        s.diff(v[2], phi) / R - s.diff(v[1], z),
        s.diff(v[0], z) - s.diff(v[2], R),
        (s.diff(R * v[1], R) - s.diff(v[0], phi)) / R,
    ])


def cyl_grad(f):
    return s.Matrix([s.diff(f, R), s.diff(f, phi) / R, s.diff(f, z)])


B = s.Matrix([0, a / R, 0])
psi = (R - R0) ** 2 + z ** 2
F = B.dot(B)
G = B.dot(cyl_grad(F))
zero(cyl_div(B), "toroidal example div B=0")
zero(cyl_curl(B), "toroidal example curl B=0")
zero(B.dot(cyl_grad(psi)), "toroidal example flux tangency")
zero(G, "toroidal example G=0")
zero(cyl_grad(F).cross(cyl_grad(G)), "toroidal example rank one")
zero(cyl_grad(psi).cross(cyl_grad(F)).dot(cyl_grad(G)), "triple product vanishes")
u_phi = s.Function("u_phi")(R, phi, z)
u = s.Matrix([-2 * R * z / a, u_phi, 2 * R * (R - R0) / a])
zero(B.cross(u) - cyl_grad(psi), "forced witness cross product")
zero(u.dot(cyl_grad(F)) - 4 * a * z / R ** 2, "forced witness fails F invariance")
theta, radius = s.symbols("theta radius", real=True)
surface_F = F.subs(R, R0 + radius * s.cos(theta))
assert s.simplify(s.diff(surface_F, theta)) != 0
print("PASS torus F variation is nonzero", flush=True)

# Pointwise tensor identity underlying the vacuum maximum principle.
x = s.symbols("x0:3", real=True)
b = s.Matrix([s.Function(f"b{i}")(*x) for i in range(3)])
lap = lambda f: sum(s.diff(f, q, 2) for q in x)
grad_norm2 = sum(s.diff(bi, q) ** 2 for bi in b for q in x)
zero(lap(b.dot(b)) - 2 * grad_norm2 - 2 * sum(bi * lap(bi) for bi in b),
     "Delta |B|^2=2|grad B|^2+2 B dot Delta B")

# Pullback dF wedge dG for F=f(s,t), G=f_t.
flux, time = s.symbols("s t", real=True)
f = s.Function("f")(flux, time)
pullback = s.diff(f, flux) * s.diff(f, time, 2) - s.diff(f, time) * s.diff(f, flux, time)
zero(s.diff(s.diff(f, flux) / s.diff(f, time), time)
     + pullback / s.diff(f, time) ** 2,
     "rank-one pullback implies time-independent f_s/f_t")

# d beta(Y,B)=J dot(Y cross B)=-(J cross B) dot Y.
j = s.Matrix(s.symbols("j0:3"))
bb = s.Matrix(s.symbols("B0:3"))
y = s.Matrix(s.symbols("Y0:3"))
zero(j.dot(y.cross(bb)) + j.cross(bb).dot(y), "closed-line action sign is -T p'")

# A force-free field can have an interior maximum of nonconstant |B|^2.
xx, yy, zz = x
abc = s.Matrix([s.sin(zz) + s.cos(yy), s.sin(xx) + s.cos(zz), s.sin(yy) + s.cos(xx)])
curl_abc = s.Matrix([
    s.diff(abc[2], yy) - s.diff(abc[1], zz),
    s.diff(abc[0], zz) - s.diff(abc[2], xx),
    s.diff(abc[1], xx) - s.diff(abc[0], yy),
])
zero(curl_abc - abc, "ABC curl B=B")
abc_F = abc.dot(abc)
at_max = {q: s.pi / 4 for q in x}
zero(abc_F.subs(at_max) - 6, "ABC F=6 at interior maximum")
zero(s.Matrix([s.diff(abc_F, q).subs(at_max) for q in x]), "ABC grad F=0 at maximum")
zero(lap(abc_F).subs(at_max) + 6, "ABC Delta F=-6 at maximum (no subharmonic argument)")
print("ALL EXACT CHECKS PASSED", flush=True)
