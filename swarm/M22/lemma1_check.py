"""M22 Lemma 1 (propagation of the zero strain from second order on): exact symbolic checks (sympy).

Part A: the three identities used (generic smooth chi, v):
   (I1) [v,B] = grad(v.B) - 2 S_v B                       for B = grad chi,
   (I2) v(F) = 2 S_v(B,B) + 2 B.[v,B],  F = |B|^2,
   (I3) div[v,B] = v.grad(div B) - B.grad(div v).
Part B: the leading normal orders at the line l = x-axis, with x-dependent coefficients, n = 2, 3, 4:
   chi = b(x) (y sin th(x) + z cos th(x)) + (generic cubic in (y,z) with x-dependent coefficients) + O(rho^5-ish),
   w   = c(x) eta^(n+1) e_x + W_(n+2)(x; y, z)  (generic vector polynomial, homogeneous of degree n+2 in (y,z)),
   eta = y cos th - z sin th (the coordinate orthogonal to l and B0(x)), zeta = y sin th + z cos th.
   Claims:  [w(F) - 2 B(f)]_(n+1) = -2 b^2 d_zeta (W_(n+2) . e_par)              (f = w.B),
            [Delta f]_n = (n+1) n c b' eta^(n-1) zeta + (n+2)(n+1) c b th' eta^n + b Delta_perp (W_(n+2).e_par).
   So d_zeta(W.e_par) = 0 (first claim), W.e_par = d eta^(n+2), and the eta^(n-1) zeta coefficient of Delta f = 0
   gives c b' = 0, i.e. c F' = 0 with F' = 2 b b'.
Run: swarm/sw run M22 swarm/M22/lemma1_check.py
"""
import sympy as sp

x, y, z, eps = sp.symbols('x y z epsilon')
X = (x, y, z)


def grad(f):
    return [sp.diff(f, v) for v in X]


def div(v):
    return sum(sp.diff(v[i], X[i]) for i in range(3))


def bracket(u, B):
    return [sum(u[j] * sp.diff(B[i], X[j]) - B[j] * sp.diff(u[i], X[j]) for j in range(3)) for i in range(3)]


def strain(v):
    return [[(sp.diff(v[i], X[j]) + sp.diff(v[j], X[i])) / 2 for j in range(3)] for i in range(3)]


def part_a():
    chi = sp.Function('chi')(x, y, z)
    v = [sp.Function(f'v{i}')(x, y, z) for i in range(3)]
    B = grad(chi)
    S = strain(v)
    vB = sum(v[i] * B[i] for i in range(3))
    br = bracket(v, B)
    i1 = [sp.simplify(br[i] - sp.diff(vB, X[i]) + 2 * sum(S[i][j] * B[j] for j in range(3))) for i in range(3)]
    F = sum(b * b for b in B)
    vF = sum(v[i] * sp.diff(F, X[i]) for i in range(3))
    i2 = sp.simplify(vF - 2 * sum(S[i][j] * B[i] * B[j] for i in range(3) for j in range(3))
                     - 2 * sum(B[i] * br[i] for i in range(3)))
    i3 = sp.simplify(div(br) - sum(v[i] * sp.diff(div(B), X[i]) for i in range(3))
                     + sum(B[i] * sp.diff(div(v), X[i]) for i in range(3)))
    print('Part A: I1', i1, ' I2', i2, ' I3', i3)
    assert i1 == [0, 0, 0] and i2 == 0 and i3 == 0


def hom(n, name):
    """generic homogeneous polynomial of degree n in (y,z) with coefficients functions of x"""
    return sum(sp.Function(f'{name}_{i}')(x) * y**i * z**(n - i) for i in range(n + 1))


def order(expr, n):
    """coefficient of eps^n after y -> eps y, z -> eps z"""
    e = sp.expand(expr.subs({y: eps * y, z: eps * z}, simultaneous=True))
    return sp.expand(e.coeff(eps, n))


def part_b(n):
    b = sp.Function('b')(x); th = sp.Function('theta')(x); c = sp.Function('c')(x)
    eta = y * sp.cos(th) - z * sp.sin(th)
    zeta = y * sp.sin(th) + z * sp.cos(th)
    # odd potential: linear part b zeta, generic cubic part (harmonicity is not needed at these orders:
    # only the 1- and 2-normal-jet of B = grad chi on the line enter), no quadratic part (parity)
    chi = b * zeta + hom(3, 'q')
    B = grad(chi)
    F = sum(t * t for t in B)
    W = [hom(n + 2, f'W{i}') for i in range(3)]
    w = [c * eta**(n + 1) + W[0], W[1], W[2]]
    f = sum(w[i] * B[i] for i in range(3))
    wF = sum(w[i] * sp.diff(F, X[i]) for i in range(3))
    Bf = sum(B[i] * sp.diff(f, X[i]) for i in range(3))
    Wpar = W[1] * sp.sin(th) + W[2] * sp.cos(th)                       # W . e_par
    dzeta = lambda g: sp.sin(th) * sp.diff(g, y) + sp.cos(th) * sp.diff(g, z)
    lap_perp = lambda g: sp.diff(g, y, 2) + sp.diff(g, z, 2)
    # lower orders vanish
    for m in range(n + 1):
        assert sp.simplify(order(wF - 2 * Bf, m)) == 0, ('wF-2Bf order', m)
    for m in range(n):
        assert sp.simplify(order(sum(sp.diff(f, v, 2) for v in X), m)) == 0, ('lap f order', m)
    r1 = sp.simplify(order(wF - 2 * Bf, n + 1) + 2 * b**2 * dzeta(Wpar))
    lapf = order(sum(sp.diff(f, v, 2) for v in X), n)
    claim = ((n + 1) * n * c * sp.diff(b, x) * eta**(n - 1) * zeta
             + (n + 2) * (n + 1) * c * b * sp.diff(th, x) * eta**n + b * lap_perp(Wpar))
    r2 = sp.simplify(sp.expand(lapf - claim))
    print(f'Part B, n = {n}: residual of claim 1: {r1}; residual of claim 2: {r2}')
    assert r1 == 0 and r2 == 0


if __name__ == '__main__':
    part_a()
    for n in (2, 3, 4):
        part_b(n)
    print('ALL OK')
