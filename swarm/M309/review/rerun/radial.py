"""M309. The radial equation at n = 0 through degree 7, own code (sympy).

X162 disk.md (1):  (D + omega R) beta = G_psi + omega I_psi + p_psi S,  G_psi + omega I_psi = -p_psi <S>,
S = (G + omega I)/b^2,  psi = q/2,  R = u d_v - v d_u,  D = d_l.  Here G is solved from the mean condition
(not from an ODE for H = G + omega I as in M294 review/circle_mine.py), and the residual
    res = (D + omega R) beta - p_psi (S - <S>)
is expanded degree by degree with beta_d(l) general functions, b general constants through degree 7.
theta-means: u^a v^b -> (a-1)!!(b-1)!!/(a+b)!! q^((a+b)/2) (a, b even).

Prints the degree 6 and 7 equations in closed form (asserted), then their form on the strict P5 circle fibre
(pp = pp2 = 0, beta_1 = 0, R beta_2 = 0), and writes the fibre right sides to scratch/M309_ref/radial_fibre.json.
Usage (repo root): swarm/sw run M309 swarm/M309/radial.py
"""
import json
import os
import time
import sympy as sp

t0 = time.time()
u, v, l = sp.symbols("u v l")
q = u*u + v*v
TOP = 7
BN = {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04", 5: "g50 g41 g32 g23 g14 g05",
      6: "h60 h51 h42 h33 h24 h15 h06", 7: "k70 k61 k52 k43 k34 k25 k16 k07"}
BN = {d: sp.symbols(s) for d, s in BN.items()}
BETA = {1: "B10 B01", 2: "a20 a11 a02", 3: "a30 a21 a12 a03", 4: "d40 d31 d22 d13 d04",
        5: "y50 y41 y32 y23 y14 y05", 6: "z60 z51 z42 z33 z24 z15 z06", 7: "w70 w61 w52 w43 w34 w25 w16 w07"}
BETA = {d: [sp.Function(nm)(l) for nm in s.split()] for d, s in BETA.items()}
j2, j4, j6 = sp.symbols("j2 j4 j6")
I2, I4, I6 = sp.symbols("I2 I4 I6")
pp, pp2, pp4, pp6 = sp.symbols("pp pp2 pp4 pp6")
G2, G4, G6 = sp.symbols("G2 G4 G6")


def form(cs, d):
    return sum((cs[i]*u**(d - i)*v**i for i in range(d + 1)), sp.Integer(0))


def hom(f, d):
    P = sp.Poly(sp.expand(f), u, v)
    return sum((c*u**a*v**b for (a, b), c in P.terms() if a + b == d), sp.Integer(0))


def trunc(f, top=TOP):
    P = sp.Poly(sp.expand(f), u, v)
    return sum((c*u**a*v**b for (a, b), c in P.terms() if a + b <= top), sp.Integer(0))


def dfact(n):
    return sp.prod(range(n, 0, -2)) if n > 0 else 1


def mean(f):
    P = sp.Poly(sp.expand(f), u, v)
    return sp.expand(sum((c*sp.Rational(dfact(a - 1)*dfact(b - 1), dfact(a + b))*q**((a + b)//2)
                          for (a, b), c in P.terms() if a % 2 == 0 and b % 2 == 0), sp.Integer(0)))


Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
# sanity of the mean and of R
assert sp.expand(mean(u**4) - sp.Rational(3, 8)*q**2) == 0 and sp.expand(mean(u*u*v*v) - q**2/8) == 0
assert mean(Rop(u**3*v)) == 0

bm1 = u + sum(form(BN[d], d) for d in BN)                     # b - 1, b = 1 + u + ...
binv2, pw = sp.Integer(1), sp.Integer(1)
for j in range(1, TOP + 1):
    pw = trunc(pw*bm1)
    binv2 += (-1)**j*(j + 1)*pw                               # (1 + x)^-2 = sum (-1)^j (j+1) x^j
binv2 = sp.expand(binv2)
omega = j2*q + j4*q**2 + j6*q**3
Ipro = I2*q + I4*q**2 + I6*q**3
ppsi = pp + pp2*q + pp4*q**2 + pp6*q**3
G = 1 + G2*q + G4*q**2 + G6*q**3
S = trunc(sp.expand((G + trunc(omega*Ipro))*binv2))
Sm = mean(S)
# mean condition in the variable Q = q (polynomials in q): 2 dG/dq + omega * 2 dI/dq + p_psi <S> = 0
Q = sp.Symbol("Q")
toQ = lambda f: sp.expand(sp.expand(f).subs(v, 0).subs(u, sp.sqrt(Q)))
mc = sp.expand(toQ(2*sp.diff(G, u)/(2*u)) + toQ(omega)*toQ(2*sp.diff(Ipro, u)/(2*u)) + toQ(ppsi)*toQ(Sm))
# d/dq of a polynomial in q = (1/(2u)) d/du at v = 0
solG = sp.solve([mc.coeff(Q, i) for i in range(3)], [G2, G4, G6], dict=True)
assert len(solG) == 1
solG = solG[0]
print("G from the mean condition:", {k_: sp.factor(v_) for k_, v_ in solG.items() if k_ == G2})
S = sp.expand(S.subs(solG))
Sm = mean(S)
beta = sum(form(BETA[d], d) for d in BETA)
res = trunc(sp.diff(beta, l) + trunc(omega*Rop(beta)) - trunc(ppsi*(S - Sm)))
Sd = {d: hom(S, d) for d in range(TOP + 1)}
Bd = {d: form(BETA[d], d) for d in BETA}
Dd = {d: sp.diff(Bd[d], l) for d in BETA}
print(f"residual built ({time.time() - t0:.1f} s)")

# closed forms, degrees 1..7 (the lower ones reproduce M294 verdict 1)
want = {
    1: Dd[1] - pp*(Sd[1]),
    2: Dd[2] - pp*(Sd[2] - mean(Sd[2])),
    3: Dd[3] + q*j2*Rop(Bd[1]) - pp*Sd[3] - pp2*q*Sd[1],
    4: Dd[4] + q*(j2*Rop(Bd[2])) - pp*(Sd[4] - mean(Sd[4])) - pp2*q*(Sd[2] - mean(Sd[2])),
    5: Dd[5] + q*(j2*Rop(Bd[3]) + j4*q*Rop(Bd[1])) - pp*Sd[5] - pp2*q*Sd[3] - pp4*q*q*Sd[1],
    6: Dd[6] + q*(j2*Rop(Bd[4]) + j4*q*Rop(Bd[2])) - pp*(Sd[6] - mean(Sd[6]))
       - pp2*q*(Sd[4] - mean(Sd[4])) - pp4*q*q*(Sd[2] - mean(Sd[2])),
    7: Dd[7] + q*(j2*Rop(Bd[5]) + j4*q*Rop(Bd[3]) + j6*q*q*Rop(Bd[1])) - pp*Sd[7] - pp2*q*Sd[5]
       - pp4*q*q*Sd[3] - pp6*q**3*Sd[1],
}
for d in range(1, TOP + 1):
    assert sp.expand(hom(res, d) - want[d]) == 0, d
print("closed forms of degrees 1..7 CHECKED:")
print("  6: D beta_6 + q [j2 R beta_4 + j4 q R beta_2] = pp (S_6-<S_6>) + pp2 q (S_4-<S_4>) + pp4 q^2 (S_2-<S_2>)")
print("  7: D beta_7 + q [j2 R beta_5 + j4 q R beta_3 + j6 q^2 R beta_1] = pp S_7 + pp2 q S_5 + pp4 q^2 S_3"
      " + pp6 q^3 S_1")
assert sp.expand(Sd[1] + 2*u) == 0
print("  S_1 = -2u; so at degree 1 pp = 0, and degree 3 forces j2 R beta_1 + 2 pp2 u = 0 (M294).")

# ----- on the strict P5 circle fibre (M294 verdict 9): pp = pp2 = 0, beta_1 = 0, R beta_2 = 0 (j2 != 0),
# constant data (D = 0 on l-independent beta).  b11 = 0, b02 = 3 b20 - 2; I2 = 0.
b20 = BN[2][0]
fib = {pp: 0, pp2: 0, I2: 0, BN[2][1]: 0, BN[2][2]: 3*b20 - 2}
S2a = sp.expand((Sd[2] - mean(Sd[2])).subs(fib))
S3 = sp.expand(Sd[3].subs(fib))
print("on the fibre: S_2 - <S_2> =", sp.factor(S2a))
print("              S_3 =", sp.collect(S3, [u, v]))
print("(R6)_0 at P6 [beta_4 jet data; D beta_6 = const must vanish]:  j2 R beta_4 = pp4 q (S_2 - <S_2>)")
print("(R7)_0 [beta_5 read only by the m = 6 rows]:  j2 R beta_5 = pp4 q S_3 + pp6 q^2 S_1 - j4 q R beta_3")
# R is invertible on odd-degree forms: so at P6 (beta_5 free) (R7) is solved by beta_5 for any data.
Rm5 = sp.Matrix([[sp.Poly(Rop(u**(5 - i)*v**i), u, v).coeff_monomial(u**(5 - j)*v**j) for i in range(6)]
                 for j in range(6)])
Rm4 = sp.Matrix([[sp.Poly(Rop(u**(4 - i)*v**i), u, v).coeff_monomial(u**(4 - j)*v**j) for i in range(5)]
                 for j in range(5)])
print("R on degree-5 forms: det =", Rm5.det(), " (invertible: (R7) vacuous at P6 for j2 != 0)")
print("R on degree-4 forms: rank =", Rm4.rank(), " kernel q^2; image = zero-mean forms")
# degree 8 at P7 (beta_6 free): mean of every term vanishes, and all terms are divisible by q -> vacuous
cons = {f: sp.Symbol(f.func.__name__) for d in BETA for f in BETA[d]}
r6 = sp.expand((q*(j2*Rop(Bd[4])) - pp4*q*q*S2a).subs(cons).subs(fib))
r7 = sp.expand((q*(j2*Rop(Bd[5]) + j4*q*Rop(Bd[3])) - pp4*q*q*S3 - pp6*q**3*Sd[1]).subs(cons).subs(fib))
assert sp.expand(r6 - (hom(res, 6) - Dd[6]).subs(fib).subs({f: 0 for f in BETA[1]}).subs(cons)
                 + (q*j4*q*Rop(Bd[2])).subs(cons)) == 0
os.makedirs("scratch/M309_ref", exist_ok=True)
json.dump({"R6": str(sp.expand(sp.cancel(r6/q))), "R7": str(sp.expand(sp.cancel(r7/q)))},
          open("scratch/M309_ref/radial_fibre.json", "w"), indent=0)
print("R6/q =", sp.collect(sp.expand(sp.cancel(r6/q)), [u, v]))
print(f"written scratch/M309_ref/radial_fibre.json ({time.time() - t0:.1f} s)")
