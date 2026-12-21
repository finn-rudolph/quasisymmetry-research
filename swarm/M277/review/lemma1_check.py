"""Referee of M277: Lemma 1 of classification.md and the conic identities, by sympy (independent of the lane's code).

Lemma 1: with M = [[1/k, 0], [k sigma, k]], J = [[0, -1], [1, 0]], M_B = Rot(theta) M, theta' = tau,
  M_B' M_B^{-1} + n M_B J M_B^{-1} = I2 J + Rot(theta) [[-p, -Y], [-Y, p]] Rot(-theta)
using only Riccati: sigma' = -n sigma^2 - n (1 - K^-2) - 2 Y / K  (x = -n sigma, Y = tau - I2 + n/K, p = k'/k + x).
Conics: K = A + e cos(2 om l), sigma = k'/(om k), tau = J - om/K, I2 = J + (n - om) A:
  Riccati for every n; p = (1 - n/om) k'/k; Y = (om - n)(A - 1/K); G = p^2 + Y^2 = (om - n)^2 (A^2 - 1);
  K (1 + sigma^2) + 1/K = 2 A.
"""
import sympy as sp

l, n, I2 = sp.symbols('l n I2', real=True)
k = sp.Function('k')(l)
sig = sp.Function('sigma')(l)
th = sp.Function('theta')(l)
tau = sp.Function('tau')(l)
K = k ** 2
Y = tau - I2 + n / K
x = -n * sig
p = sp.diff(k, l) / k + x
ric = -n * sig ** 2 - n * (1 - 1 / K ** 2) - 2 * Y / K          # sigma'
Jm = sp.Matrix([[0, -1], [1, 0]])
Rot = lambda a: sp.Matrix([[sp.cos(a), -sp.sin(a)], [sp.sin(a), sp.cos(a)]])
M = sp.Matrix([[1 / k, 0], [k * sig, k]])
MB = Rot(th) * M
lhs = sp.diff(MB, l) * MB.inv() + n * MB * Jm * MB.inv()
rhs = I2 * Jm + Rot(th) * sp.Matrix([[-p, -Y], [-Y, p]]) * Rot(-th)
diff = (lhs - rhs).subs({sp.Derivative(sig, l): ric, sp.Derivative(th, l): tau})
print('Lemma 1 holds:', all(sp.simplify(e) == 0 for e in diff))

A, e, om, Jc = sp.symbols('A e omega J', positive=True)
Kc = A + e * sp.cos(2 * om * l)
kc = sp.sqrt(Kc)
sc = sp.diff(kc, l) / (om * kc)
tc = Jc - om / Kc
I2c = Jc + (n - om) * A
Yc = tc - I2c + n / Kc
pc = sp.diff(kc, l) / kc - n * sc
esub = {e: sp.sqrt(A ** 2 - 1)}
r1 = sp.diff(sc, l) - (-n * sc ** 2 - n * (1 - 1 / Kc ** 2) - 2 * Yc / Kc)
print('conic Riccati (all n):', sp.simplify(r1.subs(esub)) == 0)
print('p = (1 - n/om) k\'/k:', sp.simplify(pc - (1 - n / om) * sp.diff(kc, l) / kc) == 0)
print('Y = (om - n)(A - 1/K):', sp.simplify(Yc - (om - n) * (A - 1 / Kc)) == 0)
print('G = (om - n)^2 (A^2 - 1):', sp.simplify((pc ** 2 + Yc ** 2 - (om - n) ** 2 * (A ** 2 - 1)).subs(esub)) == 0)
print('K (1 + sigma^2) + 1/K = 2A:', sp.simplify((Kc * (1 + sc ** 2) + 1 / Kc - 2 * A).subs(esub)) == 0)
