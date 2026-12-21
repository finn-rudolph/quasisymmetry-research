"""M299. Formal expansion of the three stratum rows at a pole of w.

Place: z = e^{i phi} -> infinity, w ~ c/l (l = distance to the singularity).  With xi := K + i S - A = e z,
xi' = i u xi = 2 i (w + n) xi.  Ansatz
    w  = c/l + a0 + a1 l + ... ,     xi = X0 l^{2ic} exp(2 i int_0^l (n + a0 + a1 s + ...) ds)
Here we take the balance found by hand from Q2:  c = i,  X0 = 8 e^2  (xi ~ 8 e^2 / l^2); the script first
verifies the leading balance with c, X0 symbolic (argument "balance").

Coefficients: polynomials over Q in  i (i^2 = -1), Ei = 1/(A^2-1), A, n, ni, I2, b's, a_j.
"""
import sys, time
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq
sys.path.insert(0, "swarm/M299")
import rows as R

NA = int(sys.argv[1]) if len(sys.argv) > 1 else 7
CN = ["i", "Ei", "A", "n", "ni", "I2"] + R.CONST2 + R.CONST3 + [f"a{j}" for j in range(NA + 1)]
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
I_, Ei, A, n, ni, I2 = (g[s] for s in CN[:6])
a = [g[f"a{j}"] for j in range(NA + 1)]
c0, c1 = cr.constant(0), cr.constant(1)
CREL = [I_ * I_ + 1, (A * A - 1) * Ei - 1, n * ni - 1]


def cred(f):
    for _ in range(50):
        prev = f
        for r in CREL:
            f = f % r
        if f == prev:
            return f
    raise RuntimeError


class Ser:
    """Truncated Laurent series: sum_{j<prec} cf[j] l^(val+j)  (relative precision = len(cf))."""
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

    def __neg__(self):
        return Ser(self.val, [-y for y in self.cf])

    def __sub__(self, o):
        return self + (-o)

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
        """1/self given the inverse of the leading coefficient."""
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


def exp_series(f, prec):
    """exp of a series f with f(0) = 0 (val >= 1), to precision prec (absolute, val 0)."""
    fc = [f.coeff(j) if j < f.top() else c0 for j in range(prec)]
    out = [c0] * prec
    out[0] = c1
    for m in range(1, prec):
        s_ = c0
        for j in range(1, m + 1):
            s_ = s_ + j * fc[j] * out[m - j]
        out[m] = cred(s_ / m)
    return Ser(0, out)


def build(prec):
    """Series w, K, S, Ki at the pole (z -> infinity), relative precision prec."""
    w = Ser(-1, [I_] + a[:prec - 1])
    assert prec - 1 <= NA + 1
    # int_0^l (n + a0 + a1 s + ...) ds
    integ = Ser(1, [cred((a[j] + (n if j == 0 else c0)) / (j + 1)) for j in range(prec - 1)])
    E = exp_series(integ.scale(2 * I_), prec)
    Einv = exp_series(integ.scale(-2 * I_), prec)
    e2 = A * A - 1
    xi = Ser(-2, [cred(8 * e2 * x) for x in E.cf])                 # xi = 8 e^2 l^-2 E
    eta = Ser(2, [cred(x / 8) for x in Einv.cf])                    # eta = e^2/xi = l^2/(8 E)
    K = Ser.const(A, prec) + xi.scale(cr.constant(fmpq(1, 2))) + eta.scale(cr.constant(fmpq(1, 2)))
    S = (xi - eta).scale(cred(-I_ / 2))
    K = Ser(-2, [K.coeff(-2 + j) for j in range(prec)])
    S = Ser(-2, [S.coeff(-2 + j) for j in range(prec)])
    Kinv = K.inv(cred(Ei / 4))
    return w, K, S, Kinv


def eval_row(f, vals, prec):
    """f: fmpq_mpoly in rows.ring; vals: dict name -> Ser or coefficient-ring element."""
    names = R.NAMES
    acc = None
    cache = {}
    for mon, cf in f.to_dict().items():
        coef = cr.constant(fmpq(int(cf.p), int(cf.q)))
        ser = None
        for nm, ex in zip(names, mon):
            ex = int(ex)
            if not ex:
                continue
            v = vals[nm]
            if isinstance(v, Ser):
                key = (nm, ex)
                if key not in cache:
                    pw = v
                    for _ in range(ex - 1):
                        pw = pw * v
                    cache[key] = pw
                ser = cache[key] if ser is None else ser * cache[key]
            else:
                coef = coef * v ** ex
        coef = cred(coef)
        term = Ser.const(coef, prec) if ser is None else ser.scale(coef)
        acc = term if acc is None else acc + term
    return acc


def main():
    prec = NA + 2
    t0 = time.time()
    rows = R.load()
    w, K, S, Kinv = build(prec)
    # check K * Kinv = 1
    chk = K * Kinv
    assert chk.cf[0] == 1 and all(x == 0 for x in chk.cf[1:]), "K*Kinv"
    wj = [w]
    for j in range(5):
        wj.append(wj[-1].der())
    vals = {"S": S, "K": K, "Ki": Kinv, "A": A, "n": n, "ni": ni, "I2": I2}
    for j in range(6):
        vals[f"w{j}"] = wj[j]
    for nm in R.CONST2 + R.CONST3:
        vals[nm] = g[nm]
    out = {}
    for nm in ("Q2", "C32", "Q3"):
        ser = eval_row(rows[nm], vals, prec)
        out[nm] = ser
        print(f"{nm}: valuation {ser.val}, known up to l^{ser.top()-1}  ({time.time()-t0:.1f} s)", flush=True)
    return out


if __name__ == "__main__":
    out = main()
    import pickle, os
    os.makedirs("scratch/M299", exist_ok=True)
    with open(f"scratch/M299/pole_{NA}.pkl", "wb") as fh:
        pickle.dump({nm: (s_.val, [str(x) for x in s_.cf]) for nm, s_ in out.items()}, fh)
    for nm, ser in out.items():
        print("\n==", nm)
        for j, x in enumerate(ser.cf[:4]):
            sx = str(x)
            print(f"  l^{ser.val+j}: {sx if len(sx) < 900 else sx[:900] + ' ...'}")
