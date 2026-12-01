"""X60 brief, first test T1 (exact, sympy): the level-2 operator form used in the brief.

Normal plane in a parallel (Bishop) frame, zeta = x1 + i x2, chi_2 = (Q zb^2 + Qb z^2)/2 (z = zeta).
M := Hess_perp chi_2 (symmetric, trace-free); k = (k1, k2) <-> K = k1 + i k2; D := d/ds + M.
Checks:
 (a) M v <-> 2 Q conj(v);  omega(Ma, b) + omega(a, Mb) = 0  (D preserves the area form omega(a,b) = a1 b2 - a2 b1).
 (b) with g := K' + 2 Q Kb (<-> Dk): D(Dk) <-> g' + 2 Q gb, so (L2) "g' = hF K - 2 gb Q" <=> D^2 k = hF k.
 (c) 4 Im(Kb g) = 4 omega(k, Dk)  (= W on the axis).
 (d) energy identity: <k, D^2 k> = d/ds <k, Dk> - |k'|^2 + |Mk|^2 for every k, symmetric M.
 (e) (LM) integrand: on solutions of D^2 k = hF k,
     d/ds (<k,Dk>/|k|^2) = hF - |Dk|^2/|k|^2 + 2 omega(k,Dk) omega(k,k')/|k|^4  (omega(k,k')/|k|^2 = torsion).
 (f) d/ds omega(k, Dk) = 0 on solutions.
 (g) Killing check: K = kap e^{i t s}, Q = q e^{2 i t s}, g = K' + 2 Q Kb satisfies (L2) with hF = 4|q|^2 - t^2.
 (h) for M1 <-> Q1, M2 <-> Q2 (M v <-> 2 Q conj v): [M1, M2] = 8 Im(conj(Q1) Q2) [[0, 1], [-1, 0]];
     M^2 = 4|Q|^2 Id = -det(M) Id.
Run: swarm/sw run X60 swarm/X60/brief/t1_level2_operator.py
"""
import sympy as sp

s = sp.Symbol('s', real=True)
x1, x2 = sp.symbols('x1 x2', real=True)
k1, k2, q1, q2, hF = [sp.Function(n, real=True)(s) for n in ('k1', 'k2', 'q1', 'q2', 'hFfun')]
hF = sp.Symbol('hF', real=True)
I = sp.I
zeta = x1 + I * x2
Q = q1 + I * q2
chi2 = sp.expand((Q * sp.conjugate(zeta) ** 2 + sp.conjugate(Q) * zeta ** 2) / 2)
chi2 = sp.simplify(sp.re(sp.expand(chi2)))
M = sp.Matrix([[sp.diff(chi2, a, b) for b in (x1, x2)] for a in (x1, x2)]).applyfunc(sp.simplify)
assert sp.simplify(M - M.T) == sp.zeros(2) and sp.simplify(M.trace()) == 0


def cj(e):
    return sp.expand(e).subs(I, -I)


def cplx(v):
    return v[0] + I * v[1]


def vec(c):
    return sp.Matrix([sp.re(c), sp.im(c)])


def om(a, b):
    return a[0] * b[1] - a[1] * b[0]


def ip(a, b):
    return (a.T * b)[0]


a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)
va, vb = sp.Matrix([a1, a2]), sp.Matrix([b1, b2])
# (a)
assert sp.simplify(sp.expand(cplx(M * va) - 2 * Q * cj(cplx(va)))) == 0
assert sp.simplify(om(M * va, vb) + om(va, M * vb)) == 0
print('(a) M v <-> 2 Q conj(v); D preserves the area form: OK')

k = sp.Matrix([k1, k2])
K = cplx(k)


def Dop(v):
    return v.diff(s) + M * v


Dk = Dop(k)
g = sp.diff(K, s) + 2 * Q * cj(K)
assert sp.simplify(sp.expand(cplx(Dk) - g)) == 0
D2k = Dop(Dk)
assert sp.simplify(sp.expand(cplx(D2k) - (sp.diff(g, s) + 2 * Q * cj(g)))) == 0
print('(b) Dk <-> g = K\' + 2 Q Kb, D^2 k <-> g\' + 2 Q gb: (L2) <=> D^2 k = hF k: OK')
# (c)
assert sp.simplify(sp.expand(2 * (-I) * (cj(K) * g - K * cj(g)) - 4 * om(k, Dk))) == 0
print('(c) 4 Im(Kb g) = 4 omega(k, Dk): OK')
# (d)
lhs = ip(k, D2k)
rhs = sp.diff(ip(k, Dk), s) - ip(k.diff(s), k.diff(s)) + ip(M * k, M * k)
assert sp.simplify(sp.expand(lhs - rhs)) == 0
assert sp.simplify(ip(M * k, M * k) - 4 * (q1 ** 2 + q2 ** 2) * ip(k, k)) == 0
print('(d) <k, D^2 k> = (<k,Dk>)\' - |k\'|^2 + |Mk|^2, |Mk|^2 = 4|Q|^2 |k|^2: OK')
# (e), (f): impose D^2 k = hF k by substituting second derivatives of k
sol = sp.solve(list(D2k - hF * k), [sp.diff(k1, s, 2), sp.diff(k2, s, 2)], dict=True)[0]
kk = ip(k, k)
expr = sp.diff(ip(k, Dk) / kk, s) - (hF - ip(Dk, Dk) / kk + 2 * om(k, Dk) * om(k, k.diff(s)) / kk ** 2)
assert sp.simplify(sp.expand(expr.subs(sol))) == 0
print('(e) (<k,Dk>/|k|^2)\' = hF - |Dk|^2/|k|^2 + 2 omega(k,Dk) omega(k,k\')/|k|^4 on solutions: OK')
assert sp.simplify(sp.expand(sp.diff(om(k, Dk), s).subs(sol))) == 0
print('(f) omega(k, Dk) is constant on solutions: OK')
# (g) Killing
kap, t, qr, qi = sp.symbols('kap t qr qi', real=True)
q = qr + I * qi
KK = kap * sp.exp(I * t * s)
QQ = q * sp.exp(2 * I * t * s)
gg = sp.diff(KK, s) + 2 * QQ * cj(KK)
res = sp.diff(gg, s) + 2 * QQ * cj(gg) - (4 * (qr ** 2 + qi ** 2) - t ** 2) * KK
assert sp.simplify(sp.expand(res)) == 0
print('(g) Killing germs: hF = 4|Q|^2 - tau^2: OK')
# (h)
p1, p2, r1, r2 = sp.symbols('p1 p2 r1 r2', real=True)
def Mof(qq):
    c2 = sp.expand((qq * sp.conjugate(zeta) ** 2 + sp.conjugate(qq) * zeta ** 2) / 2)
    return sp.Matrix([[sp.diff(c2, a, b) for b in (x1, x2)] for a in (x1, x2)]).applyfunc(sp.simplify)
QA, QB = p1 + I * p2, r1 + I * r2
MA, MB = Mof(QA), Mof(QB)
J = sp.im(sp.expand(sp.conjugate(QA) * QB))
assert sp.simplify(MA * MB - MB * MA - 8 * J * sp.Matrix([[0, 1], [-1, 0]])) == sp.zeros(2)
assert sp.simplify(MA * MA - 4 * (p1 ** 2 + p2 ** 2) * sp.eye(2)) == sp.zeros(2)
assert sp.simplify(MA * MA + MA.det() * sp.eye(2)) == sp.zeros(2)
print('(h) [M1, M2] = 8 Im(conj(Q1) Q2) [[0,1],[-1,0]];  M^2 = 4|Q|^2 Id = -det(M) Id: OK')
print('T1 PASS')
