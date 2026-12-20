"""M309. The radial equation at n = 0 at degree 8 (own code, same method as radial.py, which does degrees 1..7 with
beta_d(l) general).  Here beta constant (on the circle fibre every beta_d is constant once the lower degrees hold,
radial.txt) and pp = 0 (forced at degree 1, radial.txt), so b through degree 6 suffices: S_7, S_8 enter degrees
7, 8 only multiplied by pp.  res = omega R beta - p_psi (S - <S>), S = (G + omega I)/b^2, G from the mean condition.
Writes the fibre form of (R8)_0 / q to scratch/M309_ref/radial_fibre8.json.
Usage (repo root): swarm/sw run M309 swarm/M309/radial8.py
"""
import json
import time
import sympy as sp

t0 = time.time()
u, v = sp.symbols("u v")
q = u*u + v*v
TOP = 8
BN = {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04", 5: "g50 g41 g32 g23 g14 g05",
      6: "h60 h51 h42 h33 h24 h15 h06"}
BN = {d: sp.symbols(s) for d, s in BN.items()}
BETA = {1: "B10 B01", 2: "a20 a11 a02", 3: "a30 a21 a12 a03", 4: "d40 d31 d22 d13 d04",
        5: "y50 y41 y32 y23 y14 y05", 6: "z60 z51 z42 z33 z24 z15 z06"}
BETA = {d: sp.symbols(s) for d, s in BETA.items()}
j2, j4, j6, j8 = sp.symbols("j2 j4 j6 j8")
I2, I4, I6, I8 = sp.symbols("I2 I4 I6 I8")
pp2, pp4, pp6, pp8 = sp.symbols("pp2 pp4 pp6 pp8")
G2, G4, G6, G8 = sp.symbols("G2 G4 G6 G8")
form = lambda cs, d: sum((cs[i]*u**(d - i)*v**i for i in range(d + 1)), sp.Integer(0))


def hom(f, d):
    return sum((c*u**a*v**b for (a, b), c in sp.Poly(sp.expand(f), u, v).terms() if a + b == d), sp.Integer(0))


def trunc(f, top=TOP):
    return sum((c*u**a*v**b for (a, b), c in sp.Poly(sp.expand(f), u, v).terms() if a + b <= top), sp.Integer(0))


dfact = lambda n: sp.prod(range(n, 0, -2)) if n > 0 else 1


def mean(f):
    return sp.expand(sum((c*sp.Rational(dfact(a - 1)*dfact(b - 1), dfact(a + b))*q**((a + b)//2)
                          for (a, b), c in sp.Poly(sp.expand(f), u, v).terms() if a % 2 == 0 and b % 2 == 0),
                         sp.Integer(0)))


Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
bm1 = u + sum(form(BN[d], d) for d in BN)
binv2, pw = sp.Integer(1), sp.Integer(1)
for j in range(1, TOP + 1):
    pw = trunc(pw*bm1)
    binv2 += (-1)**j*(j + 1)*pw
binv2 = sp.expand(binv2)
omega = j2*q + j4*q**2 + j6*q**3 + j8*q**4
Ipro = I2*q + I4*q**2 + I6*q**3 + I8*q**4
ppsi = pp2*q + pp4*q**2 + pp6*q**3 + pp8*q**4
G = 1 + G2*q + G4*q**2 + G6*q**3 + G8*q**4
S = trunc(sp.expand((G + trunc(omega*Ipro))*binv2))
Q = sp.Symbol("Q")
toQ = lambda f: sp.expand(sp.expand(f).subs(v, 0).subs(u, sp.sqrt(Q)))
mc = sp.expand(toQ(sp.diff(G, u)/u) + toQ(omega)*toQ(sp.diff(Ipro, u)/u) + toQ(ppsi)*toQ(mean(S)))
solG = sp.solve([mc.coeff(Q, i) for i in range(4)], [G2, G4, G6, G8], dict=True)[0]
S = sp.expand(S.subs(solG))
Sd = {d: hom(S, d) for d in range(TOP + 1)}
Bd = {d: form(BETA[d], d) for d in BETA}
res8 = hom(trunc(omega*Rop(sum(Bd.values()))) - trunc(ppsi*(S - mean(S))), 8)
want8 = (q*(j2*Rop(Bd[6]) + j4*q*Rop(Bd[4]) + j6*q*q*Rop(Bd[2])) - pp2*q*(Sd[6] - mean(Sd[6]))
         - pp4*q*q*(Sd[4] - mean(Sd[4])) - pp6*q**3*(Sd[2] - mean(Sd[2])))
assert sp.expand(res8 - want8) == 0
print(f"degree 8 (pp = 0) CHECKED ({time.time() - t0:.1f} s):")
print("  D beta_8 + q [j2 R beta_6 + j4 q R beta_4 + j6 q^2 R beta_2] = pp2 q (S_6-<S_6>) + pp4 q^2 (S_4-<S_4>)"
      " + pp6 q^3 (S_2-<S_2>)")
b20 = BN[2][0]
fib = {pp2: 0, I2: 0, BN[2][1]: 0, BN[2][2]: 3*b20 - 2, sp.Symbol("I4"): j2}
fib.update({x: 0 for x in BETA[1]})
S4a = sp.expand((Sd[4] - mean(Sd[4])).subs(fib))
print("on the fibre: G4 =", sp.factor(solG[G4].subs(fib)), "; S_4 - <S_4> =", sp.collect(S4a, [u, v]))
print("(R8)_0: j2 R beta_6 = pp4 q (S_4 - <S_4>) + pp6 q^2 (S_2 - <S_2>) - j4 q R beta_4   (R beta_2 = 0)")
r8 = sp.expand(sp.cancel((want8.subs(fib) - (q*j6*q*q*Rop(Bd[2])).subs(fib))/q))
json.dump({"R8": str(r8)}, open("scratch/M309_ref/radial_fibre8.json", "w"), indent=0)
print(f"written scratch/M309_ref/radial_fibre8.json ({time.time() - t0:.1f} s)")
