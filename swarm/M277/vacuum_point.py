"""M277. The real vacuum point of X31's component: exact data and an independent check.

Run: swarm/sw run M277 swarm/M277/vacuum_point.py > swarm/M277/vacuum_point.txt
1. Recompute the elimination of vacuum_x31.py and print the degree-20 polynomial q(A) and the real point.
2. Independent check, exact mod p: at primes p = 3 mod 4 where q has a root and the needed square roots exist,
   build the conic with (A, s, N) mod p, I2 = 0, and run the generic P4 test of p4lib.py (X162's rows; the constants
   are solved, not prescribed).  P4 must hold and the solved constants must have pp = 0 and I4 = 0.
"""
import json
import sys
import sympy as sp
from flint import nmod_poly

sys.path.insert(0, "swarm/M277")
import p4lib as L

A, J, nu, om, s, N = sp.symbols("A J nu om s N")
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
f = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
H = sp.fraction(sp.together(sp.sympify(data["residuals"][0])))[0]
pp = sp.fraction(sp.together(f["pp"]))[0]
I4 = sp.fraction(sp.together(f["I4"]))[0]
sub = {J: (om - nu) * A}
Hv, ppv, I4v = [sp.expand(e.subs(sub).subs(om, s * nu)) for e in (H, pp, I4)]


def in_N(e):
    out = 1
    for a, b in sp.factor_list(e)[1]:
        if a != nu:
            out *= a ** b
    p = sp.Poly(sp.expand(out), nu)
    return sp.expand(sum(c * N ** (m[0] // 2) for m, c in zip(p.monoms(), p.coeffs())))


Hn, ppn, I4n = in_N(Hv), in_N(ppv), in_N(I4v)
Nsol = sp.factor(sp.solve(ppn, N)[0])
h = [a for a, b in sp.factor_list(sp.fraction(sp.together(Hn.subs(N, Nsol)))[0])[1] if sp.Poly(a, A, s).total_degree() == 9][0]
g = [a for a, b in sp.factor_list(sp.fraction(sp.together(I4n.subs(N, Nsol)))[0])[1] if sp.Poly(a, A, s).total_degree() == 9][0]
print("h(A, s) =", h)
print("g(A, s) =", g)
r = sp.factor_list(sp.resultant(h, g, s))
q = [a for a, b in r[1] if sp.Poly(a, A).degree() == 20][0]
print("other factors of Res_s(h, g):", [(str(a), b) for a, b in r[1] if sp.Poly(a, A).degree() < 20])
print("q(A) =", q)
qp = sp.Poly(q, A)
print("q irreducible over Q:", qp.is_irreducible, "| real roots:", [sp.N(x, 30) for x in qp.real_roots()])
a0 = [x for x in qp.real_roots() if x > 1]
assert len(a0) == 1
a0 = a0[0]
A0 = sp.N(a0, 60)
cands = [sp.re(z) for z in sp.Poly(sp.N(h.subs(A, A0), 60), s).nroots(n=50, maxsteps=300) if abs(sp.im(z)) < 1e-35]
s0 = [z for z in cands if abs(sp.N(g.subs({A: A0, s: z}), 40)) < 1e-25]
assert len(s0) == 1
s0 = s0[0]
N0 = sp.N(Nsol.subs({A: A0, s: s0}), 50)
n0 = sp.sqrt(N0)
print("\nREAL VACUUM POINT (50 digits):")
print("  A     =", sp.N(A0, 50))
print("  om/n  =", sp.N(s0, 50))
print("  n^2   =", N0)
print("  n     = +-", sp.N(n0, 50))
print("  om    =", sp.N(s0 * n0, 50), "(sign of n)")
print("  J     =", sp.N((s0 - 1) * n0 * A0, 50), "(sign of n);  I2 = J + (n - om) A = 0, pp = 0, I4 = 0")
vals = {A: A0, nu: n0, om: s0 * n0, J: (s0 - 1) * n0 * A0}
for name in ("b20", "b02", "c30", "c12", "j2"):
    print(f"  {name:4s}=", sp.N(f[name].subs(vals), 40))
print("  K ranges over [A - e, A + e] = [%s, %s]" % (sp.N(A0 - sp.sqrt(A0**2 - 1), 20), sp.N(A0 + sp.sqrt(A0**2 - 1), 20)))

# ---------------- independent check mod p
def run_prime(p):
    L.setprime(p)
    L._rows.clear()
    inv = L.inv
    def modq(v):
        v = sp.Rational(v)
        return int(v.p) % p * inv(int(v.q)) % p
    def roots(expr, var):
        cs = [modq(c) for c in reversed(sp.Poly(expr, var).all_coeffs())]
        return [int(x) for x, _ in nmod_poly(cs, p).roots()]
    def sqrt(a):
        a %= p
        x = pow(a, (p + 1) // 4, p)
        return x if x * x % p == a else None
    found = 0
    for Av in roots(q, A):
        common = sorted(set(roots(sp.expand(h.subs(A, Av)), s)) & set(roots(sp.expand(g.subs(A, Av)), s)))
        for sv in common:
            num, den = sp.fraction(Nsol)
            Nv = modq(num.subs({A: Av, s: sv})) * inv(modq(den.subs({A: Av, s: sv}))) % p
            nv, e = sqrt(Nv), sqrt(Av * Av - 1)
            if not nv or not e:
                continue
            omv = sv * nv % p
            Jv = (omv - nv) * Av % p
            I2 = 0
            import random
            random.seed(7)
            samples = []
            while len(samples) < 12:
                t = random.randrange(2, p - 1)
                if (1 + t * t) % p == 0:
                    continue
                d = inv(1 + t * t)
                c0, s0_ = (1 - t * t) * d % p, 2 * t * d % p
                K0 = (Av + e * c0) % p
                k = sqrt(K0)
                if not k:
                    continue
                M = 14
                c, sn = L.cos_sin(c0, s0_, 2 * omv % p, M)
                K = L.sadd(L.sconst(Av, M), L.sscale(e, c))
                Ki = L.sinv(K)
                sigma = L.sscale(-e % p, L.smul(sn, Ki))
                tau = L.ssub(L.sconst(Jv, M), L.sscale(omv, Ki))
                jets = L.axis_jets(K, sigma, tau, nv, I2, 9)
                assert not any(jets["riccati"][:M - 3])
                samples.append((k, jets))
            sol = L.solve_constants(samples[:8], nv, I2, fixed=dict(c03=0))
            res = L.residuals(samples[8:], nv, sol["consts"])
            c = sol["consts"]
            ok = sol["ok2"] and sol["ok3"] and not any(any(x) for x in res)
            print(f"  p = {p}: A = {Av}, s = {sv}, n = {nv}: P4 holds {ok}; solved pp = {c['pp']}, I4 = {c['I4']}, "
                  f"I2 = {c['I2']}, b11 = {c['b11']}, c21 = {c['c21']}; ranks {sol['rank2']}, {sol['rank3']}")
            found += 1
            if not (ok and c["pp"] == 0 and c["I4"] == 0):
                print("  FAIL")
                return -1
    return found

print("\nIndependent check with X162's rows, exact mod p (constants solved by p4lib):")
total, p = 0, 1000003
import sympy
tested = 0
while total < 4 and tested < 400:
    if p % 4 == 3:
        k = run_prime(p)
        tested += 1
        if k < 0:
            print("FAIL"); sys.exit(3)
        total += k
    p = sympy.nextprime(p)
print("usable points found:", total, "at", tested, "primes")
print("PASS" if total >= 2 else "UNFINISHED: too few usable primes")
sys.exit(0 if total >= 2 else 3)
