"""X77 brief writer's first test (exact, sympy over Q(b, w0, ...)).

Setting: X65's model (swarm/X65/lane/result.md (9); fact 3ce08a68), the vacuum instance of X76's bundle form
(6)-(7): coordinates (s, x, y), F = 1 + x, G = y, X = y d_x + b x d_y, B = F d_s + X, u = d_s (fibre),
inverse metric g^ss = F, g^si = X^i, g^ij = K^ij + X^i X^j / F, K^-1 = [[A, C], [C, (C^2 + w0^2/F)/A]].
The free data (A, C) are the fibre loop (conformal class of g on ker B^flat at fixed determinant).

Part 1 (any point, any A, C): the principal symbol of Ric in the loop variation h = delta g (h(B, .) = 0, tr h = 0)
splits relative to B (n = B/|B|, xi = xi_n n + xi_perp):
  sigma(n, n) = 0                                   (Raychaudhuri / Bochner: Ric(B,B) is first order)
  sigma(n, e) = 1/2 xi_n h(xi_perp, e)              (Codazzi, 2 components)
  tr_{B-perp} sigma = h(xi_perp, xi_perp)           (Gauss, 1 component; = symbol of the scalar curvature R)
  traceless_{B-perp} sigma = -1/2 xi_n^2 h          (evolution of the loop along B, 2 components)
Part 2 (core x = y = 0, generic 2-jets of A and C): the actual Ricci tensor. Checks:
  Ric(B,B) has no second derivatives; its first derivatives of (A, C) normal to the core enter only as A_x/2 + C_y/2;
  Ric(B,u) = Ric(B,B)/F and Ric(u,u) = Ric(B,B)/F^2 at the core (u = B/F there);
  R contains A_yy with coefficient proportional to (C^2 + w0^2)/A^2 != 0.
Part 3: the Douglis-Nirenberg determinant of {Ric(B,B), R} at a conormal xi = (0, xi_x, xi_y) of a surface through
  the core is xi_y ((A xi_x + C xi_y)^2 + w0^2 xi_y^2) / A^2 (up to a constant): noncharacteristic on y = 0.
  Pairs {Ric(B,B), E} with E a Codazzi, evolution, Ric(B,u) or Ric(u,u) component: determinant 0 at the core for
  every such xi.
"""
import sys
import sympy as sp

s, x, y = sp.symbols("s x y", real=True)
b, w0 = sp.symbols("b w0", real=True, nonzero=True)
Q = [s, x, y]


def metric_inv(A, C, xx=x, yy=y):
    F = 1 + xx
    Xv = [yy, b * xx]
    K = sp.Matrix([[A, C], [C, (C**2 + w0**2 / F) / A]])
    gi = sp.zeros(3, 3)
    gi[0, 0] = F
    for i in range(2):
        gi[0, i + 1] = gi[i + 1, 0] = Xv[i]
        for j in range(2):
            gi[i + 1, j + 1] = K[i, j] + Xv[i] * Xv[j] / F
    return gi, F, Xv


def part1():
    A, C, dA, dC = sp.symbols("A C dA dC", real=True)
    xs, ys = sp.symbols("x0 y0", real=True)
    gi, F, Xv = metric_inv(A, C, xs, ys)
    g = sp.simplify(gi.inv())
    Bv = sp.Matrix([F, Xv[0], Xv[1]])
    # variation of the loop: only K^ij varies
    dK = sp.Matrix([[dA, dC], [dC, sp.diff((C**2 + w0**2 / F) / A, A) * dA + sp.diff((C**2 + w0**2 / F) / A, C) * dC]])
    dgi = sp.zeros(3, 3)
    for i in range(2):
        for j in range(2):
            dgi[i + 1, j + 1] = dK[i, j]
    h = sp.simplify(-g * dgi * g)
    assert all(sp.simplify(e) == 0 for e in h * Bv), "h(B,.) != 0"
    assert sp.simplify((gi * h).trace()) == 0, "tr h != 0"
    xi = sp.Matrix(sp.symbols("xs xx xy", real=True))
    xis = gi * xi  # metric dual
    hx = h * xis
    nrm = (xi.T * xis)[0, 0]
    sig = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            sig[i, j] = (xi[i] * hx[j] + xi[j] * hx[i] - nrm * h[i, j]) / 2  # tr h = 0
    Fv = (Bv.T * g * Bv)[0, 0]
    assert sp.simplify(Fv - F) == 0
    xin = (xi.T * Bv)[0, 0] / sp.sqrt(F)  # xi(n)
    nvec = Bv / sp.sqrt(F)
    xperp = xis - xin * nvec
    # (n, n)
    assert sp.simplify((nvec.T * sig * nvec)[0, 0]) == 0
    # (n, e) for e in B-perp: use e = projection of coordinate vectors
    P = sp.eye(3) - nvec * nvec.T * g  # g-orthogonal projector onto B-perp
    for k in range(3):
        e = P * sp.eye(3)[:, k]
        lhs = (nvec.T * sig * e)[0, 0]
        rhs = xin * (xperp.T * h * e)[0, 0] / 2
        assert sp.simplify(lhs - rhs) == 0, ("codazzi", k)
    # B-perp block: sigma(e, e') = 1/2 h(xperp, xperp) g(e, e') - 1/2 xin^2 h(e, e')
    for k in range(3):
        for l in range(3):
            e, f = P * sp.eye(3)[:, k], P * sp.eye(3)[:, l]
            lhs = (e.T * sig * f)[0, 0]
            rhs = (xperp.T * h * xperp)[0, 0] * (e.T * g * f)[0, 0] / 2 - xin**2 * (e.T * h * f)[0, 0] / 2
            assert sp.simplify(lhs - rhs) == 0, ("perp", k, l)
    # scalar curvature symbol = h(xperp, xperp)
    Rsym = (gi * sig).trace()
    assert sp.simplify(Rsym - (xperp.T * h * xperp)[0, 0]) == 0
    print("Part 1 PASS: symbol splits as Raychaudhuri 0 / Codazzi xi_n h(xi_perp,.)/2 / Gauss h(xi_perp,xi_perp) /"
          " traceless evolution -xi_n^2 h/2, at a general point for general (A, C)")
    return True


def jet(name):
    c = {k: sp.Symbol(f"{name}_{k}") for k in ["0", "s", "x", "y", "ss", "sx", "sy", "xx", "xy", "yy"]}
    f = (c["0"] + c["s"] * s + c["x"] * x + c["y"] * y
         + (c["ss"] * s**2 + c["xx"] * x**2 + c["yy"] * y**2) / 2 + c["sx"] * s * x + c["sy"] * s * y + c["xy"] * x * y)
    return f, c


def part2():
    Af, a = jet("a")
    Cf, c = jet("c")
    gi, F, Xv = metric_inv(Af, Cf)
    g = gi.inv()
    at0 = {s: 0, x: 0, y: 0}
    # Christoffels as expressions, then derivatives at the origin
    dg = [[[sp.diff(g[i, j], q) for q in Q] for j in range(3)] for i in range(3)]
    Gam = [[[sum(gi[k, d] * (dg[d][i][j] + dg[d][j][i] - dg[i][j][d]) for d in range(3)) / 2
             for j in range(3)] for i in range(3)] for k in range(3)]
    G0 = [[[sp.simplify(Gam[k][i][j].subs(at0)) for j in range(3)] for i in range(3)] for k in range(3)]
    dG0 = [[[[sp.simplify(sp.diff(Gam[k][i][j], Q[l]).subs(at0)) for l in range(3)] for j in range(3)]
            for i in range(3)] for k in range(3)]
    Ric = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            Ric[i, j] = sp.simplify(sum(dG0[k][i][j][k] - dG0[k][i][k][j] for k in range(3))
                                    + sum(G0[k][k][l] * G0[l][i][j] - G0[k][j][l] * G0[l][i][k]
                                          for k in range(3) for l in range(3)))
    gi0 = gi.subs(at0)
    Bv = sp.Matrix([1, 0, 0])  # B = F d_s + X = d_s at the core (F = 1, X = 0)
    uv = sp.Matrix([1, 0, 0])
    RBB = sp.expand((Bv.T * Ric * Bv)[0, 0])
    RBu = sp.expand((Bv.T * Ric * uv)[0, 0])
    Ruu = sp.expand((uv.T * Ric * uv)[0, 0])
    R = sp.simplify((gi0 * Ric).trace())
    second = [a[k] for k in ["ss", "sx", "sy", "xx", "xy", "yy"]] + [c[k] for k in ["ss", "sx", "sy", "xx", "xy", "yy"]]
    out = []
    # Ric(B,B): no second derivatives
    for v in second:
        assert sp.diff(RBB, v) == 0, ("RBB second order in", v)
    # normal first derivatives: d/d a_x = 1/2, d/d c_y = 1/2, d/d a_y = d/d c_x = 0 (at the core, for all data)
    for v, val in [(a["x"], sp.Rational(1, 2)), (c["y"], sp.Rational(1, 2)), (a["y"], 0), (c["x"], 0)]:
        d = sp.simplify(sp.diff(RBB, v))
        assert sp.simplify(d - val) == 0, ("RBB first-order coefficient", v, d)
    out.append("Ric(B,B) at the core: no 2nd derivatives; d/dA_x = d/dC_y = 1/2, d/dA_y = d/dC_x = 0")
    assert sp.simplify(RBu - RBB) == 0 and sp.simplify(Ruu - RBB) == 0
    out.append("Ric(B,u) = Ric(u,u) = Ric(B,B) at the core (F = 1, u = B there)")
    cAyy = sp.simplify(sp.diff(R, a["yy"]))
    cCyy = sp.simplify(sp.diff(R, c["yy"]))
    cAxx = sp.simplify(sp.diff(R, a["xx"]))
    out.append(f"R at the core: dR/dA_yy = {cAyy}, dR/dC_yy = {cCyy}, dR/dA_xx = {cAxx}")
    target = -(c["0"]**2 + w0**2) / a["0"]**2
    assert sp.simplify(cAyy / target).is_number, cAyy
    # Douglis-Nirenberg determinant of {RBB (first order), R (second order)} at conormal (0, X1, Y1)
    X1, Y1 = sp.symbols("X1 Y1", real=True)
    row1 = [sp.diff(RBB, a["x"]) * X1 + sp.diff(RBB, a["y"]) * Y1, sp.diff(RBB, c["x"]) * X1 + sp.diff(RBB, c["y"]) * Y1]
    def sym2(E, f):
        return (sp.diff(E, f["xx"]) * X1**2 + sp.diff(E, f["xy"]) * X1 * Y1 + sp.diff(E, f["yy"]) * Y1**2)
    for name, E in [("R", R), ("Ric(B,u)", RBu), ("Ric(u,u)", Ruu)] + \
            [(f"Ric_{i}{j}", Ric[i, j]) for i in range(3) for j in range(i, 3)]:
        row2 = [sym2(E, a), sym2(E, c)]
        det = sp.factor(sp.simplify(row1[0] * row2[1] - row1[1] * row2[0]))
        out.append(f"DN det {{Ric(B,B), {name}}} at (0, X1, Y1): {det}")
    return out


if __name__ == "__main__":
    part1()
    for line in part2():
        print(line)
    print("DONE")
    sys.exit(0)
