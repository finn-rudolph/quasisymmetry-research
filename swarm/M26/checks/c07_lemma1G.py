"""M26 check c07: the propagation lemma for an arbitrary field B with the parity structure (L') on the line
(M24's Lemma 1G; used in the part on equilibria with pressure).  No equation for curl B is assumed.

(L'): on l, B != 0, B perp l, d_m B_n = 0 for normal m, n.  Frame e_par = B0/b, e_perp = e_par x e_x, coordinates eta, zeta.
For w = c(x) eta^(n+1) e_x + w_(n+2) + ..., f = w.B, J = curl B, n = 2, 3:
 (1) f = O(rho^(n+2)), [f]_(n+2) = c eta^(n+1) (b_eta eta + b_zeta zeta) + b omega,  omega = e_par.[w]_(n+2),
     b_eta = d_eta B_x, b_zeta = d_zeta B_x on l;
 (2) b b_zeta = e_x.(B.grad)B on l   (= |B|^2 times the component along l of the field-line curvature);
 (3) [w(F) - 2 B(f) + 2 w.(J x B)]_(n+1) = -2 b^2 d_zeta omega;
 (4) with omega = d eta^(n+2): Lap_perp [f]_(n+2) = (n+2)(n+1)(c b_eta + b d) eta^n + (n+1) n c b_zeta eta^(n-1) zeta;
 (5) [J.curl w - w.curl J]_n = -(n+1) c (J.e_par) eta^n   (no eta^(n-1) zeta term).
"""
import sys
import sympy as sp
from nser import NS, x, homog, lap

yy, zz = sp.symbols('y z', real=True)
ok_all = True


def report(name, good):
    global ok_all
    ok_all &= bool(good)
    print(('PASS' if good else 'FAIL'), name)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def ns_from_expr(e, N):
    p = sp.Poly(sp.expand(e), yy, zz)
    return NS({(i, j): c for (i, j), c in p.terms()}, N)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def curl(v):
    return [v[2].dy() - v[1].dz(), v[0].dz() - v[2].dx(), v[1].dx() - v[0].dy()]


def grad(f):
    return [f.dx(), f.dy(), f.dz()]


def dd(v, f):
    return v[0] * f.dx() + v[1] * f.dy() + v[2] * f.dz()


N = 8
b1 = sp.Function('b1')(x)
b2 = sp.Function('b2')(x)
bb = sp.sqrt(b1**2 + b2**2)
Y, Z = NS.Y(N), NS.Z(N)
# generic B with (L'): B_x = p1 y + p2 z + higher, B_y = b1 + (degree >= 2), B_z = b2 + (degree >= 2)
p1, p2 = sp.Function('p1')(x), sp.Function('p2')(x)
B = [Y * p1 + Z * p2 + homog(2, 'Bx', N) + homog(3, 'Bx', N),
     NS.const(b1, N) + homog(2, 'By', N) + homog(3, 'By', N),
     NS.const(b2, N) + homog(2, 'Bz', N) + homog(3, 'Bz', N)]
F = dot(B, B)
J = curl(B)
eta = (b2 * yy - b1 * zz) / bb
zeta = (b1 * yy + b2 * zz) / bb
b_eta = (b2 * p1 - b1 * p2) / bb          # d_eta B_x on l
b_zeta = (b1 * p1 + b2 * p2) / bb         # d_zeta B_x on l
BgB = [dd(B, B[i]) for i in range(3)]
report('(2) b b_zeta = e_x.(B.grad)B on l', zero(BgB[0].part(0) - bb * b_zeta))
report('    grad F = F\' e_x on l under (L\')', zero(F.dy().part(0)) and zero(F.dz().part(0)))


def d_zeta(e):
    return (b1 * sp.diff(e, yy) + b2 * sp.diff(e, zz)) / bb


for n in (2, 3):
    c = sp.Function('c')(x)
    w1 = ns_from_expr(c * eta**(n + 1), N)
    wg = [homog(n + 2, 'v%d' % a, N) + homog(n + 3, 'v%d' % a, N) for a in range(3)]
    w = [w1 + wg[0], wg[1], wg[2]]
    f = dot(w, B)
    om = (b1 * wg[1].part(n + 2) + b2 * wg[2].part(n + 2)) / bb
    report('n=%d (1) f = O(rho^(n+2)), [f]_(n+2) = c eta^(n+1)(b_eta eta + b_zeta zeta) + b omega' % n,
           f.order() == n + 2 and zero(f.part(n + 2) - c * eta**(n + 1) * (b_eta * eta + b_zeta * zeta) - bb * om))
    lhs = dd(w, F) - dd(B, f) * 2 + dot(w, cross(J, B)) * 2
    report('n=%d (3) [w(F) - 2B(f) + 2w.(J x B)]_(n+1) = -2 b^2 d_zeta omega' % n,
           all(zero(lhs.part(k)) for k in range(0, n + 1)) and zero(lhs.part(n + 1) + 2 * bb**2 * d_zeta(om)))
    # (4), (5): w_(n+2) with e_par-component d eta^(n+2), other components generic
    d = sp.Function('d')(x)
    g2 = homog(n + 2, 'g', N)
    wpar = d * eta**(n + 2)
    wy = ns_from_expr(wpar * b1 / bb, N) + ns_from_expr(sp.expand(g2.part(n + 2) * b2 / bb), N)
    wz = ns_from_expr(wpar * b2 / bb, N) - ns_from_expr(sp.expand(g2.part(n + 2) * b1 / bb), N)
    w = [w1 + homog(n + 2, 'q', N), wy, wz]
    f = dot(w, B)
    Lf = lap(f)
    claim = (n + 2) * (n + 1) * (c * b_eta + bb * d) * eta**n + (n + 1) * n * c * b_zeta * eta**(n - 1) * zeta
    report('n=%d (4) Lap_perp [f]_(n+2) = (n+2)(n+1)(c b_eta + b d) eta^n + (n+1) n c b_zeta eta^(n-1) zeta' % n,
           all(zero(Lf.part(k)) for k in range(0, n)) and zero(Lf.part(n) - claim))
    rhs = dot(J, curl(w)) - dot(w, curl(J))
    Jpar = (b1 * J[1].part(0) + b2 * J[2].part(0)) / bb
    report('n=%d (5) [J.curl w - w.curl J]_n = -(n+1) c (J.e_par) eta^n' % n,
           all(zero(rhs.part(k)) for k in range(0, n)) and zero(rhs.part(n) + (n + 1) * c * Jpar * eta**n))

print('ALL OK' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
