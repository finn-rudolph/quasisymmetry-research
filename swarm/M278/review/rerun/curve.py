"""M278. The curve Gamma_3 of cubic-first P5 geometries with shear on the lambda = 2 conic, and its closure test.

Step 1 (exact): rerun conic_solve (all pivots verified), take F_s = Q3[-2,0] and G_s = Q4[-2,0] primitive parts in
(A, v, y = W^2), check that every other remaining coefficient is a multiple of F_s, and form Res_y(F_s, G_s).
Step 2 (numerical, float64/mpmath): real points A > 1, y > 0; along them j2, pp, b_C and the half-turn test of
X151 periodic.md / X158 sharpness.md: z = Y(pi/2) . (U(0) x (-V(pi/2))) (separation of the two extremal normal
lines, times W) and the angle between the two normals.
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun")
import sympy as s
import numpy as np
import conic_solve as CSV

A, v, W, y = s.symbols('A v W y')


def exact():
    f, out = CSV.main([1])
    def prim(e):
        num = s.together(e).as_numer_denom()[0]
        p = s.Poly(s.expand(num), A, v, W, domain=s.QQ)
        return p
    F = prim(out[('Q3', -2, 0)])
    G = prim(out[('Q4', -2, 0)])
    # strip W powers
    def strip(p):
        e = p.as_expr()
        while s.Poly(e, W).eval(0) == 0:
            e = s.cancel(e/W)
        P = s.Poly(e, A, v, W, domain=s.QQ).primitive()[1]
        return P
    F, G = strip(F), strip(G)
    for key, e in out.items():
        if key == ('Q4', -2, 0):
            continue
        num = s.Poly(s.together(e).as_numer_denom()[0], A, v, W, domain=s.QQ)
        assert num.rem(F).is_zero, key
    print('all remaining P5 coefficients except Q4[-2,0] are multiples of F_s')
    Fy = s.Poly(F.as_expr().subs(W, s.sqrt(y)), A, v, y, domain=s.QQ)
    Gy = s.Poly(G.as_expr().subs(W, s.sqrt(y)), A, v, y, domain=s.QQ)
    print('F_s =', s.factor(Fy.as_expr()))
    print('G_s =', Gy.as_expr())
    res = s.Poly(s.resultant(Fy.as_expr(), Gy.as_expr(), y), A, v, domain=s.QQ)
    fac = s.factor_list(res.as_expr())
    print('Res_y(F_s, G_s) factors:')
    for g, e in fac[1]:
        print('   multiplicity', e, 'degrees (A, v)', s.degree(g, A), s.degree(g, v), '::', str(g)[:400])
    subs = {name: CSV.expr(f, f.sub[name]) for name in
            ('j2', 'pp', 'pp2', 'bC', 'aC', 'b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'I4', 'e40', 'e31', 'e22', 'e13', 'e04')}
    return Fy, Gy, res, subs


def frame_test(Av, vv, Wv, steps=4000):
    """RK4 for X158 sharpness (1); returns z (triple product), cos of the angle between the two normals."""
    a, b = np.sqrt((Av + 1)/2), np.sqrt((Av - 1)/2)
    c, d = (a + b)/Wv, (a - b)/Wv
    def rhs(t, F):
        T, U, V, Y = F
        return np.array([c*np.cos(t)*U - d*np.sin(t)*V, -c*np.cos(t)*T + vv*V, d*np.sin(t)*T - vv*U, T])
    F = np.array([[1., 0, 0], [0, 1., 0], [0, 0, 1.], [0, 0, 0]])
    h = (np.pi/2)/steps
    t = 0.0
    for _ in range(steps):
        k1 = rhs(t, F); k2 = rhs(t + h/2, F + h/2*k1); k3 = rhs(t + h/2, F + h/2*k2); k4 = rhs(t + h, F + h*k3)
        F = F + h/6*(k1 + 2*k2 + 2*k3 + k4); t += h
    T, U, V, Y = F
    n0 = np.array([0, 1., 0]); n1 = -V
    z = float(Y @ np.cross(n0, n1))
    return z, float(n0 @ n1), Y, n1


def main():
    Fy, Gy, res, subs = exact()
    Ff = s.lambdify((A, v, y), Fy.as_expr(), 'numpy')
    Gf = s.lambdify((A, v, y), Gy.as_expr(), 'numpy')
    fs = {k: s.lambdify((A, v, W), e, 'numpy') for k, e in subs.items()}
    fac = [g for g, e in s.factor_list(res.as_expr())[1]]
    pts = []
    grid = sorted(set([float(1 + 10.0**e) for e in np.linspace(-4, 3, 141)]))
    for Av in grid:
        for g in fac:
            if not g.has(v):
                continue
            pv = s.Poly(g.subs(A, s.Rational(repr(float(Av)))), v)
            for rt in np.roots([float(cf) for cf in pv.all_coeffs()]):
                if abs(rt.imag) > 1e-9*max(1, abs(rt)):
                    continue
                vv = rt.real
                py = s.Poly(Fy.as_expr().subs({A: s.Rational(repr(float(Av))), v: s.Rational(repr(float(vv)))}), y)
                for ry in np.roots([float(cf) for cf in py.all_coeffs()]):
                    if abs(ry.imag) > 1e-9 or ry.real <= 0:
                        continue
                    yy = ry.real
                    scale = max(1.0, abs(yy))**3*max(1.0, abs(vv))**6*Av**5
                    if abs(Gf(Av, vv, yy)) < 1e-6*scale:
                        pts.append((Av, vv, yy))
    print('real points with A > 1, y > 0:', len(pts))
    rows = []
    for Av, vv, yy in pts:
        Wv = np.sqrt(yy)
        z, cs, Y, n1 = frame_test(Av, vv, Wv)
        row = dict(A=Av, v=vv, W=Wv, j2=float(fs['j2'](Av, vv, Wv)), pp=float(fs['pp'](Av, vv, Wv)),
                   bC=float(fs['bC'](Av, vv, Wv)), z=z, angle_over_pi=float(np.arccos(max(-1, min(1, cs)))/np.pi),
                   resF=float(Ff(Av, vv, yy)), resG=float(Gf(Av, vv, yy)))
        rows.append(row)
        print(' '.join(f"{k}={row[k]:+.6g}" for k in ('A', 'v', 'W', 'j2', 'pp', 'bC', 'z', 'angle_over_pi')), flush=True)
    json.dump(rows, open('swarm/M278/review/rerun/curve_points.json', 'w'), indent=0)


if __name__ == '__main__':
    main()
