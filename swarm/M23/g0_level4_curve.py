"""Real solutions of the two fourth-order constraints F4 = D4 = 0 on the class G = 0 (parameters nu, A > 1, I2)."""
import sympy as sp, pickle, numpy as np
d = pickle.load(open('swarm/M23/runs/g0_level4_constraints.pkl', 'rb'))
nu, A, I2 = sp.symbols('nu A I2')
F4 = [f for f in sp.factor_list(sp.sympify(d['pure'][0]))[1] if f[0].has(A)][0][0]
D4 = [f for f in sp.factor_list(sp.sympify(d['det']))[1] if f[0].has(I2)][0][0]
print('F4 =', F4); print('D4 =', D4)
res = sp.factor(sp.resultant(F4, D4, nu))
print('resultant in nu, factored:'); print(res)
fl = sp.factor_list(res)
for f, m in fl[1]:
    print('  factor degree (A, I2):', sp.degree(f, A), sp.degree(f, I2), 'mult', m, 'terms', len(sp.Add.make_args(sp.expand(f))))
pickle.dump({'F4': str(F4), 'D4': str(D4), 'res': str(res)}, open('swarm/M23/runs/g0_level4_curve.pkl', 'wb'))
# numerical scan: for A in a grid, real roots I2 of each factor, then common real root nu
f4 = sp.lambdify((nu, A, I2), F4); d4 = sp.lambdify((nu, A, I2), D4)
found = []
for Av in [1.05, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0]:
    for f, m in fl[1]:
        if not f.has(I2): continue
        p = sp.Poly(f.subs(A, sp.nsimplify(Av)), I2)
        for rt in p.nroots(n=30, maxsteps=200):
            if abs(sp.im(rt)) < 1e-20:
                i2 = float(sp.re(rt))
                # common real root in nu
                pF = sp.Poly(F4.subs({A: sp.nsimplify(Av), I2: sp.Float(sp.re(rt), 30)}), nu)
                for rn in pF.nroots(n=30):
                    if abs(sp.im(rn)) < 1e-20:
                        nv = float(sp.re(rn))
                        val = d4(nv, Av, i2)
                        scale = max(1.0, abs(nv)) ** 3 * max(1.0, abs(i2)) ** 6 * Av ** 5
                        if abs(val) < 1e-8 * scale and abs(nv) > 1e-9:
                            found.append((Av, i2, nv))
for t in found:
    print('A=%.3f I2=%.10f nu=%.10f  F4=%.1e D4=%.1e' % (t[0], t[1], t[2], f4(t[2], t[0], t[1]), d4(t[2], t[0], t[1])))
print('real solutions found:', len(found))
