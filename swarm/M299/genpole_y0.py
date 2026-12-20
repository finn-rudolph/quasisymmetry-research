"""M299. The general curvature pole on the surviving branch y = 0 (exploration, exact polynomials).

K = lambda^-2 (-4 + kap1 lambda + kap2 lambda^2 + ...),  x = x0 + (x0^2+n^2) lambda + (x0^3+n^2 x0) lambda^2 + x3 lambda^3 + ...
(so Y is regular at the pole).  Prints, for each relative order r, which Laurent coefficients and constants occur in
[l^(r-4)]Q2, [l^(r-8)]C32, [l^(r-9)]Q3 and how the three depend on each other.
usage: genpole_y0.py PREC
"""
import sys, time
sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/M299")
from flint import fmpq_mpoly_ctx, fmpq

PREC = int(sys.argv[1])
CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
KN = [f"kap{j}" for j in range(1, PREC)]
XN = ["x0"] + [f"x{j}" for j in range(3, PREC + 2)]
CN = ["n", "ni", "I2"] + CONST2 + CONST3 + KN + XN
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
c0, c1 = cr.constant(0), cr.constant(1)
n, ni = g["n"], g["ni"]


def cred(f):
    return f % (n * ni - 1)


import genpole_ser as GS      # the series class, parametrised by (cr, cred)
Ser = GS.make(cr, cred)


def build():
    K = Ser(-2, [cr.constant(-4)] + [g[s] for s in KN])
    Kinv = K.inv(cr.constant(fmpq(-1, 4)))
    x0 = g["x0"]
    xs = [x0, x0**2 + n * n, x0**3 + n * n * x0] + [g[f"x{j}"] for j in range(3, PREC + 2)]
    x = Ser(0, xs)
    p = (x + (K.der() * Kinv).scale(cr.constant(fmpq(1, 2)))).trim(-1, PREC)
    inner = x.der() - x * x - (Ser.const(c1, PREC + 2) - (Kinv * Kinv).trim(0, PREC + 2)).scale(n * n)
    assert inner.coeff(0) == 0 and inner.coeff(1) == 0, "x1, x2 conditions"
    Y = (K * Ser(2, [inner.coeff(2 + j) for j in range(PREC - 1)])).scale(ni * fmpq(1, 2))
    assert Y.val == 0
    return K, Kinv, x.trim(0, PREC), p, Y


def main():
    import cartesian as C
    t0 = time.time()
    r = C.raw(top=4, plateau=False)
    K, Kinv, x, p, Y = build()
    vals = {"K": K, "Ki": Kinv, "x": x, "nu": n, "ni": ni}
    pj, tj = p, Y
    for j in range(6):
        vals[f"P{j}"], vals[f"T{j}"] = pj, tj
        pj, tj = pj.der(), tj.der()
    for nm in ["I2"] + CONST2 + CONST3:
        vals[nm] = g[nm]
    out = {}
    for nm in ("Q2", "C32", "Q3"):
        out[nm] = GS.eval_raw(cr, cred, Ser, r[nm], C.names, vals, PREC)
        print(f"{nm}: known up to l^{out[nm].top()-1}  ({time.time()-t0:.1f} s)", flush=True)
    return out


if __name__ == "__main__":
    out = main()
    base = {"Q2": -4, "C32": -8, "Q3": -9}
    for r in range(PREC - 1):
        print(f"relative order {r}:")
        for nm in ("Q2", "C32", "Q3"):
            if base[nm] + r >= out[nm].top():
                continue
            c = out[nm].coeff(base[nm] + r)
            if c == 0:
                print(f"   {nm}: 0")
                continue
            dg = dict(zip(CN, c.degrees()))
            used = {v: int(d) for v, d in dg.items() if d and (v.startswith("kap") or v.startswith("x"))}
            cst = [v for v, d in dg.items() if d and not (v.startswith("kap") or v.startswith("x")) and v not in ("n", "ni")]
            print(f"   {nm}: {len(c)} terms; degrees in Laurent coefficients {used}; constants {cst}")
