"""M299. Places of general particular-branch data where x has a simple pole of residue xi NOT in {0, -1}
(exploration; exact, python-flint + sympy).

    K = lambda^m (kap0 + kap1 lambda + ...),  kap0 != 0,   x = lambda^-1 (xi + x1 lambda + ...),
Riccati: Y = K/(2n) (x' - x^2 - n^2 (1 - K^-2)) = -kap0 xi (1+xi)/(2n) lambda^(m-2) + ...   (for m <= 1).
For each m in the list, prints the first coefficient of Q2, C32, Q3 that is not identically zero (factored), and
the common roots in xi of the leading coefficients of Q2 and C32 (resp. Q3), with xi (1+xi) != 0.
By hand (NOTES): [l^(2m-6)]Q2 = (Y_lead^2/3) (2 xi^2 + (46 - 22 m) xi + 8 (m-2)(m-5)), i.e. for m = -2
xi^2 + 45 xi + 112 = 0.
usage: genpole_mixed.py m1,m2,...  [PREC]
"""
import sys, time
sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/M299")
from flint import fmpq_mpoly_ctx, fmpq
import genpole_ser as GS
import cartesian as C
import sympy as sp

MS = [int(s) for s in sys.argv[1].split(",")] if len(sys.argv) > 1 else [-2]
PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 3
CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
KN = [f"kap{j}" for j in range(PREC + 1)]
XN = [f"x{j}" for j in range(1, PREC + 1)]
CN = ["xi", "ki0", "n", "ni", "I2"] + CONST2 + CONST3 + KN + XN
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
n, ni, ki0, xi = g["n"], g["ni"], g["ki0"], g["xi"]
rel = [g["kap0"] * ki0 - 1, n * ni - 1]


def cred(f):
    for _ in range(40):
        prev = f
        for r in rel:
            f = f % r
        if f == prev:
            return f
    raise RuntimeError("cred did not settle")


Ser = GS.make(cr, cred)
c0, c1 = cr.constant(0), cr.constant(1)
sy = {s: sp.Symbol(s) for s in CN}
sy["ki0"] = 1 / sy["kap0"]
sy["ni"] = 1 / sy["n"]


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.together(e)


R = C.raw(top=4, plateau=False)


def run(m):
    t0 = time.time()
    K = Ser(m, [g[s] for s in KN])
    Kinv = K.inv(ki0)
    x = Ser(-1, [xi] + [g[s] for s in XN])
    p = x + (K.der() * Kinv).scale(cr.constant(fmpq(1, 2)))
    inner = x.der() - x * x - (Ser.const(c1, PREC + 3) - Kinv * Kinv).scale(n * n)
    Y = (K * inner).scale(ni * fmpq(1, 2))
    lead = tosym(Y.coeff(Y.val))       # m <= 1: valuation m - 2; m = 2: valuation -m (the n^2 K^-2 term)
    vals = {"K": K, "Ki": Kinv, "x": x, "nu": n, "ni": ni}
    pj, tj = p, Y
    for j in range(6):
        vals[f"P{j}"], vals[f"T{j}"] = pj, tj
        pj, tj = pj.der(), tj.der()
    for nm in ["I2"] + CONST2 + CONST3:
        vals[nm] = g[nm]
    print(f"\n=== m = {m}: K ~ kap0 l^{m}, x ~ xi/l, Y = ({sp.factor(lead)}) l^{Y.val} + ...")
    leads = {}
    for nm in ("Q2", "C32", "Q3"):
        ser = GS.eval_raw(cr, cred, Ser, R[nm], C.names, vals, PREC)
        first = next((ser.val + j for j, c in enumerate(ser.cf) if c != 0), None)
        if first is None:
            print(f"  {nm}: all known coefficients vanish (up to l^{ser.top()-1})")
            continue
        c = tosym(ser.coeff(first))
        fc = sp.factor(c)
        used = sorted(str(s) for s in c.free_symbols)
        print(f"  {nm}: first non-zero coefficient at l^{first} (series known to l^{ser.top()-1}); variables {used}")
        print(f"      = {str(fc)[:900]}")
        leads[nm] = (first, c)
    print(f"  ({time.time()-t0:.1f} s)")
    # common roots in xi of the leading coefficients, away from xi (1+xi) = 0
    X = sy["xi"]
    if "Q2" in leads:
        fq = sp.factor_list(sp.numer(sp.together(leads["Q2"][1])))
        polys = [f for f, e in fq[1] if f.has(X) and sp.Poly(f, X).degree() > 0 and f not in (X, X + 1)]
        print("  Q2 leading factors in xi (without xi, 1+xi):", polys)
        for other in ("C32", "Q3"):
            if other not in leads:
                continue
            fo = sp.numer(sp.together(leads[other][1]))
            for f in polys:
                if f.free_symbols - {X}:
                    print(f"   {other}: factor {f} has other variables; resultant not taken")
                    continue
                r = sp.resultant(f, fo, X)
                print(f"   Res_xi({f}, lead {other}) = {sp.factor(r)}")
    return leads


if __name__ == "__main__":
    for m in MS:
        run(m)
