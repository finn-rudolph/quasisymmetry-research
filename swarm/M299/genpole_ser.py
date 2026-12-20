"""M299. Truncated Laurent series over a python-flint polynomial ring (shared by the genpole scripts)."""
from flint import fmpq


def make(cr, cred):
    c0 = cr.constant(0)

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

    return Ser


def eval_raw(cr, cred, Ser, f, cn, vals, prec):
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
