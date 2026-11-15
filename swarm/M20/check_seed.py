"""Exact checks on a symmetric seed: chi = z + (x^2-y^2)/2, u = e_z (translation), psi = x y, t = asinh(f/psi)/2.
   (A) normal form I: p = 2 psi cosh 2t, mu = -tanh(2t)/(2 psi), F = 1 + 2 psi cosh 2t gives Ricci = 0;
   (B) frame relations in Cartesian coordinates (x, y > 0);
   (C) flow form: Y(psi,t,chi) = (x, y, z) satisfies Y_t x Y_psi = Y_t + F Y_chi, det(Y_psi, Y_chi, Y_t) = 1."""
import sympy as sp, pickle
from dp import *
d = pickle.load(open('swarm/M20/runs/nf_eqs.pkl', 'rb'))
Ric = d['Ric']
pfun = 2*psi*sp.cosh(2*t); mfun = -sp.tanh(2*t)/(2*psi); Ffun = 1 + 2*psi*sp.cosh(2*t)
ok = True
for i in range(3):
    for j in range(i, 3):
        v = sp.simplify(fromjet(Ric[i, j], pfun, mfun, Ffun).doit().rewrite(sp.exp))
        ok &= (v == 0)
print('(A) all six Ricci components vanish:', ok)
x, y = sp.symbols('x y', positive=True); z = sp.Symbol('z', real=True)
r2 = x**2 + y**2
f = (x**2 - y**2)/2; Chi = z + f; Psi = x*y
T = sp.asinh(f/Psi)/2
def cl(e):   # sqrt((x^2+y^2)^2) -> x^2+y^2
    e = sp.simplify(e)
    e = e.replace(lambda q: q.is_Pow and q.exp == sp.Rational(1, 2), lambda q: sp.sqrt(sp.factor(q.base)))
    e = e.replace(lambda q: q.is_Pow and q.exp == -sp.Rational(1, 2), lambda q: 1/sp.sqrt(sp.factor(q.base)))
    return sp.simplify(sp.powdenest(e, force=True))
grad = lambda h: sp.Matrix([sp.diff(h, v) for v in (x, y, z)])
B = grad(Chi); u = sp.Matrix([0, 0, 1])
sub = {psi: Psi, t: T}
checks = {
 'grad psi - u x B': list((grad(Psi) - u.cross(B)).applyfunc(cl)),
 'B.grad t - 1': cl(B.dot(grad(T)) - 1),
 'u.grad t': cl(u.dot(grad(T))),
 'det(grad psi, grad chi, grad t) - 1': cl(sp.Matrix.hstack(grad(Psi), grad(Chi), grad(T)).det() - 1),
 'p - |grad psi|^2': cl(grad(Psi).dot(grad(Psi)) - pfun.subs(sub)),
 'mu p - grad psi.grad t': cl(grad(Psi).dot(grad(T)) - (mfun*pfun).subs(sub)),
 'F - |B|^2': cl(B.dot(B) - Ffun.subs(sub)),
 'g^tt - |grad t|^2': cl(grad(T).dot(grad(T)) - (mfun**2*pfun + 1/Ffun + 1/(Ffun*pfun)).subs(sub)),
 'grad chi.grad t - 1': cl(grad(Chi).dot(grad(T)) - 1),
 'grad chi.grad psi': cl(grad(Chi).dot(grad(Psi))),
}
print('(B)')
for k, v in checks.items():
    print('   ', k, ':', v)
# (C) flow form: x = sqrt(psi) e^t, y = sqrt(psi) e^-t (x y = psi, (x^2-y^2)/2 = psi sinh 2t = f), z = chi - f
ps_, tt_ = sp.symbols('psi t', positive=True); ch_ = sp.Symbol('chi', real=True)
Yv = sp.Matrix([sp.sqrt(ps_)*sp.exp(tt_), sp.sqrt(ps_)*sp.exp(-tt_), ch_ - ps_*sp.sinh(2*tt_)])
Yt, Yp, Yx = Yv.diff(tt_), Yv.diff(ps_), Yv.diff(ch_)
Fq = 1 + 2*ps_*sp.cosh(2*tt_)
res = (Yt.cross(Yp) - Yt - Fq*Yx)
print('(C) flow form Y_t x Y_psi - Y_t - F Y_chi =', [sp.simplify(e.rewrite(sp.exp)) for e in res],
      '; det(Y_psi, Y_chi, Y_t) - 1 =', sp.simplify((sp.Matrix.hstack(Yp, Yx, Yt).det() - 1).rewrite(sp.exp)))
