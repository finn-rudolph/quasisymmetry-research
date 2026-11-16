"""Independent verification (does not use the recurrence logic, only its output): on an axis of the class G = 0,
kappa^2 = A + B cos(2 nu s), tau = -nu/kappa^2, the polynomial coordinate map x = x0 + sum_{n<=3} r^n V_n built from
engine2's V1, V2, V3 (P = T = 0, b2 = u^2/2) satisfies the vacuum Boozer equations
  E1 = Dx.x_r, E2 = Dx.x_theta, E3 = Dx.x_s - 1/B^2, E4 = x_r.(x_theta x x_s) - r/B^2,  Dx = x_s + (nu + j2 r^2) x_theta,
to the orders E1 = O(r^3), E2, E3, E4 = O(r^4) (formal second-order quasisymmetry, P3 complete), and E2 = O(r^3) only
for a wrong b20.  Direct substitution with sympy + 50-digit evaluation."""
import sympy as sp, mpmath as mp
from flint import fmpq
from engine2 import Engine2
mp.mp.dps = 50

def build(b20):
    E = Engine2()
    E.setB(); E.first_order()
    E.level(2); E.level(3)
    zero = {('P%d' % i): fmpq(0) for i in range(E.kmax + 1)}
    zero.update({('T%d' % i): fmpq(0) for i in range(E.kmax + 1)})
    consts = {'b20': b20, 'b11': fmpq(0), 'b02': fmpq(0), 'c30': fmpq(1, 3), 'c21': fmpq(2, 5), 'c12': fmpq(-1, 4),
              'c03': fmpq(1, 7), 'j2': fmpq(3, 8), 'j4': fmpq(0)}
    zero.update(consts)
    V = {n: [E.red(c.subs(zero)) for c in E.V[n]] for n in (1, 2, 3)}
    return E, V, consts

s, r, th = sp.symbols('s r theta')
nu = sp.Rational(3, 7); Bc = sp.Rational(4, 3); A = sp.sqrt(1 + Bc ** 2)
kap = sp.sqrt(A + Bc * sp.cos(2 * nu * s)); tau = -nu / kap ** 2
def to_sympy(E, p):
    loc = {'L': 1 / kap, 'k0': kap, 'k1': sp.diff(kap, s), 'nu': nu, 'nui': 1 / nu, 'u': sp.cos(th), 'v': sp.sin(th)}
    tot = 0
    for m, c in p.to_dict().items():
        term = sp.Rational(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                term *= loc[E.names[i]] ** int(e)
        tot += term
    return tot

def residuals(b20):
    E, V, consts = build(b20)
    comp = [sum(r ** n * to_sympy(E, V[n][i]) for n in (1, 2, 3)) for i in range(3)]      # (X, Y, Z) in (n, b, t)
    X, Y, Z = comp
    def d_s(W):       # Frenet derivative of a vector with components (X, Y, Z); axis tangent added separately
        return [sp.diff(W[0], s) - tau * W[1] + kap * W[2], sp.diff(W[1], s) + tau * W[0], sp.diff(W[2], s) - kap * W[0]]
    xs = d_s(comp); xs[2] = xs[2] + 1
    xr = [sp.diff(c, r) for c in comp]; xt = [sp.diff(c, th) for c in comp]
    j2 = sp.Rational(3, 8)
    Dx = [xs[i] + (nu + j2 * r ** 2) * xt[i] for i in range(3)]
    dot = lambda a, b: sum(a[i] * b[i] for i in range(3))
    u, v = sp.cos(th), sp.sin(th)
    b2 = sp.Rational(int(b20.p), int(b20.q)) * u ** 2
    b3 = sp.Rational(1, 3) * u ** 3 + sp.Rational(2, 5) * u ** 2 * v - sp.Rational(1, 4) * u * v ** 2 + sp.Rational(1, 7) * v ** 3
    Bm = 1 + r * u + r ** 2 * b2 + r ** 3 * b3
    det = xr[0] * (xt[1] * xs[2] - xt[2] * xs[1]) - xr[1] * (xt[0] * xs[2] - xt[2] * xs[0]) + xr[2] * (xt[0] * xs[1] - xt[1] * xs[0])
    return {'E1': dot(Dx, xr), 'E2': dot(Dx, xt), 'E3': dot(Dx, xs) - 1 / Bm ** 2, 'E4': det - r / Bm ** 2}

for b20 in (fmpq(1, 2), fmpq(3, 5)):
    R = residuals(b20)
    fn = {k: sp.lambdify((r, th, s), e, 'mpmath') for k, e in R.items()}
    print('b20 =', b20)
    for (t0, s0) in ((mp.mpf('0.7'), mp.mpf('0.4')), (mp.mpf('2.9'), mp.mpf('-1.3'))):
        out = []
        for k, order in (('E1', 3), ('E2', 4), ('E3', 4), ('E4', 4)):
            v1 = fn[k](mp.mpf(10) ** -8, t0, s0) / mp.mpf(10) ** (-8 * order)
            v2 = fn[k](mp.mpf(10) ** -9, t0, s0) / mp.mpf(10) ** (-9 * order)
            out.append('%s/r^%d: %s , %s' % (k, order, mp.nstr(v1, 6), mp.nstr(v2, 6)))
        print('  (theta, s) = (%s, %s):  ' % (t0, s0) + ' | '.join(out))
