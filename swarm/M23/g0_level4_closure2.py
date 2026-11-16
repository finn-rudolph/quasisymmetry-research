"""All real points of the fourth-order locus F4 = D4 = 0 on a grid of A (resultant roots), with the closure data
(dist of the two 2-fold axes, angle/pi).  nu > 0 only (the locus is symmetric under (I2, nu) -> -(I2, nu))."""
import sympy as sp, numpy as np, pickle, sys
from g0_level4_closure import lines
cr = pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl', 'rb'))
nu, A, I2 = sp.symbols('nu A I2')
F4s, D4s = sp.sympify(cr['F4']), sp.sympify(cr['D4'])
res = [f for f, m in sp.factor_list(sp.sympify(cr['res']))[1] if sp.degree(f, I2) > 1][0]
F4 = sp.lambdify((nu, A, I2), F4s); D4 = sp.lambdify((nu, A, I2), D4s)
As = [float(a) for a in sys.argv[1:]] or [1.02, 1.05, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5, 1.7, 2.0, 2.5, 3.0, 4.0, 5.0, 7.0, 10.0, 15.0]
print('   A        I2          nu         dist     angle/pi   nuL/2pi-per-halfperiod')
for Av in As:
    Ar = sp.nsimplify(Av)
    p = sp.Poly(res.subs(A, Ar), I2)
    rows = []
    for rt in p.nroots(n=25, maxsteps=300):
        if abs(sp.im(rt)) > 1e-18: continue
        i2 = sp.re(rt)
        pF = sp.Poly(F4s.subs({A: Ar, I2: i2}), nu)
        for rn in pF.nroots(n=25):
            if abs(sp.im(rn)) > 1e-18: continue
            nv = float(sp.re(rn)); i2f = float(i2)
            if nv <= 1e-6: continue
            scale = max(1.0, nv) ** 3 * max(1.0, abs(i2f)) ** 6 * Av ** 5
            if abs(D4(nv, Av, i2f)) < 1e-7 * scale:
                d, ang = lines(Av, i2f, nv)
                rows.append((Av, i2f, nv, d, ang / np.pi))
    for row in sorted(rows, key=lambda t: t[2]):
        print('%7.3f  %+.8f  %.8f  %+.6f  %.6f' % row, flush=True)
    if not rows:
        print('%7.3f  (no real solution with nu > 0)' % Av, flush=True)
