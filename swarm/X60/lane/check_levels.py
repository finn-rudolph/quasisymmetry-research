"""Compare the tube operators in result.md with every supplied polynomial."""
from sympy import QQ_I
from sympy.polys.rings import ring

from polys.ring import NAMES, load


# Work with Laurent monomials in K and its conjugate. All other powers
# are nonnegative. Z and Zb are the two fibre variables.
names = [s for s in NAMES if s not in ("u0", "ub0")] + ["Z", "Zb"]
R, *variables = ring(names, QQ_I)
v = dict(zip(names, variables))
K, Kb, g, gb = (v[s] for s in ("K0", "Kb0", "g0", "gb0"))
h, h2, h3, f, t, ll, lt, tt = variables[4:12]
Q, Qb, Z, Zb = (v[s] for s in ("Q0", "Qb0", "Z", "Zb"))
i = QQ_I(0, 1)


def inverse(variable):
    return R.from_dict({tuple(-n for n in variable.LM): QQ_I.one})


def reference():
    # Import through an ordinary polynomial ring, then replace u,ub by
    # inverse powers. This also combines equivalent Laurent monomials.
    source, *_ = ring(NAMES, QQ_I)
    result = {}
    for tag, expression in load().items():
        poly = R.zero
        for powers, coeff in source.from_expr(expression).items():
            k, kb, g_exp, gb_exp, u, ub, *rest = powers
            mon = (k-u, kb-ub, g_exp, gb_exp, *rest, 0, 0)
            poly[mon] = poly.get(mon, QQ_I.zero) + coeff
        poly.strip_zero()
        result[tag] = poly
    return result


ref = reference()
rules = {K: g-2*Kb*Q, Kb: gb-2*K*Qb, g: h*K-2*gb*Q, gb: h*Kb-2*g*Qb}
for stem in ("Q", "Qb"):
    for j in range(7):
        rules[v[f"{stem}{j}"]] = v[f"{stem}{j+1}"]


def dot(a):
    return sum((a.diff(var)*rate for var, rate in rules.items()), R.zero)


perm = list(range(len(names)))
for left, right in [("K0", "Kb0"), ("g0", "gb0"), ("Z", "Zb")] + [
    (f"Q{j}", f"Qb{j}") for j in range(8)
]:
    l, r = names.index(left), names.index(right)
    perm[l], perm[r] = r, l


def cj(a):
    return R.from_dict({tuple(e[j] for j in perm): QQ_I(c.x, -c.y)
                        for e, c in a.items()})


def inner(a, b):
    return 2*(a.diff(Z)*b.diff(Zb) + a.diff(Zb)*b.diff(Z))


def area(a, b):
    return 2*i*(a.diff(Zb)*b.diff(Z) - a.diff(Z)*b.diff(Zb))


def inverse_laplacian(a):
    # The unique preimage with zero pure Z and pure Zb parts.
    return R.from_dict({(*e[:-2], e[-2]+1, e[-1]+1):
                        c / (4*(e[-2]+1)*(e[-1]+1)) for e, c in a.items()})


def harmonic(coeff, n):
    return (coeff*Zb**n + cj(coeff)*Z**n)/2


p = (K*Zb + Kb*Z)/2
q2 = harmonic(Q, 2)
trace3 = inner(p, q2) - dot(p)
q3 = inverse_laplacian(trace3) + harmonic(ref["c"]*inverse(Kb)**2, 3)
trace4 = p*trace3 + inner(p, q3) - dot(dot(q2)) - 2*p*dot(p)
q4 = inverse_laplacian(trace4) + harmonic(ref["O"], 4)


def D(a):
    return dot(a) + inner(q2, a)


def L1(a):
    return 2*p*dot(a) + inner(q3, a)


def L2(a):
    return (3*p*p + dot(q2))*dot(a) + inner(q4, a)


F1 = 2*p
F2 = 3*p*p + 2*dot(q2) + inner(q2, q2)
F3 = 4*p**3 + 4*p*dot(q2) + 2*dot(q3) + 2*inner(q2, q3)
G1 = D(F1)
G2 = D(F2) + L1(F1)
G3 = D(F3) + L1(F2) + L2(F1)
H2 = D(G2) + L1(G1)
H3 = D(G3) + L1(G2) + L2(G1)
W0 = area(F1, G1)
assert W0 == ref["w0"] and not dot(W0)
A1 = area(F1, G2) + area(F2, G1)
W1 = A1 + p*W0
linear = f*F1 + t*G1
assert W1 == W0*linear
C3_shape = (Z*inverse(K) + Zb*inverse(Kb))**2 / 2
assert H2 - h*F2 - (h2*F1**2 + 2*h*t*F1*G1 + f*G1**2)/2 == ref["C3"]*C3_shape

W2 = (area(F1, G3) + area(F2, G2) + area(F3, G1) + p*A1
      + (p*p+dot(q2))*W0 + dot(F1)*area(G1, q2) + dot(G1)*area(q2, F1))
S2 = W2 - W0*(f*F2 + t*G2 + (ll*F1**2+2*lt*F1*G1+tt*G1**2+linear**2)/2)
assert S2 == ref["w11"]*Z*Zb
cubic = (h3*F1**3 + 3*(h2*t+2*h*lt)*F1**2*G1
         + 3*(ll+h*t*t+h*tt)*F1*G1**2 + (2*lt+f*t)*G1**3)/6
E3 = H3 - h*F3 - h2*F1*F2 - h*t*(F1*G2+F2*G1) - f*G1*G2 - cubic
parts = ref["e03"]*Zb**3 + ref["e12"]*Z*Zb**2
assert E3 == parts + cj(parts)
# Check the loop reduction (9) off shell, keeping the full C3 residual.
y = inverse(K)*inverse(Kb)
p_axis = (K*gb + Kb*g)*y/2
q_axis = W0*y/4
torsion = (Kb*dot(K)-K*dot(Kb))*(-i)*y/2
U0 = p_axis**2 - 3*q_axis**2 + 4*q_axis*torsion
V0 = 2*h*p_axis + 4*p_axis*q_axis*torsion + 2*q_axis*dot(q_axis)
indices = [names.index(key) for key in ("hFF", "omF", "omG")]
free_C3 = R.from_dict({powers: coeff for powers, coeff in ref["C3"].items()
                       if all(powers[j] == 0 for j in indices)})
assert (free_C3-ref["C3"])*y**2 == h2 + f*U0 + t*V0
# Independent trace expressions used in taking the weak limit.
def fibre_trace(quadratic):
    return 2*quadratic.diff(Z).diff(Zb)


curvature2 = K*Kb
m2 = 4*Q*Qb
t_axis = dot(curvature2) + 7*(K*gb+Kb*g)/2 + 4*dot(m2)
assert t_axis == fibre_trace(G2)
g_mk = g*K*Qb + gb*Kb*Q
trace_residual = (dot(t_axis) + fibre_trace(inner(q2, G2))
                  + h*(curvature2-2*m2) - 2*g_mk - g*gb)
assert trace_residual == fibre_trace(H2-h*F2)
def check_geometric_reductions():
    from sympy import Matrix, Poly, cancel, expand, eye, symbols

    # The squared inequality used after Jensen in (15).
    z = symbols("z")
    energy = (2*z**2-1)/4
    square_difference = energy*(energy+2)*(z+2)**2 - z**2*(1+energy+z)**2
    assert expand(square_difference - (z-1)*(6*z**2+14*z+7)/4) == 0

    # Substitute constant quadrupole strength in the two trace equations.
    r, m, p, n, q, of, og, hff = symbols("r m p n q of og hff")
    h = m**2-q**2
    e1, e2 = Matrix([1, 0]), Matrix([0, 1])
    J = Matrix([[0, -1], [1, 0]])
    M = Matrix([[p, n], [n, -p]])
    k, g = r*e1, r*(p*e1+q*e2)
    S = 3*k*k.T + (4*q-3*n)*J*M + m**2*eye(2)
    A_e2 = S*J*g/r + r**2*q*((2*of-1)*e1+2*og*g/r)
    trace_MA = 7*r**2*p**2 + 2*(M*e2).dot(A_e2)
    residual = (7*r**2*(n**2-2*q*n) + 2*trace_MA + h*(r**2-2*m**2)
                - 2*g.dot(M*k) - g.dot(g) - 2*hff*r**2
                - 4*h*og*r**2*p - 2*of*g.dot(g))
    even_part = (residual + residual.subs(p, -p))/(4*r**2)
    on_circle = Poly(even_part, p).rem(Poly(p**2+n**2-m**2, p)).as_expr()
    expected = (of-2+2*m**2/r**2)*n**2 + 4*q*(of-4-2*m**2/r**2)*n
    assert cancel((on_circle-expected).diff(n)) == 0


check_geometric_reductions()
print("Exact comparisons passed for all seven attachments and (9), (10a), (15), (18).")
