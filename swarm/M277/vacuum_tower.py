"""M277. Third engine at the vacuum conic: X151's polar chart on X87's direct E1-E5 exporter (brief/tower.py).

Run: swarm/sw run M277 swarm/M277/vacuum_tower.py [prime]
At a prime where the degree-20 locus has an F_p point: the jets R_j = D^j R / j!, j <= 24, of the P4 residual must
vanish at the conic point with constants pp = I2 = I4 = 0 and X31's closed forms for b20, b02, c30, c12, j2; the
tangent dimensions are printed as in the brief (1 at fixed constants = an isolated orbit).
"""
import json
import random
import sys
import sympy as sp
from flint import nmod_poly

sys.path.insert(0, "swarm/M277/brief")
import tower

p = int(sys.argv[1]) if len(sys.argv) > 1 else 1000651
tower.P = p
P = p
inv = tower.inv
A, J, nu, om, s = sp.symbols("A J nu om s")
q = sp.sympify("124416*A**20 - 1373760*A**18 - 4114584*A**16 - 14081643*A**14 - 24281895*A**12 - 39837619*A**10 - 37821415*A**8 - 32466505*A**6 - 8025677*A**4 - 321881*A**2 + 5436403")
h = sp.sympify("44*A**4*s**5 - 304*A**4*s**4 + 812*A**4*s**3 - 1056*A**4*s**2 + 672*A**4*s - 168*A**4 - 64*A**2*s**5 + 388*A**2*s**4 - 897*A**2*s**3 + 980*A**2*s**2 - 497*A**2*s + 90*A**2 + 84*s**5 - 564*s**4 + 1513*s**3 - 2032*s**2 + 1370*s - 372")
g = sp.sympify("4*A**4*s**5 + 40*A**4*s**4 - 236*A**4*s**3 + 432*A**4*s**2 - 336*A**4*s + 96*A**4 + 96*A**2*s**5 - 548*A**2*s**4 + 1203*A**2*s**3 - 1255*A**2*s**2 + 609*A**2*s - 105*A**2 + 28*s**5 - 68*s**4 - 103*s**3 + 477*s**2 - 522*s + 189")
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
forms = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}


def modq(v):
    v = sp.Rational(v)
    return int(v.p) % P * inv(int(v.q)) % P


def roots(expr, var):
    cs = [modq(c) for c in reversed(sp.Poly(expr, var).all_coeffs())]
    return [int(x) for x, _ in nmod_poly(cs, P).roots()]


def sqrt(a):
    a %= P
    x = pow(a, (P + 1) // 4, P)
    return x if x * x % P == a else None


def md(expr, vals):
    num, den = sp.fraction(sp.together(expr))
    return modq(sp.expand(num).subs(vals)) * inv(modq(sp.expand(den).subs(vals))) % P


random.seed(3)
done = False
for Av in roots(q, A):
    for sv in sorted(set(roots(sp.expand(h.subs(A, Av)), s)) & set(roots(sp.expand(g.subs(A, Av)), s))):
        Nv = Av * (4*sv - 5) % P * inv(2 * (Av - 1) * (Av + 1) * (Av**2 + 1) * (sv - 1)**2 * (2*sv - 3)) % P
        n, sq = sqrt(Nv), sqrt(Av * Av - 1)
        if not n or not sq:
            continue
        o = sv * n % P
        Jv = (o - n) * Av % P
        vals = {A: Av, J: Jv, nu: n, om: o}
        consts = {k: md(v, vals) for k, v in forms.items()}
        print("X31 closed forms at the point: pp =", consts["pp"], "I4 =", consts["I4"], "I2 =", (Jv + (n - o) * Av) % P)
        assert consts["pp"] == 0 and consts["I4"] == 0 and (Jv + (n - o) * Av) % P == 0
        consts.update(nu=n, b11=0, c21=0, c03=0, I2=0)
        while True:
            t = random.randrange(1, P)
            den = inv(1 + t * t)
            c = (1 - t * t) * den % P; d = 2 * t * den % P
            K = (Av + sq * c) % P
            kk = sqrt(K)
            if kk:
                break
        DK = (-2 * o * sq * d) % P
        D2K = (-4 * o * o * (K - Av)) % P
        D3K = (-4 * o * o * DK) % P
        iK = inv(K)
        Lg = DK * inv(2 * K) % P
        DL = (D2K * inv(2 * K) - DK * DK * inv(2 * K * K)) % P
        D2L = (D3K * inv(2 * K) - 3 * DK * D2K * inv(2 * K * K % P) + DK * DK * DK * inv(K * K % P * K)) % P
        r1 = (1 - n * inv(o)) % P
        x = (-n * Lg * inv(o)) % P
        pv = Lg * r1 % P; Dp = DL * r1 % P; D2p = D2L * r1 % P
        T = (o - n) * (Av - iK) % P
        DT = (o - n) * DK * iK * iK % P
        D2T = (o - n) * (D2K * iK * iK - 2 * DK * DK * iK * iK * iK) % P
        G = (pv * pv + T * T) % P
        a = (pv * Dp + T * DT) * inv(G) % P
        b = (pv * DT - T * Dp) * inv(G) % P
        b1 = ((pv * D2T - T * D2p) * inv(G) - 2 * a * b) % P
        point = dict(k=kk, x=x, p=pv, T=T, a=a, b=b, b1=b1)
        print("prime", P, "point", dict(A=Av, s=sv, n=n, om=o, J=Jv), "alpha =", a, flush=True)
        E = tower.Engine(24)
        Rs = E.run(point, consts)
        tower.report("vacuum conic", Rs, [6, 10, 14, 18, 24])
        ok = not any(int(v) for v in Rs[0])
        # vacuum rigidity: add the three conditions d pp = d I2 = d I4 = 0 to the Jacobian of the jets
        Jm = [list(map(int, row)) for row in Rs[1:, :25].T]
        for cname in ("pp", "I2", "I4"):
            row = [0] * tower.ND
            row[tower.DIRS.index(cname)] = 1
            Jm.append(row)
        rk = tower.rank_mod(Jm)
        print(f"rank of (jets, d pp, d I2, d I4) = {rk} of {tower.ND}: tangent dimension of the vacuum P4 variety at the "
              f"point = {tower.ND - rk} (2 = orbit + gauge: the vacuum conic is an isolated, rigid vacuum solution)")
        ok = ok and tower.ND - rk == 2
        print("PASS" if ok else "FAIL")
        done = True
        break
    if done:
        break
if not done:
    print("no usable point at this prime (unfinished)")
    sys.exit(3)
