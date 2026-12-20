"""M299. The algebraicity step (T3), exact.

g1 = C32 reduced by the Q2 flow, X g1 its derivative along the flow, g2 = Q3 reduced.  As polynomials in v = w':
   g1 = f2 v^2 + f1 v + f0,   X g1 = h3 v^3 + h2 v^2 + h1 v + h0,   g2 = q4 v^4 + ... + q0,
with coefficients in C[K, 1/K, S][w, 1/w].  This script prints the degrees in w of all coefficients and the top
coefficients, and checks the statements used in proof.md:
  (a) deg_w f2 = 1, top -6 e^2/K;  deg_w f1 <= 2;  deg_w f0 = 4, top -5 n (A^4-1)/K;
  (b) deg_w h3 <= 0;  deg_w h2 = 2, top 12 e^2 S/K^2;  deg_w h1 <= 3;  deg_w h0 = 5, top -10 n (A^4-1) S/K^2;
  (c) deg_w q_j <= 6 - 2j, and the w^6 coefficient of q0 is -16 (A^4-1) (3 - 5 A K + 2 K^2)/K^3.
Then the top coefficient of Res_v(g1, X g1) in w (weights w:1, v:3/2) is  +- f2^ (f2^ h0^ - f0^ h2^)^2  and that of
Res_v(g1, g2) (weights w:1, v:2) is f2^^4 q0^^2; both are nonzero functions on the conic.
A full resultant at one random rational point confirms the degrees 13 and 16.
"""
import sys
sys.path.insert(0, "swarm/M299")
import rows as R
import reduce as RD
from flint import fmpq, fmpq_mpoly

ring = R.ring
S, K, Ki, A, n, ni, wi, Ei = R.S, R.K, R.Ki, R.A, R.n, R.ni, R.wi, R.Ei
w0 = R.W[0]
rows = R.load()
F, X, g1, g2 = RD.reduce_rows(rows, False)
Xg1 = X(g1)
e2 = A * A - 1


def wdeg_parts(f):
    """dict degree in w (w0 counts +1, wi counts -1) -> coefficient polynomial (without w0, wi)."""
    i0, i1 = R.NAMES.index("w0"), R.NAMES.index("wi")
    out = {}
    for mon, cf in f.to_dict().items():
        d = int(mon[i0]) - int(mon[i1])
        assert not (mon[i0] and mon[i1])
        m2 = list(mon)
        m2[i0] = m2[i1] = 0
        out.setdefault(d, {})[tuple(m2)] = cf
    return {d: ring.from_dict(dd) for d, dd in out.items()}


def table(name, f):
    cf = R.coeffs_in(f, "w1")
    res = {}
    for j in sorted(cf):
        parts = wdeg_parts(cf[j])
        top = max(parts)
        res[j] = (top, parts[top], min(parts))
        s_ = str(parts[top])
        print(f"  {name}: coefficient of v^{j}: w-degrees {min(parts)}..{top}; top coefficient: {s_ if len(s_) < 300 else s_[:300] + ' ...'}")
    return res


ok = True
print("g1"); t1 = table("g1", g1)
print("X g1"); t2 = table("Xg1", Xg1)
print("g2"); t3 = table("g2", g2)


def same(a, b):
    return R.red(a - b) == 0


chk = {
    "(a) deg f2 = 1, top -6 e^2/K": t1[2][0] == 1 and same(t1[2][1], -6 * e2 * Ki),
    "(a) deg f1 <= 2": t1[1][0] <= 2,
    "(a) deg f0 = 4, top -5 n (A^4-1)/K": t1[0][0] == 4 and same(t1[0][1], -5 * n * (A**4 - 1) * Ki),
    "(b) deg h3 <= 0": t2[3][0] <= 0,
    "(b) deg h2 = 2, top 12 e^2 S/K^2": t2[2][0] == 2 and same(t2[2][1], 12 * e2 * S * Ki**2),
    "(b) deg h1 <= 3": t2[1][0] <= 3,
    "(b) deg h0 = 5, top -10 n (A^4-1) S/K^2": t2[0][0] == 5 and same(t2[0][1], -10 * n * (A**4 - 1) * S * Ki**2),
    "(c) deg q_j <= 6 - 2j": all(t3[j][0] <= 6 - 2 * j for j in t3),
    "(c) q0 top = -16 (A^4-1)(3 - 5AK + 2K^2)/K^3": t3[0][0] == 6 and same(
        t3[0][1], -16 * (A**4 - 1) * (3 - 5 * A * K + 2 * K * K) * Ki**3),
}
for k_, v_ in chk.items():
    print(("PASS " if v_ else "FAIL ") + k_)
    ok &= bool(v_)
# no constants and no v in the top coefficients used
top_two = R.red(t1[2][1] * t2[0][1] - t1[0][1] * t2[2][1])
print("f2^ h0^ - f0^ h2^ =", top_two, "   (expected 120 e^2 n (A^4-1) S / K^3)")
ok &= same(top_two, 120 * e2 * n * (A**4 - 1) * S * Ki**3)

# ---- one full resultant at a random rational point (sympy) ----
import sympy as sp
import random
random.seed(5)
tq, sq = sp.Rational(7, 3), sp.Rational(2, 5)
Av = (tq + 1 / tq) / 2
ev = (tq - 1 / tq) / 2
Kv = Av + ev * (1 - sq**2) / (1 + sq**2)
Sv = ev * 2 * sq / (1 + sq**2)
assert sp.simplify(Sv**2 + Kv**2 - 2 * Av * Kv + 1) == 0
vals = {"S": Sv, "K": Kv, "Ki": 1 / Kv, "A": Av, "Ei": 1 / (Av**2 - 1)}
nv = sp.Rational(random.randint(1, 9), random.randint(1, 9))
vals.update(n=nv, ni=1 / nv)
for nm in ["I2"] + R.CONST2 + R.CONST3:
    vals[nm] = sp.Rational(random.randint(-9, 9), random.randint(1, 9))
w, v = sp.symbols("w v")
vals.update(w0=w, wi=1 / w, w1=v)


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm, ex in zip(R.NAMES, mon):
            if int(ex):
                t *= vals[nm] ** int(ex)
        e += t
    return sp.expand(e)


G1, XG1, G2 = (sp.Poly(sp.expand(tosym(f) * w**6), v, w) for f in (g1, Xg1, g2))


def res_top(P1, P2, shift):
    r = sp.Poly(sp.resultant(P1.as_expr(), P2.as_expr(), v), w)
    return r.degree() - shift, r.LC(), r


d1, lc1, r1 = res_top(G1, XG1, 6 * 3 + 6 * 2)        # Res is homogeneous of degree 3 in g1 and 2 in X g1
d2, lc2, r2 = res_top(G1, G2, 6 * 4 + 6 * 2)
f2t, f0t = -6 * ev**2 / Kv, -5 * nv * (Av**4 - 1) / Kv
h2t, h0t = 12 * ev**2 * Sv / Kv**2, -10 * nv * (Av**4 - 1) * Sv / Kv**2
q0t = -16 * (Av**4 - 1) * (3 - 5 * Av * Kv + 2 * Kv**2) / Kv**3
print(f"Res_v(g1, X g1) at the point: degree in w = {d1} (expected 13); top coefficient / [f2 (f2 h0 - f0 h2)^2] = "
      f"{sp.nsimplify(lc1 / (f2t * (f2t * h0t - f0t * h2t)**2))}")
print(f"Res_v(g1, g2)   at the point: degree in w = {d2} (expected 16); top coefficient / [f2^4 q0^2] = "
      f"{sp.nsimplify(lc2 / (f2t**4 * q0t**2))}")
ok &= d1 == 13 and d2 == 16 and abs(lc1 / (f2t * (f2t * h0t - f0t * h2t)**2)) == 1 and lc2 / (f2t**4 * q0t**2) == 1
print("T3:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
