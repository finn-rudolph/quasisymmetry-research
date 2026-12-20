"""M299 referee. Step T3 (Lemma 2.1, Lemma 2.2) re-done on X87's stratum rows (review/x87_stratum.pkl), own code.

Ring (lex): S L ni wi Ei k nu A w0 w1 w2 w3 w4 + constants, rules
   S^2 + k^4 - 2 A k^2 + 1,  L k - 1,  ni nu - 1,  wi w0 - 1,  Ei (A^2 - 1) - 1   (coprime leading monomials).
Q2 = (8/3) e^2 w0 w2 + R2  ->  F = -(3/8) Ei wi R2.   g1 = C32 | w2=F, w3=X F, w4=X^2 F;  Xg1.
Report: degrees in v=w1, the w-degrees (exponent of w0 minus exponent of wi) of every coefficient, their tops,
the weight bounds 4-3j/2 (g1) and 5-3j/2 (Xg1), and the top coefficient of Res_v.  Then one full resultant at a
rational point (A, K, S, n, constants rational) with sympy: degree in w.
"""
import sys, pickle, random, time
from flint import fmpq_mpoly_ctx, fmpq
import sympy as sp

t0 = time.time()
CONSTS = "b20 b11 b02 pp c30 c21 c12 c03 j2 I2 I4".split()
NAMES = ["S", "L", "ni", "wi", "Ei", "k", "nu", "A"] + [f"w{j}" for j in range(6)] + CONSTS
ctx = fmpq_mpoly_ctx.get(NAMES, "lex")
G = dict(zip(NAMES, ctx.gens()))
S, L, ni, wi, Ei, k, nu, A = (G[s] for s in NAMES[:8])
W = [G[f"w{j}"] for j in range(6)]
RULES = [S * S + k**4 - 2 * A * k**2 + 1, L * k - 1, ni * nu - 1, wi * W[0] - 1, Ei * (A * A - 1) - 1]
zero = ctx.constant(0)


def red(f):
    while True:
        prev = f
        for r in RULES:
            f = divmod(f, r)[1]
        if f == prev:
            return f


d = pickle.load(open("swarm/M299/review/x87_stratum.pkl", "rb"))


def load(nm):
    names, dct = d[nm]
    out = {}
    for mon, cf in dct.items():
        e = [0] * len(NAMES)
        for v, ex in zip(names, mon):
            if int(ex):
                e[NAMES.index(v)] = int(ex)
        out[tuple(e)] = cf
    return red(ctx.from_dict(out))


Q2, C32, Q3 = load("Q2"), load("C32"), load("Q3")


def coeffs(f, var):
    i = NAMES.index(var)
    out = {}
    for mon, cf in f.to_dict().items():
        m = list(mon)
        dg = m[i]
        m[i] = 0
        out.setdefault(dg, {})[tuple(m)] = cf
    return {dg: ctx.from_dict(dd) for dg, dd in out.items()}


c2 = coeffs(Q2, "w2")
assert set(c2) == {0, 1}
e2 = A * A - 1
assert red(c2[1] - fmpq(8, 3) * e2 * W[0]) == 0, c2[1]
print("Q2 linear in w2 with coefficient (8/3) e^2 w0: OK")
F = red(-fmpq(3, 8) * Ei * wi * c2[0])
u2 = W[0] + nu
RATE = {"k": -S * u2 * L, "L": S * u2 * L**3, "S": 2 * (k**2 - A) * u2, "w0": W[1], "w1": F, "wi": -wi * wi * W[1]}


def X(f):
    dg = dict(zip(NAMES, f.degrees()))
    for v in ("w2", "w3", "w4", "w5"):
        assert dg[v] == 0
    return red(sum((f.derivative(v) * rt for v, rt in RATE.items() if dg[v] > 0), zero))


F1 = X(F)
F2 = X(F1)
F3 = X(F2)


def reduce_flow(f):
    """substitute w2..w5 by F, XF, X^2F, X^3F"""
    out = zero
    subs = {2: F, 3: F1, 4: F2, 5: F3}
    for mon, cf in f.to_dict().items():
        t = ctx.constant(cf)
        m = list(mon)
        for j in (2, 3, 4, 5):
            ex = m[NAMES.index(f"w{j}")]
            m[NAMES.index(f"w{j}")] = 0
            if ex:
                t = t * subs[j] ** ex
        out += t * ctx.from_dict({tuple(m): 1})
    return red(out)


g1 = reduce_flow(C32)
Xg1 = X(g1)
print(f"g1: {len(g1)} terms; Xg1: {len(Xg1)} terms  ({time.time()-t0:.1f} s)", flush=True)


def wdeg_split(f):
    """dict wdeg -> coefficient (w0, wi removed)"""
    i0, ii = NAMES.index("w0"), NAMES.index("wi")
    out = {}
    for mon, cf in f.to_dict().items():
        m = list(mon)
        dgw = m[i0] - m[ii]
        m[i0] = m[ii] = 0
        out.setdefault(dgw, {})[tuple(m)] = cf
    return {dg: ctx.from_dict(dd) for dg, dd in out.items()}


def report(name, f, bound):
    cv = coeffs(f, "w1")
    print(f"{name}: degree in v = {max(cv)}", flush=True)
    tops = {}
    for j in sorted(cv):
        sp_ = wdeg_split(cv[j])
        top = max(sp_)
        tops[j] = (top, sp_[top])
        ok = top <= bound(j)
        print(f"   v^{j}: w-degree {top}  (bound {bound(j)})  {'OK' if ok else 'VIOLATED'}  top coeff = {sp_[top]}",
              flush=True)
    return tops


tf = report("g1", g1, lambda j: 4 - fmpq(3, 2) * j)
th = report("Xg1", Xg1, lambda j: 5 - fmpq(3, 2) * j)
# top coefficient of the resultant: +- f2^ (f2^ h0^ - f0^ h2^)^2 when the bounds are attained exactly at f2,f0,h2,h0
f2h, f0h, h2h, h0h = tf[2][1], tf[0][1], th[2][1], th[0][1]
assert tf[2][0] == 1 and tf[0][0] == 4 and th[2][0] == 2 and th[0][0] == 5
cmb = red(f2h * h0h - f0h * h2h)
print("f2^ h0^ - f0^ h2^ =", cmb)
print("check = 120 e^2 n (A^4-1) S / K^3 :", red(cmb - 120 * e2 * nu * (A**4 - 1) * S * L**6) == 0)
print(f"T3 symbolic part done ({time.time()-t0:.1f} s)", flush=True)

# One full resultant at a rational point: A=(t+1/t)/2, e=(t-1/t)/2, K = A + e c, S = e s, (c,s) Pythagorean
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
t = sp.Rational(random.randint(2, 9), random.randint(1, 1)) + sp.Rational(1, 3)
Av, ev = (t + 1 / t) / 2, (t - 1 / t) / 2
m_ = sp.Rational(random.randint(1, 7), random.randint(8, 13))
cs, sn = (1 - m_**2) / (1 + m_**2), 2 * m_ / (1 + m_**2)
Kv, Sv = Av + ev * cs, ev * sn
kv = sp.sqrt(Kv)
vals = {"A": Av, "S": Sv, "nu": sp.Rational(random.randint(1, 9), random.randint(1, 9))}
for c in CONSTS:
    vals[c] = sp.Rational(random.randint(-9, 9), random.randint(1, 9))
w, v = sp.symbols("w v")


def to_sym(f):
    acc = 0
    for mon, cf in f.to_dict().items():
        tt = sp.Rational(int(cf.p), int(cf.q))
        for nm, ex in zip(NAMES, mon):
            ex = int(ex)
            if not ex:
                continue
            if nm == "k":
                tt *= Kv ** sp.Rational(ex, 2)
            elif nm == "L":
                tt *= Kv ** sp.Rational(-ex, 2)
            elif nm == "ni":
                tt *= 1 / vals["nu"] ** ex
            elif nm == "Ei":
                tt *= 1 / (Av**2 - 1) ** ex
            elif nm == "wi":
                tt *= w ** (-ex)
            elif nm == "w0":
                tt *= w**ex
            elif nm == "w1":
                tt *= v**ex
            else:
                tt *= vals[nm] ** ex
        acc += tt
    return sp.expand(acc)


# check that k appears in even powers only (so the point is rational)
P1 = sp.expand(to_sym(g1) * w**12)
P2 = sp.expand(to_sym(Xg1) * w**12)
assert all(cf.is_rational for cf in sp.Poly(P1, w, v).coeffs())
Rs = sp.resultant(sp.Poly(P1, v), sp.Poly(P2, v))  # in w (times w^(12*5) shift)
Rp = sp.Poly(sp.expand(Rs), w)
# P1 has formal v-degree 2, P2 formal 3; the shift: resultant scales by (w^12)^3 * (w^12)^2 = w^60
print("full resultant at a rational point: degree in w after removing the shift w^60 =", Rp.degree() - 60,
      f"({time.time()-t0:.1f} s)")
