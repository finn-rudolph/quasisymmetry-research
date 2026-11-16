"""M24 Lemma 1G (strain propagation along a line for ANY divergence-free field; covers equilibria with pressure):
exact symbolic checks (sympy).  Adapted from M22's lemma1_check.py.

Part A: identities for arbitrary smooth vector fields w, B  (J = curl B, f = w.B, S = sym grad w, F = |B|^2):
   (I1') [w,B] = grad f + J x w - 2 S B
   (C1)  w(F) - 2 B(f) + 2 w.(J x B) + 2 S(B,B) = 0
   (C2)  Delta f = J.curl w - w.curl J + w(div B) - B(div w) + 2 div(S B)
   So for w in V(B) = {div w = 0, S_w B = 0} and div B = 0:
        w(F) = 2 B(f) - 2 w.(J x B),      Delta f = J.curl w - w.curl J.
   With force balance J x B = grad p:  w(P) = B(f),  P = p + F/2.
Part B: leading normal orders at l = x-axis, n = 2, 3, 4.  B is a generic field with the parity structure of the
   symmetry line (B_x odd, B_y, B_z even in (y,z)), NOT assumed curl-free or force-balanced:
        B = b(x) e_par(x) + (b_eta(x) eta + b_zeta(x) zeta) e_x + (generic quadratic normal part) + (generic cubic e_x part),
        w = c(x) eta^(n+1) e_x + W_(n+2)(x; y, z)    (generic),
   eta = (y,z).e_perp, zeta = (y,z).e_par, e_par = (0, sin th, cos th), e_perp = (0, cos th, -sin th).
   Claims:  [w(F) - 2 B(f) + 2 w.(J x B)]_(n+1) = -2 b^2 d_zeta (W.e_par)        (the terms in c cancel identically),
            [Delta f]_n = (n+2)(n+1) c b_eta eta^n + (n+1) n c b_zeta eta^(n-1) zeta + b Delta_perp (W.e_par),
            [J.curl w - w.curl J]_n = (multiple of eta^n).
   Hence W.e_par = d eta^(n+2), and the eta^(n-1) zeta coefficient gives  c b_zeta = 0,  where
            b b_zeta = e_x . (B.grad)B  on l   (= d_x P for a force-balanced field, = F'/2 in vacuum).
Run: swarm/sw run M24 swarm/M24/lemma1g_check.py
"""
import sympy as sp

x, y, z = sp.symbols('x y z')
X = (x, y, z)


def grad(f):
    return [sp.diff(f, v) for v in X]


def div(v):
    return sum(sp.diff(v[i], X[i]) for i in range(3))


def curl(v):
    return [sp.diff(v[2], y) - sp.diff(v[1], z), sp.diff(v[0], z) - sp.diff(v[2], x), sp.diff(v[1], x) - sp.diff(v[0], y)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def bracket(u, B):
    return [sum(u[j] * sp.diff(B[i], X[j]) - B[j] * sp.diff(u[i], X[j]) for j in range(3)) for i in range(3)]


def strain(v):
    return [[(sp.diff(v[i], X[j]) + sp.diff(v[j], X[i])) / 2 for j in range(3)] for i in range(3)]


def part_a():
    B = [sp.Function(f'B{i}')(x, y, z) for i in range(3)]
    w = [sp.Function(f'w{i}')(x, y, z) for i in range(3)]
    S = strain(w); J = curl(B); f = dot(w, B); F = dot(B, B)
    SB = [sum(S[i][j] * B[j] for j in range(3)) for i in range(3)]
    br = bracket(w, B); JxW = cross(J, w)
    i1 = [sp.simplify(br[i] - sp.diff(f, X[i]) - JxW[i] + 2 * SB[i]) for i in range(3)]
    c1 = sp.simplify(dot(w, grad(F)) - 2 * dot(B, grad(f)) + 2 * dot(w, cross(J, B)) + 2 * dot(SB, B))
    lap = sum(sp.diff(f, v, 2) for v in X)
    c2 = sp.simplify(lap - dot(J, curl(w)) + dot(w, curl(J)) - dot(w, grad(div(B))) + dot(B, grad(div(w))) - 2 * div(SB))
    print("Part A: I1'", i1, ' C1', c1, ' C2', c2)
    assert i1 == [0, 0, 0] and c1 == 0 and c2 == 0


def hom(n, name):
    return sum(sp.Function(f'{name}_{i}')(x) * y**i * z**(n - i) for i in range(n + 1))


def part(expr, n):
    """homogeneous part of degree n in (y, z)"""
    P = sp.Poly(sp.expand(expr), y, z)
    return sp.expand(sum(cf * y**i * z**j for (i, j), cf in P.terms() if i + j == n))


def part_b(n):
    b = sp.Function('b')(x); th = sp.Function('theta')(x); c = sp.Function('c')(x)
    be = sp.Function('b_eta')(x); bz = sp.Function('b_zeta')(x)
    eta = y * sp.cos(th) - z * sp.sin(th)
    zeta = y * sp.sin(th) + z * sp.cos(th)
    B = [be * eta + bz * zeta + hom(3, 'Bx3'),
         b * sp.sin(th) + hom(2, 'By2'),
         b * sp.cos(th) + hom(2, 'Bz2')]
    F = dot(B, B); J = curl(B)
    W = [hom(n + 2, f'W{i}') for i in range(3)]
    w = [c * eta**(n + 1) + W[0], W[1], W[2]]
    f = dot(w, B)
    Wpar = W[1] * sp.sin(th) + W[2] * sp.cos(th)
    dzeta = lambda g: sp.sin(th) * sp.diff(g, y) + sp.cos(th) * sp.diff(g, z)
    lap_perp = lambda g: sp.diff(g, y, 2) + sp.diff(g, z, 2)
    E1 = dot(w, grad(F)) - 2 * dot(B, grad(f)) + 2 * dot(w, cross(J, B))
    for m in range(n + 1):
        assert sp.simplify(part(E1, m)) == 0, ('E1 order', m)
    r1 = sp.simplify(part(E1, n + 1) + 2 * b**2 * dzeta(Wpar))
    lapf = sum(sp.diff(f, v, 2) for v in X)
    for m in range(n):
        assert sp.simplify(part(lapf, m)) == 0, ('lap f order', m)
    claim = ((n + 2) * (n + 1) * c * be * eta**n + (n + 1) * n * c * bz * eta**(n - 1) * zeta + b * lap_perp(Wpar))
    r2 = sp.simplify(sp.expand(part(lapf, n) - claim))
    rhs = part(dot(J, curl(w)) - dot(w, curl(J)), n)
    # rhs must be a multiple of eta^n: divide
    q = sp.simplify(rhs / eta**n)
    r3 = (sp.diff(q, y) == 0 and sp.diff(q, z) == 0) or (sp.simplify(sp.diff(q, y)) == 0 and sp.simplify(sp.diff(q, z)) == 0)
    # the field-line curvature component: e_x.(B.grad)B on l equals b*b_zeta
    curv = sp.simplify(sum(B[j] * sp.diff(B[0], X[j]) for j in range(3)).subs({y: 0, z: 0}) - b * bz)
    print(f'Part B, n = {n}: residual of claim 1: {r1}; residual of claim 2: {r2}; rhs is a multiple of eta^n: {r3};'
          f' e_x.(B.grad)B - b b_zeta on l: {curv}')
    assert r1 == 0 and r2 == 0 and r3 and curv == 0


if __name__ == '__main__':
    part_a()
    for n in (2, 3, 4):
        part_b(n)
    print('ALL OK')
