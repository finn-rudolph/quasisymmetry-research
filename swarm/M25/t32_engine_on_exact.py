"""End-to-end check of the pointwise engine on an exact solution (zero-strain branch, nominal stage L):
chi = 2 atan2(y,x) + f(R,z) (axisymmetric, stellarator symmetric, Killing witness; t24_exact_check.py).
Its line functions at X0, normalised by the dilation to k0 = 1 and reduced mod p, are used as the slice (h0, a0, g0);
every condition produced by the engine must vanish at the solution's jets (k1, h1, k2, h2, k3, ...)."""
import sympy as sp, sys
from pjet import *
from slice import dedupe
L = int(sys.argv[1]) if len(sys.argv) > 1 else 9
p = 65521
x, y, z = sp.symbols('x y z', real=True)
d, c1, c2, c3 = sp.Rational(2), sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7)
R2 = x**2 + y**2
f = c1*z + c2*(z**3 - sp.Rational(3, 2)*R2*z) + c3*(z**5 - 5*R2*z**3 + sp.Rational(15, 8)*R2**2*z)
chi = d*sp.atan2(y, x) + f
I = sp.I
dw = lambda e: (sp.diff(e, y) - I*sp.diff(e, z))/2
on = lambda e: sp.simplify(e.subs({y: 0, z: 0}))
xr = sp.symbols('xr', positive=True)
C1 = on(sp.diff(chi, y) - I*sp.diff(chi, z)).subs(x, xr)
C3 = (on(dw(dw(dw(chi))))/3).subs(x, xr)
C1b = sp.simplify(sp.conjugate(C1))
lam = sp.simplify(sp.diff(C1, xr)/C1)
gam3 = sp.simplify(C3*C1b/C1**2)
k = sp.simplify(sp.re(lam)); h = sp.simplify(sp.im(lam))
g = sp.simplify((24*sp.im(gam3) + 6*k*h - sp.diff(h, xr))/2)
a = sp.simplify((-5*k**2 - 3*h**2 + 3*sp.diff(k, xr) - 24*sp.re(gam3))/(2*g))
X0 = sp.Rational(3, 2)
def modp(q):
    q = sp.nsimplify(q)
    return int(q.p) * pow(int(q.q), -1, p) % p
k0v = sp.nsimplify(k.subs(xr, X0))
jets = {}
for j in range(L):
    jets['k%d' % j] = modp(sp.diff(k, xr, j).subs(xr, X0) / k0v**(j + 1))
    jets['h%d' % j] = modp(sp.diff(h, xr, j).subs(xr, X0) / k0v**(j + 1))
    jets['g%d' % j] = modp(sp.diff(g, xr, j).subs(xr, X0) / k0v**(j + 2))
a0v = modp(a.subs(xr, X0))
assert jets['k0'] == 1
print('normalised slice: h0 = %d, a0 = %d, g0 = %d (mod %d)' % (jets['h0'], a0v, jets['g0'], p))
core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
E = Eng(p, L, {'k0': 1, 'h0': jets['h0'], 'a0': a0v, 'g0': jets['g0']}, core, verbose=False)
E.strain_zero = True
ok = True
for w in range(5, L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    # evaluate the conditions and the solved jets at the exact solution
    bad = 0
    for st, fpoly in E.conditions:
        vals = [jets.get(n, 0) for n in E.names]
        v = fpoly(*vals)
        if int(v) % p != 0:
            bad += 1
    solved_ok = all(int(E.val[n](*[jets.get(m, 0) for m in E.names])) % p == jets[n] for n in jets if n in E.val and n not in ('k0',))
    print('nominal stage %d: %d conditions, %d violated by the exact solution; solved jets (%s) reproduce the solution: %s'
          % (w, len(E.conditions), bad, ','.join(sorted(n for n in E.val if n in jets and not E.val[n].is_constant())), solved_ok))
    ok = ok and bad == 0 and solved_ok
print('ALL OK' if ok else 'FAILED')
