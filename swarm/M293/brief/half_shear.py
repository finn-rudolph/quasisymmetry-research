"""M293 first test. X151's exclusion of the fractional exponent 3/2 at a ratio -1 divergent-spin place
(spin.md, 'Return to r=-1'; spin_half.py), redone with shear H=j2/n != 0 and a third harmonic in N.

With a third harmonic, N's order-one equation is no longer 0=(2g+1)(2Pg-P-g+1): N_1 is the pair amplitude.
C at order one still gives 4H=(2g+1)(2Pg-P-g+1). At g=-1/4 this is H=5/32-3P/16; P is kept free.
The pair term of N is c*u^s with D log u^s=-3Jn exactly (X158 theorem.md (2)), so in the chart
D=-Jn(V-X) z d/dz:  z^4 N_pair ~ c z (1 - 3 delta_1 z - 2 delta_{3/2} z^{3/2} + ...),  delta=V-X+1.
Conditions at order 5/2 (linear in the 3/2 variation):  M_{5/2}=0  and  N_{5/2} + 2 delta_{3/2} N_1 = 0.
"""
import sys
sys.path.insert(0, "swarm/X151")
from spin_series import *
import sympy as sy

a = Spin(0, 3, None, depth=3)
a.norm()
a.delta = fmpq(1, 2)
a.rows = {k: {(key, 2*d): f for (key, d), f in h.items()} for k, h in a.rows.items()}
g = a.g
W, P = g['W'], g['P']
G = -fmpq(1, 4)
d = (G + fmpq(1, 2))*P - (19*G + 1)/2
b = -(162*P*G**2 + 111*P*G + 3*P + 72*W*G + 72*W - 59*G**2 - 70*G - 35)/72
Hv = (2*G + 1)*(2*P*G - P - G + 1)/4
a.replace(dict(g=a.one*G, gi=a.one/G, H=Hv, d=a.one*d, b20=b))
a.gs = a.one*G
a.gi = a.one/G
def zer():
    a.X.append(a.zero); a.V.append(a.zero); a.U.append(a.zero)
zer()
a.X.append(a.one*2); a.V.append(P); a.U.append(P)
f = a.evaluate(2); f.pop('Ric')
print('order one, nonzero rows:', {k: a.show(v) for k, v in f.items() if v}, flush=True)
assert all(not v for k, v in f.items() if k != 'C43'), 'only N may be nonzero at order one'
N1 = f['C43']
a.extend(); a.X[-1] = a.zero
y = a.evaluate(3); y.pop('Ric')
for k in ['M', 'C', 'C43']:
    for j in ['V', 'U']:
        if y[k].derivative(a.idx[j]):
            y = a.solve(y, k, j)
assert not any(y.values())
a.V[-1] = a.V[-1].subs(dict(V=1, U=1))
a.U[-1] = a.U[-1].subs(dict(V=1, U=1))
d32 = a.red(a.V[3] - a.X[3])
print('variation at 3/2: V', a.show(a.V[3]), 'U', a.show(a.U[3]), 'X', a.show(a.X[3]), flush=True)
zer()
a.extend()
y = a.evaluate(5)
y['Ric'] = a.su(-(a.V[5-i]-a.X[5-i])*a.X[i]*i/2 - a.X[i]*a.X[5-i] for i in range(6)) + 2*a.U[3]
for k, j in [('Ric', 'X'), ('Q', 'U'), ('C', 'V')]:
    y = a.solve(y, k, j)
M52 = y['M']
N52 = a.red(y['C43'] + 2*d32*N1)
print('H(P) =', Hv, flush=True)
print('N_1 =', a.show(N1), flush=True)
print('M_{5/2} =', a.show(M52), flush=True)
print('N_{5/2} without pair =', a.show(y['C43']), flush=True)
print('N_{5/2} + 2 delta_{3/2} N_1 =', a.show(N52), flush=True)
Ws, Ps, nu = sy.symbols('W P nu')
m = sy.factor(sy.nsimplify(a.sy(M52)))
q = sy.factor(sy.nsimplify(a.sy(N52)))
print('M factored:', m, flush=True)
print('N factored:', q, flush=True)
sol = sy.solve([sy.numer(sy.together(m)), sy.numer(sy.together(q))], [Ws, Ps], dict=True)
print('solutions (W,P):', sol, flush=True)
for s in sol:
    print('  H =', sy.nsimplify(sy.Rational(5, 32) - sy.Rational(3, 16)*s[Ps]), flush=True)
