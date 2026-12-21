"""M278. The surface Sigma of quadratic-first P5 geometries WITH shear on the lambda = 1 conic, and closure on it.

Sigma: F_q(A, v, y) = 0 with y = n^2 = W^2, v = I2/n; j2 from C42[0,0]; pair V = b2C = n (1 - 2 A I2^2)/4 - j2.
(Gamma_1 = Sigma & {j2 = 0}; Gamma_0 = Sigma & {b2C = 0}.) Exact part from quad_shear.Conic; then numerics
(float64): grid over (A, v), both roots y of F_q, half-turn data z (separation) and angle of X151 periodic.md.
Prints sign changes of z along grid lines and, on the meeting curve z = 0, the range of the meeting angle.
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun")
import numpy as np
import sympy as s
import quad_shear as QS
import conic_solve as CSV
from closure_scan import frames

A, v, W, y = s.symbols('A v W y')


def setup():
    f = QS.Conic(True)
    f.add(2); f.add(3)
    f.auto("b11 b20 b02 pp c21 c30 c12 I4 a2C b2C")
    f.add(4)
    f.auto("e31 e13 e22 e40 e04 pp2")
    eqs = {key: s.factor(CSV.expr(f, val, 1)) for key, val in f.eqs.items()}
    Fq = (A**2 - 1)*(4*y**2*v**2*(3*A*v**2 + A - 2*v) + 2*y*(4*v**2 - 1)) - 3*A + 8*v
    for key in (('Q4', -4, 0), ('Q4', -2, 0)):
        num = s.together(eqs[key]).as_numer_denom()[0]
        assert s.rem(s.Poly(num.subs(W, s.sqrt(y)), A, v, y), s.Poly(Fq, A, v, y)) == 0 or \
            s.Poly(s.expand(num.subs(W, s.sqrt(y))), A, v, y).rem(s.Poly(Fq, A, v, y)).is_zero, key
    assert set(eqs) == {('C42', 0, 0), ('Q4', -4, 0), ('Q4', -2, 0)}, set(eqs)
    j2 = s.Symbol('j2')
    c42 = s.together(eqs[('C42', 0, 0)]).as_numer_denom()[0]
    sol = s.solve(c42, j2)
    assert len(sol) == 1
    j2e = s.factor(sol[0])
    print('F_q =', s.factor(Fq))
    print('j2 on Sigma =', j2e)
    b2C = s.factor(CSV.expr(f, f.sub['b2C'], 1).subs(j2, j2e))
    ppe = s.factor(CSV.expr(f, f.sub['pp'], 1).subs(j2, j2e))
    print('pair V = b2C =', b2C)
    print('pp =', ppe)
    lam = lambda e: s.lambdify((A, v, W), e, 'numpy')
    return Fq, lam(j2e), lam(b2C), lam(ppe)


def yroots(Fq_coef, Av, vv):
    c2, c1, c0 = Fq_coef(Av, vv)
    disc = c1*c1 - 4*c2*c0
    out = []
    if disc >= 0 and c2 != 0:
        for sgn in (+1, -1):
            r = (-c1 + sgn*np.sqrt(disc))/(2*c2)
            if r > 0: out.append((sgn, r))
    return out


def main():
    Fq, j2f, bf, ppf = setup()
    P = s.Poly(Fq, y)
    Fq_coef = s.lambdify((A, v), P.all_coeffs(), 'numpy')
    Agrid = np.concatenate([np.linspace(1.02, 3.0, 100), np.linspace(3.05, 8.0, 60)])
    vgrid = np.linspace(-3.0, 3.0, 241)
    pts = []
    for Av in Agrid:
        for vv in vgrid:
            for sgn, yy in yroots(Fq_coef, Av, vv):
                pts.append((Av, vv, yy, sgn))
    pts = np.array(pts)
    print('grid points on Sigma:', len(pts))
    Wv = np.sqrt(pts[:, 2])
    z, cs, nY = frames(pts[:, 0], pts[:, 1], Wv, steps=6000)
    ang = np.arccos(np.clip(cs, -1, 1))/np.pi
    j2v, bv, ppv = j2f(pts[:, 0], pts[:, 1], Wv), bf(pts[:, 0], pts[:, 1], Wv), ppf(pts[:, 0], pts[:, 1], Wv)
    np.save('scratch/M278_sigma_grid.npy', np.column_stack([pts, Wv, z, ang, j2v, bv, ppv])) if False else None
    # sign changes of z between v-neighbours on the same sheet at fixed A
    key = {}
    for i, (Av, vv, yy, sgn) in enumerate(pts):
        key[(round(Av, 9), round(vv, 9), int(sgn))] = i
    meets = []
    dv = vgrid[1] - vgrid[0]
    for (Av, vv, sgn), i in key.items():
        j = key.get((Av, round(vv + dv, 9), sgn))
        if j is None: continue
        if np.sign(z[i])*np.sign(z[j]) < 0 and abs(Wv[i] - Wv[j]) < 0.3*max(Wv[i], Wv[j]):
            t = z[i]/(z[i] - z[j])
            meets.append((Av, vv + t*dv, Wv[i] + t*(Wv[j] - Wv[i]), ang[i] + t*(ang[j] - ang[i]),
                          j2v[i] + t*(j2v[j] - j2v[i]), bv[i] + t*(bv[j] - bv[i]), ppv[i] + t*(ppv[j] - ppv[i]), sgn))
    meets = np.array(sorted(meets))
    print('grid cells where z changes sign (meeting curve z = 0 on Sigma):', len(meets))
    print('   columns: A, v, W, angle/pi, j2, V, pp, sheet')
    for row in meets[::max(1, len(meets)//60)]:
        print('   ' + ' '.join(f"{t:+.5f}" for t in row))
    if len(meets):
        print('meeting angle / pi ranges over [%.4f, %.4f] on the sampled meeting curve' % (meets[:, 3].min(), meets[:, 3].max()))
    json.dump(meets.tolist(), open('swarm/M278/review/rerun/sigma_meets.json', 'w'))


if __name__ == '__main__':
    main()
