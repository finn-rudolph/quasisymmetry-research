"""X31's P4 component (1c5c866f; X151 REVIEW verdict 5-7 recheck): K = A + s cos(2 om (l - l0)),
s^2 = A^2 - 1, sigma = D log k / om, T = (om - n)(A - 1/K), I2 = J + (n - om) A, P4 iff H = 0.
Random F_P point; then the tower test of tower.py."""
import json, random, sys
import sympy as sp
sys.path.insert(0, "swarm/M277/brief")
from tower import Engine, P, inv, report, CONST
from sympy.ntheory import sqrt_mod

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
A, J, nu, om = sp.symbols("A J nu om")
sol = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
Hres = sp.sympify(data["residuals"][0])

from flint import nmod_poly

def modq(v):
    v = sp.Rational(v)
    return int(v.p) % P * inv(int(v.q) % P) % P

def md(e, vals):
    num, den = sp.fraction(sp.together(e))
    return modq(sp.expand(num).subs(vals)) * inv(modq(sp.expand(den).subs(vals))) % P

while True:
    n = random.randrange(1, P); o = random.randrange(1, P); Jv = random.randrange(1, P)
    poly = sp.Poly(sp.expand(Hres.subs({nu: n, om: o, J: Jv})), A)
    rts = [int(x) for x, e in nmod_poly([modq(c) for c in reversed(poly.all_coeffs())], P).roots()]
    if not rts:
        continue
    Av = rts[0]
    s2 = (Av * Av - 1) % P
    sq = sqrt_mod(s2, P)
    if sq is None:
        continue
    ok = False
    for _ in range(200):
        t = random.randrange(1, P)
        den = inv(1 + t * t)
        c = (1 - t * t) * den % P; d = 2 * t * den % P
        K = (Av + sq * c) % P
        kk = sqrt_mod(K, P)
        if kk:
            ok = True
            break
    if ok:
        break

vals = {A: Av, J: Jv, nu: n, om: o}
consts = {k: md(v, vals) for k, v in sol.items()}
consts.update(nu=n, b11=consts.get("b11", 0), c21=0, c03=0, I2=(Jv + (n - o) * Av) % P)
assert set(CONST) <= set(consts), set(CONST) - set(consts)
k = kk
DK = (-2 * o * sq * d) % P
D2K = (-4 * o * o * (K - Av)) % P
D3K = (-4 * o * o * DK) % P
iK = inv(K)
L = DK * inv(2 * K) % P
DL = (D2K * inv(2 * K) - DK * DK * inv(2 * K * K)) % P
D2L = (D3K * inv(2 * K) - 3 * DK * D2K * inv(2 * K * K % P) + DK * DK * DK * inv(K * K % P * K)) % P
r1 = (1 - n * inv(o)) % P
x = (-n * L * inv(o)) % P
p = L * r1 % P; Dp = DL * r1 % P; D2p = D2L * r1 % P
T = (o - n) * (Av - iK) % P
DT = (o - n) * DK * iK * iK % P
D2T = (o - n) * (D2K * iK * iK - 2 * DK * DK * iK * iK * iK) % P
G = (p * p + T * T) % P
a = (p * Dp + T * DT) * inv(G) % P
b = (p * DT - T * Dp) * inv(G) % P
b1 = ((p * D2T - T * D2p) * inv(G) - 2 * a * b) % P
point = dict(k=k, x=x, p=p, T=T, a=a, b=b, b1=b1)
print("point", dict(n=n, om=o, J=Jv, A=Av), flush=True)
m = int(sys.argv[2]) if len(sys.argv) > 2 else 22
E = Engine(m)
Rs = E.run(point, consts)
report("X31 component", Rs, sorted({6, 10, 14, 18, m} & set(range(m + 1))))
