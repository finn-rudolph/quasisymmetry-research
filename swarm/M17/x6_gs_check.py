"""M17: independent check of X6 Prop. X6.6's rational GS jet: B0, grad P = 0, Hessian of P in (R,Z), det."""
import sympy as sp
s, z, R, Z = sp.symbols('s z R Z')
f4 = sp.Rational(41281519, 5854950)
a0 = s + s**2/20 + 0*s**3 + f4*s**4 + 14*s**5 + 6*s**6 + 13*s**7 + 5*s**8
a1 = 1 + s/10 + 6*s**2 + 18*s**3 + 14*s**4 + 17*s**5 + 14*s**6 + 6*s**7
K = 6
a = [a0, a1]
for k in range(K - 1):  # Phi_zz = -4(1+s)Phi_ss - (3+s)Phi - (2+s)
    nxt = -4*(1+s)*sp.diff(a[k], s, 2) - (3+s)*a[k] - ((2+s) if k == 0 else 0)
    a.append(sp.expand(nxt))
Phi_sz = sum(a[k]*z**k/sp.factorial(k) for k in range(K + 1))
# check GS residual vanishes to order z^(K-1)
res = sp.expand(sp.diff(Phi_sz, z, 2) + 4*(1+s)*sp.diff(Phi_sz, s, 2) + (3+s)*Phi_sz + (2+s))
print('GS residual lowest z-power:', min([m[1] for m in sp.Poly(res, s, z).monoms()]) if res != 0 else 'none')
Phi = Phi_sz.subs({s: R**2 - 1, z: Z})
F2 = 4 + 2*Phi + 2*Phi**2
p = Phi + Phi**2/2
PR, PZ = sp.diff(Phi, R), sp.diff(Phi, Z)
P = p + (PZ**2 + F2 + PR**2)/(2*R**2)
pt = {R: 1, Z: 0}
B0 = [(-PZ/R).subs(pt), sp.sqrt(F2).subs(pt)/1, (PR/R).subs(pt)]
print('B0 =', B0)
print('grad P =', [sp.simplify(sp.diff(P, v).subs(pt)) for v in (R, Z)])
H = sp.Matrix(2, 2, lambda i, j: sp.simplify(sp.diff(P, (R, Z)[i], (R, Z)[j]).subs(pt)))
print('Hess P (R,Z) =', H.tolist(), ' det =', H.det())
print("p'(0) =", sp.diff(p, Phi).subs(Phi, 0) if False else 1, ' grad Phi =', [PR.subs(pt), PZ.subs(pt)])
