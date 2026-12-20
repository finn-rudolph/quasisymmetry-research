"""M299. The other natural place for general data: a simple pole of x with K regular (type alpha; exploration).

    K = K0 + K1 lambda + ...  (K0 != 0),     x = -1/lambda + x0 + x1 lambda + ...
(Riccati x' = x^2 + ... forces the residue -1.)  Then p = -1/lambda + ..., Y = y/lambda + ..., y = K0 x0 / n.
This is the type of M277's `helical` family (K, Y constant, x = sqrt(C) tan(sqrt(C) l)), which has x0 = 0.
Prints the lowest Laurent coefficients of the raw rows, factored.
usage: genpole_alpha.py PREC
"""
import sys, time
sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/M299")
from flint import fmpq_mpoly_ctx, fmpq
import genpole_ser as GS
import cartesian as C
import sympy as sp

PREC = int(sys.argv[1]) if len(sys.argv) > 1 else 5
CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
KN = [f"K{j}" for j in range(PREC + 1)]
XN = [f"x{j}" for j in range(PREC)]
CN = ["Ki0", "n", "ni", "I2"] + CONST2 + CONST3 + KN + XN
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
n, ni, Ki0 = g["n"], g["ni"], g["Ki0"]
rel = [g["K0"] * Ki0 - 1, n * ni - 1]


def cred(f):
    for _ in range(40):
        prev = f
        for r in rel:
            f = f % r
        if f == prev:
            return f


Ser = GS.make(cr, cred)
c0, c1 = cr.constant(0), cr.constant(1)
t0 = time.time()
K = Ser(0, [g[s] for s in KN])
Kinv = K.inv(Ki0)
x = Ser(-1, [cr.constant(-1)] + [g[s] for s in XN])
Kp = K.der().trim(0, PREC)
p = x.trim(-1, PREC) + (Kp * Kinv.trim(0, PREC)).scale(cr.constant(fmpq(1, 2)))
inner = x.der() - x * x - (Ser.const(c1, PREC + 1) - Kinv * Kinv).scale(n * n)
assert inner.coeff(-2) == 0
Y = (K * Ser(-1, [inner.coeff(-1 + j) for j in range(PREC)])).scale(ni * fmpq(1, 2))
assert Y.val == -1
vals = {"K": K.trim(0, PREC), "Ki": Kinv.trim(0, PREC), "x": x.trim(-1, PREC), "nu": n, "ni": ni}
pj, tj = p, Y
for j in range(6):
    vals[f"P{j}"], vals[f"T{j}"] = pj, tj
    pj, tj = pj.der(), tj.der()
for nm in ["I2"] + CONST2 + CONST3:
    vals[nm] = g[nm]
r = C.raw(top=4, plateau=False)
out = {nm: GS.eval_raw(cr, cred, Ser, r[nm], C.names, vals, PREC) for nm in ("Q2", "C32", "Q3")}
sy = {s: sp.Symbol(s) for s in CN}
sy["Ki0"] = 1 / sy["K0"]
sy["ni"] = 1 / sy["n"]


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return e


print("y = residue of Y =", sp.factor(tosym(Y.cf[0])), f"({time.time()-t0:.1f} s)")
for nm, ser in out.items():
    first = next((ser.val + j for j, c in enumerate(ser.cf) if c != 0), None)
    print(f"{nm}: monomial valuation {ser.val}, first non-zero coefficient at l^{first}, known up to l^{ser.top()-1}")
for j in range(PREC):
    for nm, ser in out.items():
        if j >= len(ser.cf):
            continue
        c = ser.cf[j]
        if c == 0:
            print(f"  {nm}[l^{ser.val+j}] = 0")
            continue
        dg = dict(zip(CN, c.degrees()))
        used = {v: int(d) for v, d in dg.items() if d and v not in ("n", "ni", "Ki0")}
        txt = str(sp.factor(tosym(c))) if len(c) <= 80 else "(not factored)"
        print(f"  {nm}[l^{ser.val+j}]: {len(c)} terms, degrees {used}\n      = {txt[:700]}")

# ---- the first-order identities at a type-alpha pole (exact) ----
K0, x0, ns = sy["K0"], sy["x0"], sy["n"]
yv = K0 * x0 / ns
q2m3 = tosym(out["Q2"].coeff(-3))
c32m5 = tosym(out["C32"].coeff(-5))
q3m7 = tosym(out["Q3"].coeff(-7))
id1 = sp.simplify(c32m5 - (5 * K0 / (4 * ns)) * q2m3 + 9 * yv * (1 + yv**2))
id2 = sp.simplify(q3m7 + (3 * K0 / ns**2) * q2m3 - 54 * yv * (1 + yv**2) / ns)
print("\nidentity  [l^-5]C32 = (5 K0/(4n)) [l^-3]Q2 - 9 y (1+y^2):  difference =", id1)
print("identity  [l^-7]Q3  = -(3 K0/n^2) [l^-3]Q2 + (54/n) y (1+y^2):  difference =", id2)
print("on y = 0 (x0 = 0):  [l^-3]Q2 =", sp.factor(q2m3.subs(x0, 0)))
print("genpole_alpha:", "PASS" if id1 == 0 and id2 == 0 else "FAIL")
