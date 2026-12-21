"""M299. The pole test OFF the stratum: a simple pole of the curvature for general particular-branch data.

Two free functions.  Ansatz at lambda = l - l0 -> 0 (type beta: k has a simple pole, x is regular):
    K = lambda^-2 (kap0 + kap1 lambda + ...),      x = x0 + x1 lambda + x2 lambda^2 + ...
Riccati defines p = x + K'/(2K) = -1/lambda + ...,  Y = K/(2n) (x' - x^2 - n^2 (1 - K^-2)).
Y = O(1/lambda) needs x1 = x0^2 + n^2; then Y = y/lambda + ..., y = kap0 (x2 - x0 x1)/n.
The raw rows Q2, C32, Q3 of X162 are expanded with all coefficients symbolic (python-flint, exact).

usage: genpole.py PREC [show] [gb PRIME [guard]]
  show: print the lowest coefficients (factored with sympy when small)
  gb:   msolve unit-ideal tests mod PRIME on the c-free coefficients:
        guard 'y'   adds y != 0       (is y = 0 forced?)
        guard 'none' no guard beyond kap0 != 0, n != 0
"""
import sys, time
sys.path.insert(0, "swarm/X162")
from flint import fmpq_mpoly_ctx, fmpq

PREC = int(sys.argv[1])
ARGS = sys.argv[2:]
CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
KN = [f"kap{j}" for j in range(PREC)]
XN = ["x0"] + [f"x{j}" for j in range(2, PREC + 2)]
CN = ["ki0", "n", "ni", "I2"] + CONST2 + CONST3 + KN + XN
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
c0, c1 = cr.constant(0), cr.constant(1)
n, ni, ki0 = g["n"], g["ni"], g["ki0"]
CREL = [g["kap0"] * ki0 - 1, n * ni - 1]


def cred(f):
    for _ in range(50):
        prev = f
        for r in CREL:
            f = f % r
        if f == prev:
            return f
    raise RuntimeError


class Ser:
    __slots__ = ("val", "cf")

    def __init__(self, val, cf):
        self.val, self.cf = val, list(cf)

    @staticmethod
    def const(x, prec):
        return Ser(0, [x] + [c0] * (prec - 1))

    def __add__(self, o):
        v = min(self.val, o.val)
        top = min(self.val + len(self.cf), o.val + len(o.cf))
        out = [c0] * (top - v)
        for s_ in (self, o):
            for j, x in enumerate(s_.cf):
                if s_.val + j < top:
                    out[s_.val + j - v] = out[s_.val + j - v] + x
        return Ser(v, out)

    def scale(self, x):
        return Ser(self.val, [cred(x * y) for y in self.cf])

    def __sub__(self, o):
        return self + o.scale(cr.constant(-1))

    def __mul__(self, o):
        prec = min(len(self.cf), len(o.cf))
        out = [c0] * prec
        for j, x in enumerate(self.cf[:prec]):
            if x == 0:
                continue
            for m in range(prec - j):
                y = o.cf[m]
                if y != 0:
                    out[j + m] = out[j + m] + x * y
        return Ser(self.val + o.val, [cred(z) for z in out])

    def der(self):
        return Ser(self.val - 1, [(self.val + j) * x for j, x in enumerate(self.cf)])

    def inv(self, lead_inv):
        prec = len(self.cf)
        out = [c0] * prec
        out[0] = lead_inv
        for m in range(1, prec):
            s_ = c0
            for j in range(1, m + 1):
                s_ = s_ + self.cf[j] * out[m - j]
            out[m] = cred(-s_ * lead_inv)
        return Ser(-self.val, out)

    def coeff(self, power):
        j = power - self.val
        if j < 0:
            return c0
        assert j < len(self.cf), f"coefficient l^{power} beyond precision"
        return self.cf[j]

    def top(self):
        return self.val + len(self.cf)

    def trim(self, val, prec):
        return Ser(val, [self.coeff(val + j) for j in range(prec)])


def build():
    K = Ser(-2, [g[s] for s in KN])
    Kinv = K.inv(ki0)                                  # val 2
    x1 = g["x0"] ** 2 + n * n
    xs = [g["x0"], x1] + [g[f"x{j}"] for j in range(2, PREC + 2)]
    x = Ser(0, xs)                                     # PREC + 2 coefficients
    p = x + (K.der() * Kinv).scale(cr.constant(fmpq(1, 2)))
    p = p.trim(-1, PREC)
    inner = x.der() - x * x - (Ser.const(c1, PREC + 2) - (Kinv * Kinv).trim(0, PREC + 2)).scale(n * n)
    assert inner.coeff(0) == 0, "x1 condition"
    inner = Ser(1, [inner.coeff(1 + j) for j in range(PREC)])
    Y = (K * inner).scale(ni * fmpq(1, 2))
    assert Y.val == -1
    xt = x.trim(0, PREC)
    return K, Kinv, xt, p, Y


def eval_raw(name, f, cn, vals, prec):
    acc = None
    cache = {}
    for mon, cf in f.to_dict().items():
        coef = cr.constant(fmpq(int(cf.p), int(cf.q)))
        md = {v: int(ex) for v, ex in zip(cn, mon) if int(ex)}
        kpow = md.pop("k", 0) - md.pop("ki", 0)
        assert kpow % 2 == 0
        if kpow > 0:
            md["K"] = kpow // 2
        elif kpow < 0:
            md["Ki"] = -kpow // 2
        ser = None
        for v, ex in md.items():
            val = vals[v]
            if isinstance(val, Ser):
                key = (v, ex)
                if key not in cache:
                    pw = val
                    for _ in range(ex - 1):
                        pw = pw * val
                    cache[key] = pw
                ser = cache[key] if ser is None else ser * cache[key]
            else:
                coef = coef * val ** ex
        coef = cred(coef)
        term = Ser.const(coef, prec) if ser is None else ser.scale(coef)
        acc = term if acc is None else acc + term
    return acc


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
        out[nm] = eval_raw(nm, r[nm], C.names, vals, PREC)
        lowest = next((out[nm].val + j for j, c in enumerate(out[nm].cf) if c != 0), None)
        print(f"{nm}: monomial valuation {out[nm].val}, first non-zero coefficient at l^{lowest}, known up to "
              f"l^{out[nm].top()-1}  ({time.time()-t0:.1f} s)", flush=True)
    return out, Y, p


if __name__ == "__main__":
    out, Y, p = main()
    yres = Y.cf[0]                      # residue y of Y
    print("y = residue of Y =", yres)
    E = {}
    for nm, ser in out.items():
        for j, c in enumerate(ser.cf):
            if c != 0:
                E[(nm, ser.val + j)] = c
    for key, c in sorted(E.items(), key=lambda kv: (kv[0][1] - {"Q2": -4, "C32": -8, "Q3": -9}[kv[0][0]], kv[0][0])):
        used = [v for v, d in zip(CN, c.degrees()) if d]
        print(f"  {key[0]}[l^{key[1]}]: {len(c)} terms, variables {used}")
    if "show" in ARGS:
        import sympy as sp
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
            return e
        print("y =", sp.factor(tosym(yres)))
        for key, c in E.items():
            if len(c) <= 60:
                print(f"{key[0]}[l^{key[1]}] =", sp.factor(tosym(c)))
    if "gb" in ARGS:
        from qslib import msolve
        i = ARGS.index("gb")
        prime = int(ARGS[i + 1])
        guard = ARGS[i + 2] if len(ARGS) > i + 2 else "y"
        cfree = [c for (nm, o), c in E.items() if (nm == "Q2") or (nm == "C32" and o <= -3) or (nm == "Q3" and o <= -3)]
        polys = cfree + CREL
        guards = [yres] if guard == "y" else []
        order = [s for s in reversed(XN)] + [s for s in reversed(KN)] + CONST2 + ["I2", "n", "ni", "ki0"]
        path = f"scratch/M299/genpole_P{PREC}_{guard}_p{prime}.ms"
        info = msolve.write_input(path, polys, prime, variables=order, guards=guards)
        print("input", path, "sha256", info.sha256, "polys", info.n_polys, flush=True)
        run = msolve.run_msolve(path, timeout=1500, mode="g2", threads=2, linalg=44, max_rss_gb=2.5,
                                executable="/usr/bin/msolve")
        print(run.summary())
        ans = run.answer
        if not ans.ok:
            print("NO ANSWER:", ans.reason)
            sys.exit(3)
        if ans.is_unit:
            print(f"RESULT genpole PREC={PREC} guard={guard}: UNIT ideal mod {prime}")
        else:
            lm = ans.leading_monomials()
            print(f"RESULT genpole PREC={PREC} guard={guard}: not unit; basis {len(ans.basis)}; vdim {ans.vdim()}")
            print("leading monomials:", lm[:40])
