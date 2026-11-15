"""Check the normal form on an exact symmetric seed: chi = z + (x^2-y^2)/2, u = e_z (translation), psi = x y,
   t = asinh(f/psi)/2:  p = 2 psi cosh 2t, mu = -tanh(2t)/(2 psi), F = 1 + 2 psi cosh 2t.
   Also direct Cartesian verification of the frame relations."""
import sympy as sp, pickle
from dp import *
d = pickle.load(open('swarm/M20/runs/nf_eqs.pkl', 'rb'))
Ric = d['Ric']
pfun = 2*psi*sp.cosh(2*t); mfun = -sp.tanh(2*t)/(2*psi); Ffun = 1 + 2*psi*sp.cosh(2*t)
ok = True
for i in range(3):
    for j in range(i, 3):
        v = sp.simplify(fromjet(Ric[i, j], pfun, mfun, Ffun).doit().rewrite(sp.exp))
        print('Ric', i, j, '->', v); ok &= (v == 0)
# Cartesian check of p, mu, F and of the inverse metric
x, y = sp.symbols('x y', positive=True); z = sp.Symbol('z', real=True)
f = (x**2 - y**2)/2; Chi = z + f; Psi = x*y
T = sp.asinh(f/Psi)/2
grad = lambda h: sp.Matrix([sp.diff(h, v) for v in (x, y, z)])
B = grad(Chi); u = sp.Matrix([0, 0, 1])
Fc = B.dot(B)
checks = {
 'grad psi - u x B': (grad(Psi) - u.cross(B)).applyfunc(sp.simplify),
 'B.grad t - 1': sp.simplify(B.dot(grad(T)) - 1),
 'u.grad t': sp.simplify(u.dot(grad(T))),
 'det(grad psi, grad chi, grad t) - 1': sp.simplify(sp.Matrix.hstack(grad(Psi), grad(Chi), grad(T)).det() - 1),
 'p - |grad psi|^2': sp.simplify(grad(Psi).dot(grad(Psi)) - pfun.subs({psi: Psi, t: T})),
 'mu p - grad psi.grad t': sp.simplify(grad(Psi).dot(grad(T)) - (mfun*pfun).subs({psi: Psi, t: T})),
 'F': sp.simplify(Fc - Ffun.subs({psi: Psi, t: T})),
 'g^tt': sp.simplify(grad(T).dot(grad(T)) - (mfun**2*pfun + 1/Ffun + 1/(Ffun*pfun)).subs({psi: Psi, t: T})),
 'g^chi t - 1': sp.simplify(grad(Chi).dot(grad(T)) - 1),
 'g^chi psi': sp.simplify(grad(Chi).dot(grad(Psi))),
}
for k, v in checks.items():
    print(k, ':', v)
print('ALL RICCI ZERO' if ok else 'RICCI NONZERO')
