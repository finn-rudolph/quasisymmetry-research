"""M44 corner in the variables g = 1/f = B0^(-1/2) (flux-tube radius on the axis) and y = v2/f = g v2.

Order 3 is the polynomial flow X on (g, g1, g2, y):
    g' = g1, g1' = g2, g2' = G3 := (-2 g2 y - g1^3 + 2 P1 g^4 g1 + 2 mu g1)/g^2,
    y' = Y1 := g g2/2 + 3 g1^2/2 + P1 g^4/4 - kappa,
with kappa = a1/8 + 3 c1/16, mu = (2 a1 + 2 kappa)/3  (a1 = sqrt2 A1, c1 = sqrt2 C1).
Order 5: y4 := g^3 v4, y4' = g^3 src (C5), g2 y4 = g^6 c0 (E4); consistency
    Rt := g2 X(g^6 c0) - G3 g^6 c0 - g2^2 g^3 src = 0    on the state space,
affine in the order-5 constants (a2, c2, P2).  This script derives Rt and checks (I), (II) against ord3.pkl.
Writes gy.pkl: Rt (expanded polynomial after clearing powers of g), G3, Y1."""
import sympy as sp, pickle, time
t0 = time.time()
d3 = pickle.load(open('ord3.pkl', 'rb')); d5 = pickle.load(open('ord5_raw.pkl', 'rb'))
names = {}


def sym(n):
    if n not in names:
        names[n] = sp.Symbol(n)
    return names[n]


def load(s):
    e = sp.sympify(s)
    return e.xreplace({x: sym(str(x)) for x in e.free_symbols})


Phi, V2, v21 = load(d3['Phi']), load(d3['V2']), load(d3['v21'])
v41, c1e, c0e = load(d5['v41']), load(d5['c1']), load(d5['c0'])
s2 = sp.sqrt(2)
a1, c1, a2, c2, P1, P2 = [sym(n) for n in ('a1', 'c1', 'a2', 'c2', 'P1', 'P2')]
rat = {sym('A1'): a1 / s2, sym('C1'): c1 / s2, sym('A2'): a2 / s2, sym('C2'): c2 / s2}
g, g1, g2, y, mu, kap = sp.symbols('g g1 g2 y mu kappa')
G3 = (-2 * g2 * y - g1 ** 3 + 2 * P1 * g ** 4 * g1 + 2 * mu * g1) / g ** 2
Y1 = g * g2 / 2 + sp.Rational(3, 2) * g1 ** 2 + P1 * g ** 4 / 4 - kap


def X(h):
    return sp.cancel(sp.diff(h, g) * g1 + sp.diff(h, g1) * g2 + sp.diff(h, g2) * G3 + sp.diff(h, y) * Y1)


# jets of f = 1/g and v2 = y/g along the flow
fj = [1 / g]
for k in range(1, 6):
    fj.append(X(fj[-1]))
vj = [y / g]
for k in range(1, 5):
    vj.append(X(vj[-1]))
fs = [sym('f')] + [sym(f'f_{k}') for k in range(1, 6)]
vs = [sym('v2')] + [sym(f'v2_{k}') for k in range(1, 5)]
sub = dict(zip(fs, fj)); sub.update(dict(zip(vs, vj)))
kap_e = a1 / 8 + sp.Rational(3, 16) * c1
mu_e = (2 * a1 + 2 * kap_e) / 3
sol = sp.solve([kap - kap_e, mu - mu_e], [a1, c1], dict=True)[0]
print('a1 =', sol[a1], ' c1 =', sol[c1])
# check order 3: v2' = v21(v2) and E2 hold identically along the flow
chk = sp.cancel((vj[1] - v21.xreplace(rat).subs(sym('v2'), vs[0]).subs(sub)).subs(sol))
print('check (I)  [C3 along the flow]:', chk)
chk2 = sp.cancel((V2.xreplace(rat).subs(sub) - y / g).subs(sol))
print('check (II) [v2 = V2 along the flow]:', chk2)
chk3 = sp.cancel((fj[4] - Phi.xreplace(rat).subs(sub)).subs(sol))
print('check f\'\'\'\' = Phi along the flow:', chk3)
v4 = sym('v4')
src = sp.expand(v41 - 3 * fs[1] / fs[0] * v4)
c1r = sp.cancel(c1e.xreplace(rat).subs(sub))
print('c1 in (g,y):', c1r)
c0r = sp.cancel(c0e.xreplace(rat).subs(sub).subs(sol))
srcr = sp.cancel(src.xreplace(rat).subs(sub).subs(sol))
print('c0, src reduced', round(time.time() - t0, 1), 's')
h = sp.cancel(g ** 6 * c0r)
Rt = sp.cancel(g2 * X(h) - G3 * h - g2 ** 2 * g ** 3 * srcr)
n, dnm = sp.fraction(sp.together(Rt))
n = sp.expand(n)
print('Rt: denominator', sp.factor(dnm), '; numerator terms', len(sp.Add.make_args(n)), 'time', round(time.time() - t0, 1))
fl = sp.factor_list(n)
print('numerator content', fl[0], 'factors:', [(len(sp.Add.make_args(sp.expand(fa))), m) for fa, m in fl[1]])
big = max(fl[1], key=lambda t: len(sp.Add.make_args(sp.expand(t[0]))))[0]
big = sp.expand(big)
print('main factor: degrees', {str(v): sp.degree(big, v) for v in (g, g1, g2, y, P1, mu, kap, a2, c2, P2)})
for cst in (a2, c2, P2):
    print(' coefficient of', cst, ':', sp.factor(big.coeff(cst, 1)))
pickle.dump(dict(Rt=sp.srepr(big), G3=sp.srepr(G3), Y1=sp.srepr(Y1)), open('gy.pkl', 'wb'))
R0 = sp.expand(big.subs({a2: 0, c2: 0, P2: 0}))
print('R0 =', sp.collect(R0, [P1, mu, kap]))
