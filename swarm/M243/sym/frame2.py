"""Second-order frame of B on the unit-strength core and the transverse derivative of
Omega = d(tr(DB)^2 + |DB|^2)(B) + 2 sum <DB DB u, DB u> (lane M243, companion 09, part (b)).

Everything is at a core point, in the Frenet frame (T, N, L) of the unit-speed core, B = T.
Vectors are coefficient lists in (T, N, L); d/dl acts with T' = kN, N' = -kT + tau L, L' = -tau N.
Inputs used (all on the core): the first-order frame of DB (M216/M230), Dbeta symmetric and
D^2 beta symmetric (beta = D_B B = grad(F/2 + p)), D^2 p = 0, D^2 zeta = 0 (zeta = <beta, B>
cubic), d(div B) = 0, d(curl B)(a) = dlam(a) B + lam DB a.
"""
import sympy as sp

l = sp.symbols('l')
lam, gam = sp.symbols('lam gamma')
k = sp.Function('k')(l)
tau = sp.Function('tau')(l)
g1 = sp.Function('g1')(l)   # dlam(N)
x = sp.diff(k, l) / k
y = tau - lam / 2


def dl(v):
    cT, cN, cL = v
    return [sp.diff(cT, l) - k * cN, sp.diff(cN, l) + k * cT - tau * cL,
            sp.diff(cL, l) + tau * cN]


def inner(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


e = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
ep = [[0, k, 0], [-k, 0, tau], [0, -tau, 0]]   # e_j'

# DB columns
Mcol = [[0, k, 0], [k, -x, lam - tau], [0, -tau, x]]


def M(v):
    return [sum(Mcol[j][i] * v[j] for j in range(3)) for i in range(3)]


# mixed second derivatives D2B(T, e_j) = d/dl(DB e_j) - DB(e_j')
D2T = [[sp.simplify(c) for c in
        [a - b for a, b in zip(dl(Mcol[j]), M(ep[j]))]] for j in range(3)]

# Dbeta e_j = D2B(e_j, T) + DB DB e_j
Dbcol = [[sp.simplify(a + b) for a, b in zip(D2T[j], M(M(e[j])))] for j in range(3)]


def Db(v):
    return [sum(Dbcol[j][i] * v[j] for j in range(3)) for i in range(3)]


print("Dbeta matrix (rows i, cols j):")
for i in range(3):
    print([sp.simplify(Dbcol[j][i]) for j in range(3)])
# symmetry check
for i in range(3):
    for j in range(3):
        assert sp.simplify(Dbcol[j][i] - Dbcol[i][j]) == 0

# D2beta(T, e_a) = d/dl(Dbeta e_a) - Dbeta(e_a')
D2bT = [[sp.expand(a - b) for a, b in zip(dl(Dbcol[j]), Db(ep[j]))] for j in range(3)]

# transverse second derivatives D2[a][b] (a, b in {1, 2})
D2 = [[None] * 3 for _ in range(3)]
for j in range(3):
    D2[0][j] = D2T[j]
    D2[j][0] = D2T[j]
BT = {}
BN = {}
for (a, b) in [(1, 1), (1, 2), (2, 2)]:
    BT[(a, b)] = sp.expand(inner(D2T[a], e[b]) + inner(M(M(e[a])), e[b]) - inner(M(e[a]), M(e[b])))
    BN[(a, b)] = sp.expand(-(inner(D2bT[a], e[b]) + inner(Db(e[a]), M(e[b])) +
                           inner(Db(e[b]), M(e[a]))) / k)
BL = {}
BL[(1, 2)] = sp.expand(-D2T[1][0] - BN[(1, 1)])
BL[(2, 2)] = sp.expand(-D2T[2][0] - BN[(1, 2)])
BL[(1, 1)] = sp.expand(BN[(1, 2)] + g1 + lam * k)
g2 = sp.expand(BL[(1, 2)] - BN[(2, 2)])   # dlam(L), from the consistency of div and curl
for (a, b) in [(1, 1), (1, 2), (2, 2)]:
    vec = [BT[(a, b)], BN[(a, b)], BL[(a, b)]]
    D2[a][b] = vec
    D2[b][a] = vec

E = x**2 + y**2 + k**2 / 4
print("k*dlam(L) - 4E' =", sp.simplify(k * g2 - 4 * sp.diff(E, l)))

for (a, b) in [(1, 1), (1, 2), (2, 2)]:
    print("D2B", a, b, [sp.simplify(c) for c in D2[a][b]])

# Phi = tr(DB^2) + |DB|^2, Phi3 = sum <DB DB u, DB u>
Phi = sp.expand(sum(inner(M(M(e[j])), e[j]) for j in range(3)) +
                sum(inner(M(e[j]), M(e[j])) for j in range(3)))
print("Phi - (4E + 3w) =", sp.simplify(Phi - 4 * E - 3 * k**2))


def D2v(a):
    return lambda v: [sum(D2[a][j][i] * v[j] for j in range(3)) for i in range(3)]


def dPhi(a):
    D = D2v(a)
    return sp.expand(sum(2 * inner(M(D(e[j])), e[j]) + 2 * inner(D(e[j]), M(e[j]))
                         for j in range(3)))


def dPhi3(a):
    D = D2v(a)
    return sp.expand(sum(inner(D(M(e[j])), M(e[j])) + inner(M(D(e[j])), M(e[j])) +
                         inner(M(M(e[j])), D(e[j])) for j in range(3)))


dPhiN, dPhiL = dPhi(1), dPhi(2)
dPhi3N, dPhi3L = dPhi3(1), dPhi3(2)
dPhiT = sp.diff(Phi, l)
dPhi3T = sp.diff(sp.expand(sum(inner(M(M(e[j])), M(e[j])) for j in range(3))), l)

OmV = sp.expand(sp.diff(k * dPhiL, l) + 2 * k * dPhi3L)
OmW = sp.expand(sp.diff(dPhiN / k, l) + 2 * dPhiT - 2 * y / k * dPhiL + 2 * dPhi3N / k)

# moments with E as a function (E' = 0 imposed afterwards)
Ef = sp.Function('Ef')(l)
r = x**2 + y**2


def S_of(Ev):
    return x * sp.diff(y, l) - y * sp.diff(x, l) + (Ev + r) * y


Sv = S_of(E)
resV = sp.simplify(OmV + 8 * sp.diff(Sv, l, 2))
print("OmV + 8 S'' =", sp.factor(resV))

Ep = sp.diff(E, l)
print("OmV + 8 S'' + 4 lam E'' =", sp.simplify(resV + 4 * lam * sp.diff(E, l, 2)))

# second row: OmW = -8 (G/w - C y)' + 16 y S'/w when E is constant
w = k**2
Gs = 2 * E**2 - lam**2 * E / 2 + w**2 / 16 - (sp.diff(x, l) - 2 * y**2)**2 - \
    (sp.diff(y, l) + 2 * x * y)**2 - lam * Sv
C = lam - gam / 2
OmWs = OmW.subs(g1, k * gam)
resW = sp.expand(OmWs + 8 * sp.diff(Gs / w - C * y, l) - 16 * y * sp.diff(Sv, l) / w)
resW = sp.simplify(resW)
print("OmW + 8(G/w - Cy)' - 16 y S'/w =", sp.factor(resW))
# try to express the residual through E', E''
a1, a2, a3 = sp.symbols('a1 a2 a3')
Epp = sp.diff(E, l, 2)
Eppp = sp.diff(E, l, 3)

# impose E' = E'' = E''' = 0 by solving for tau', tau'', tau''' (generic y != 0)
t1, t2, t3, t4 = sp.symbols('t1 t2 t3 t4')
subsd = {}
def red(expr):
    expr = expr.subs(sp.Derivative(tau, (l, 4)), t4).subs(sp.Derivative(tau, (l, 3)), t3)
    expr = expr.subs(sp.Derivative(tau, (l, 2)), t2).subs(sp.Derivative(tau, l), t1)
    return expr
e1 = red(sp.diff(E, l)); e2 = red(sp.diff(E, l, 2)); e3 = red(sp.diff(E, l, 3))
s1 = sp.solve(e1, t1)[0]
s2 = sp.solve(e2.subs(t1, s1), t2)[0]
s3 = sp.solve(e3.subs(t1, s1).subs(t2, s2), t3)[0]
R = red(resW)
R = R.subs(t3, s3).subs(t2, s2).subs(t1, s1)
print("W residual at constant E:", sp.simplify(R))
RV = red(resV).subs(t3, s3).subs(t2, s2).subs(t1, s1)
print("V residual at constant E:", sp.simplify(RV))
# fit resW = c1 E' + c2 E'' + c3 E''' with c_i in Q(k, k', k'', tau, lam)
c1, c2, c3 = sp.symbols('c1 c2 c3')
