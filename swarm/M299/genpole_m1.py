"""M299. Simple zero of K (m = 1) on the two families where the leading coefficients of all three rows vanish
(exploration; exact over Q(i), python-flint + sympy).

genpole_mixed.py, m = 1: [l^-4]Q2, [l^-5]C32, [l^-7]Q3 all contain (kap0^2 xi^2 + n^2)(kap0^2 (xi+1)^2 + n^2).
Family F1: n = i kap0 xi;  family F2: n = i kap0 (xi + 1)  (the signs -i are the conjugate families).
Parametrise by w = xi (F1) or w = xi + 1 (F2): kap0 = -i n / w.
    K = l (kap0 + kap1 l + kap2 l^2 + ...),   x = xi/l + x0 + x1 l + ...
Prints the first coefficients of Q2, C32, Q3 (factored) and the residues of p and Y.
usage: genpole_m1.py F1|F2 [PREC]
"""
import sys, time
sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/M299")
from flint import fmpq_mpoly_ctx, fmpq
import genpole_ser as GS
import cartesian as C
import sympy as sp

FAM = sys.argv[1] if len(sys.argv) > 1 else "F1"
PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 4
CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
KN = [f"kap{j}" for j in range(1, PREC + 1)]
XN = [f"x{j}" for j in range(PREC)]
CN = ["i", "w", "wi", "n", "ni", "I2"] + CONST2 + CONST3 + KN + XN
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
I, w, wi, n, ni = (g[s] for s in ("i", "w", "wi", "n", "ni"))
rel = [I * I + 1, w * wi - 1, n * ni - 1]


def cred(f):
    for _ in range(60):
        prev = f
        for r in rel:
            f = f % r
        if f == prev:
            return f
    raise RuntimeError("cred did not settle")


Ser = GS.make(cr, cred)
c1 = cr.constant(1)
delta = 0 if FAM == "F1" else 1
xi = w - delta
kap0 = cred(-I * n * wi)
ki0 = cred(I * w * ni)
assert cred(kap0 * ki0) == 1

sy = {s: sp.Symbol(s) for s in CN}
sy["i"] = sp.I
sy["wi"] = 1 / sy["w"]
sy["ni"] = 1 / sy["n"]


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.together(sp.expand(e))


t0 = time.time()
K = Ser(1, [kap0] + [g[s] for s in KN])
Kinv = K.inv(ki0)
x = Ser(-1, [xi] + [g[s] for s in XN])
p = x + (K.der() * Kinv).scale(cr.constant(fmpq(1, 2)))
inner = x.der() - x * x - (Ser.const(c1, PREC + 3) - Kinv * Kinv).scale(n * n)
Y = (K * inner).scale(ni * fmpq(1, 2))
print(f"family {FAM}: xi = w - {delta}, kap0 = -i n / w;  p = ({sp.factor(tosym(p.coeff(-1)))})/l + ...,"
      f"  Y = ({sp.factor(tosym(Y.coeff(Y.val)))}) l^{Y.val} + ...")
vals = {"K": K, "Ki": Kinv, "x": x, "nu": n, "ni": ni}
pj, tj = p, Y
for j in range(6):
    vals[f"P{j}"], vals[f"T{j}"] = pj, tj
    pj, tj = pj.der(), tj.der()
for nm in ["I2"] + CONST2 + CONST3:
    vals[nm] = g[nm]
R = C.raw(top=4, plateau=False)
out = {}
for nm in ("Q2", "C32", "Q3"):
    ser = GS.eval_raw(cr, cred, Ser, R[nm], C.names, vals, PREC)
    out[nm] = ser
    print(f"{nm}: series from l^{ser.val}, known to l^{ser.top()-1}  ({time.time()-t0:.1f} s)", flush=True)
FACTOR = 12        # factor (sympy, over Q(i)) only coefficients with at most this many terms: factoring is slow
for nm, ser in out.items():
    for j in range(len(ser.cf)):
        c = ser.cf[j]
        if c == 0:
            print(f"  {nm}[l^{ser.val + j}] = 0")
            continue
        dg = dict(zip(CN, c.degrees()))
        used = sorted(v for v, d in dg.items() if int(d) and v not in ("i", "wi", "ni"))
        txt = str(sp.factor(tosym(c), extension=sp.I)) if len(c) <= FACTOR else "(not factored)"
        print(f"  {nm}[l^{ser.val + j}]: {len(c)} terms; variables {used}\n      = {txt[:900]}")
