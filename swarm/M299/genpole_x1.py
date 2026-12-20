"""M299. Hypothesis check for Proposition G: at a double pole of K with x regular, Q2 forces Y = O(1/lambda).

K = lambda^-2 (kap0 + kap1 lambda + ...), x = x0 + x1 lambda + ... with x1 FREE.  Then Y = Y2/lambda^2 + ...,
Y2 = kap0 (x1 - x0^2 - n^2)/(2n), and the lowest coefficient of the raw Q2 is [lambda^-6] Q2 = 16 Y2^2.
"""
import sys
sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/M299")
from flint import fmpq_mpoly_ctx, fmpq
import genpole_ser as GS
import cartesian as C

PREC = 3
CN = ["ki0", "n", "ni", "I2", "b20", "b11", "b02", "pp"] + [f"kap{j}" for j in range(PREC)] + [f"x{j}" for j in range(PREC + 2)]
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
n, ni, ki0 = g["n"], g["ni"], g["ki0"]
rel = [g["kap0"] * ki0 - 1, n * ni - 1]


def cred(f):
    for _ in range(40):
        prev = f
        for r in rel:
            f = f % r
        if f == prev:
            return f


Ser = GS.make(cr, cred)
c1 = cr.constant(1)
K = Ser(-2, [g[f"kap{j}"] for j in range(PREC)])
Kinv = K.inv(ki0)
x = Ser(0, [g[f"x{j}"] for j in range(PREC + 2)])
p = (x + (K.der() * Kinv).scale(cr.constant(fmpq(1, 2)))).trim(-1, PREC)
inner = x.der() - x * x - (Ser.const(c1, PREC + 2) - (Kinv * Kinv).trim(0, PREC + 2)).scale(n * n)
Y = (K * Ser(0, [inner.coeff(j) for j in range(PREC)])).scale(ni * fmpq(1, 2))
assert Y.val == -2
vals = {"K": K, "Ki": Kinv, "x": x.trim(0, PREC), "nu": n, "ni": ni}
pj, tj = p, Y
for j in range(3):
    vals[f"P{j}"], vals[f"T{j}"] = pj, tj
    pj, tj = pj.der(), tj.der()
for nm in ["I2", "b20", "b11", "b02", "pp"]:
    vals[nm] = g[nm]
r = C.raw(top=4, plateau=False)
q2 = GS.eval_raw(cr, cred, Ser, r["Q2"], C.names, vals, PREC)
Y2 = Y.cf[0]
lead = q2.coeff(-6)
print("valuation of Q2:", q2.val, "| [lambda^-6] Q2 - 16 Y2^2 =", cred(lead - 16 * Y2 * Y2))
print("Y2 =", Y2)
ok = q2.val == -6 and cred(lead - 16 * Y2 * Y2) == 0
print("genpole_x1:", "PASS (Q2 forces Y2 = 0, i.e. x1 = x0^2 + n^2)" if ok else "FAIL")
sys.exit(0 if ok else 1)
