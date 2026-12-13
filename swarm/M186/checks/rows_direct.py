"""M186 check 2: the first-level rows (X155 (12)) with the line.md sources, directly from
    (L_v g)(B_*, .) = -h dpsi - sigma B_*^flat,   div v = -sigma
in cylindrical coordinates.  Generic axisymmetric reference (random quartic psi, quadratic A(psi)), exact
rational arithmetic at a point where |grad psi| = 5.  No import from X155/M181.

Method.  For random polynomial (a,d,u,h,sigma) the four equations have residuals E_1..E_4 at the point.
Each claimed row residual must be a fixed linear combination of E_1..E_4: the combination is fitted on
4 samples and tested on 6 further samples (exact).  Also: g = -q-t, T l = q l, [X,T] = l k T,
[X,P] = l k P + m D, and the commuted sigma transport (6) of line.md with a generic C.
"""
import sympy as sp, random
random.seed(186)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
R_, Z_, Dn = sp.symbols('rho Z D')
r0, z0 = sp.Rational(7, 5), sp.Rational(-2, 3)
dr, dz = R_ - r0, Z_ - z0
rc = lambda: sp.Rational(random.randint(-9, 9), random.randint(2, 7))
def rpoly(deg=4, lo=0):
    return sum(rc()*dr**i*dz**(n - i) for n in range(lo, deg + 1) for i in range(n + 1))
psi = 3*dr + 4*dz + rpoly(4, 2)
A = sp.Rational(5, 4) + rc()*psi + rc()*psi**2
pr, pz = sp.diff(psi, R_), sp.diff(psi, Z_)
G = sp.sqrt(pr**2 + pz**2)
b = G/R_; ell = 1/G
Tv = (pz/G, -pr/G); Nv = (pr/G, pz/G)
T = lambda F: Tv[0]*sp.diff(F, R_) + Tv[1]*sp.diff(F, Z_)
N = lambda F: Nv[0]*sp.diff(F, R_) + Nv[1]*sp.diff(F, Z_)
X = lambda F: ell*N(F)
L = A/b; om = L/R_**2; eta = L*om
P = lambda F: T(F) + om*Dn*F
def at(F):
    return sp.nsimplify(sp.expand(sp.sympify(F).subs({R_: r0, Z_: z0})), rational=True)
k = sum(T(Tv[i])*Nv[i] for i in range(2)); q = sum(N(Tv[i])*Nv[i] for i in range(2))
t = T(sp.log(R_)); z = N(sp.log(R_)); g = T(sp.log(b))
say("g + q + t =", at(g + q + t), "| T l - q l =", at(T(ell) - q*ell))
tf = rpoly(5)
say("[X,T]F - l k T F =", at(X(T(tf)) - T(X(tf)) - ell*k*T(tf)))
m = X(om) - ell*k*om
say("[X,P]F - l k P F - m D F =", sp.expand(at(X(P(tf)) - P(X(tf)) - ell*k*P(tf) - m*Dn*tf)))

c = -ell; f = c*(1 + eta); delta = c*R_; B0 = -1/R_**2
alpha = -eta*t; beta = k - eta*z; chi = (eta*t - g)/b; Q = -(1 + eta)/2
p_row = (-2*om*t, -2*om*z, 2*eta*t)
j_row = (-ell*k, ell*q, X(L) + ell*k*L)
js_row = (-ell*(q + t + eta*t), -ell*(1 + eta)*z, ell*(q + t + eta*t)*L)
gdiag = [1, R_**2, 1]; co = [R_, None, Z_]
def dco(F, i):
    return Dn*F if i == 1 else sp.diff(F, co[i])
Bs = [b*Tv[0], A/R_**2, b*Tv[1]]
Bflat = [Bs[i]*gdiag[i] for i in range(3)]
dpsi = [pr, 0, pz]
def sample():
    a, d, u, h, sg = [rpoly(2) for _ in range(5)]
    v = [a*Tv[0] + d*Nv[0], u, a*Tv[1] + d*Nv[1]]
    def Lie(i, j_):
        val = (v[0]*sp.diff(gdiag[i], R_) if i == j_ else 0)
        return val + gdiag[j_]*dco(v[j_], i) + gdiag[i]*dco(v[i], j_)
    E = [sum(Bs[i]*Lie(i, j_) for i in range(3)) + h*dpsi[j_] + sg*Bflat[j_] for j_ in range(3)]
    E.append(sum(dco(R_*v[i], i) for i in range(3))/R_ + sg)
    y = a + L*u; e = P(d); Y = (y, d, u)
    rows = [P(y) - (alpha*y + beta*d + A*chi*u + Q*sg),
            P(u) - (B0*Dn*y + sum(p_row[i]*Y[i] for i in range(3)) - om*sg),
            X(y) - (c*e + delta*h + sum(j_row[i]*Y[i] for i in range(3))),
            X(d) - (f*Dn*u + sum(js_row[i]*Y[i] for i in range(3)) + f*sg/2)]
    return [sp.expand(at(x)) for x in E], [sp.expand(at(x)) for x in rows]
S = [sample() for _ in range(10)]
say("samples computed; equations are polynomials in D of degree", max(sp.degree(x, Dn) for s_ in S for x in s_[0] if x != 0))
lam = sp.symbols('l1:5')
names = ['Py', 'Pu', 'Xy', 'Xd']
for i, nm in enumerate(names):
    # row residual = sum lam_j E_j with lam_j independent of D and of the sample: fit on the D-coefficients
    eqs = []
    for s_ in S[:4]:
        expr = sp.expand(s_[1][i] - sum(lam[j_]*s_[0][j_] for j_ in range(4)))
        eqs += sp.Poly(expr, Dn).all_coeffs()
    sol = sp.solve(eqs, lam, dict=True)
    ok = len(sol) == 1 and all(sp.expand(s_[1][i] - sum(sol[0][lam[j_]]*s_[0][j_] for j_ in range(4))) == 0 for s_ in S[4:])
    say("row", nm, "= fixed combination of the four equations on 6 test samples:", ok, "| multipliers", sol[0] if sol else None)

# sigma transport (6): identities using only [X,P] = l k P + m D, generic C
Cf = rpoly(4); sg = rpoly(5)
Jc = X(om + Cf) - ell*k*(om + Cf)
W1 = P(sg) + Cf*Dn*sg
lhs = P(X(sg)) + Dn*(Cf*X(sg) + Jc*sg)
say("P X s + D(C X s + Jc s) - (X - l k) W, W = P s + C D s:", sp.expand(at(lhs - (X(W1) - ell*k*W1))))
lhs2 = P(X(X(sg))) + Dn*(Cf*X(X(sg)) + 2*Jc*X(sg) + (X(Jc) - ell*k*Jc)*sg)
W2 = X(W1) - ell*k*W1
rhs2 = X(W2) - ell*k*W2
say("P X^2 s + D(C X^2 s + 2 Jc X s + (X Jc - l k Jc) s) - (X - l k)^2 W:", sp.expand(at(lhs2 - rhs2)))
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
