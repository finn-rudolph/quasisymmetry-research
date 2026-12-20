"""M278. The open case of (K): a logarithmic place with divergent spin (T ~ t k) and ratio r = -1, third harmonic
dominant, shear j2 = H n.  On a solution N = (a1 - 3 a3)/5 and D N = n A (X158 theorem.md (2)); A' = A on the arc.
The dominant exponential of N has exact logarithmic derivative -3 J n, so it cancels in A' + 3 J N, and what remains
is O(k) = k^4 O(z^3).  Hence the particular series must satisfy (A' + 3 J N)_1 = 0 at order one (and at order two).
This script computes the order-one coefficient with X158's own machinery (logarithmic.py), H symbolic.
"""
import sys
sys.path.insert(0, "swarm/X158"); sys.path.insert(0, "swarm/X151")
import sympy as sy
import logarithmic as L
from pole7 import coeff, J, n, t, r, b20, b02, c30, c03, c21, B, fac, rat
R, X, V, U, P, pp, d, c12 = L.R, L.X, L.V, L.U, L.P, L.pp, L.d, L.c12
H, g = sy.symbols('H g')

a, F = L.rows()
val = L.leading(a, F)
r0 = sy.Integer(-1)
b2 = b20 + J*B + r0 + rat(1, 2) + t*t*(1 + 4*r0)
c3 = fac(val.subs({r: r0}))
print('c30 =', c3)
env = dict(nu=n, ni=1/n, k=1, ki=1, x=J*n, j2=H*n, b11=B, b02=b2, c30=c3, pp=2 - 4*b20 + 2*b2 - d)
var = dict(x=J*n*X)
for name, w, h, dh in [('P', 0, J*n*(1 + r0), J*n*V), ('T', 1, t, t*U)]:
    for i in range(9):
        env[name + str(i)] = h
        var[name + str(i)] = dh
        h, dh = J*n*r0*w*h, J*n*(r0*(w - R)*dh + w*(V - X)*h)
out = {}
for j, (f, k) in F.items():
    y, dy = L.pair(a, f, env, var)
    low, _ = L.pair(a, k, env, {})
    print('   leading', j, '=', fac(y), flush=True)
    out[j] = fac(dy.subs({X: 2, R: 1}).subs({V: P, U: P}) + low*n/t)
for j, v in [('Q', d), ('M', b20)]:
    z = out[j]
    w = fac(z.diff(v))
    assert not w.has(v) and w != 0
    print('   pivot', j, v, w, flush=True)
    sol = fac(v - z/w)
    out = {i: fac(f.subs(v, sol)) for i, f in out.items()}
    assert out[j] == 0
print('order one C =', out['C'])
Hsol = sy.solve(out['C'], H)
assert len(Hsol) == 1
print('C_1 = 0  <=>  H =', fac(Hsol[0]), '  i.e. 4H =', sy.factor((4*Hsol[0]).subs(t, sy.sqrt(g))))
N1 = fac(out['N'].subs(H, Hsol[0]))
A1 = fac(out['A'].subs(H, Hsol[0]))
print('with C_1 = 0:  N_1 =', N1)
print('               A\'_1 =', A1)
comb = fac(sy.expand(A1 + 3*J*N1))
print('               (A\' + 3 J N)_1 =', comb)
print('   free symbols:', sorted(map(str, comb.free_symbols)))
cg = sy.factor(sy.expand(comb).subs(t, sy.sqrt(g)))
print('   in g = t^2:', cg)
