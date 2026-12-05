"""Fork V5 (late check of X84 REVIEW_3 verdict 5): own frozen-speed chart with free (unscaled) variables.
No lane code imported. Rows: referee engine review/eng.py (raw X64/X73 rows, referee Frenet dictionary) via
review/c2/own_lib.raw_table; truncated ring own_lib.TR. Everything else is written here.

Frozen speed e (E = e D, E e = 0): T = t, A = e x, L = e/t, so e = L T. Scaled jets J_k(c) = E^k c.
A raw monomial t^i x^a prod D^k c (total jet order j) equals T^(i-a-j) A^a L^(-a-j) prod J; each row is multiplied by
L^j0 T^(-m), j0 = max(a + j), m = min over the terms with a = 0 of (i - j) (normalized on its pure jets).
Terms with a negative T power must be T^-1 A^a, a >= 2; their profile factor is divided by (4 - omF) and
(4 - omF) A^2 / T is replaced by the symbol F (the physical relation T F = (4 - o) A^2, preserved by the field).
H30's K0 term: K0 = 2 lFG + o omG is written (4 - o) k / c (k = c K0/(4 - o)) inside that group only, unless
lFG is reparametrized globally (glob_k=True).
Field: E c = P, E d = V, E P = z, E V = from C3, E z = from W11,
  E T = 2 T (L T (c + d) - A), E A = -A^2 + L^2 T^2 Hs, E L = 2 L (A - L T (c + d)),
  E F = -2 L T (c + d) F + 2 (4 - o) A T L^2 Hs,  Hs = hF + 2 b T (c - d) - b^2 T^2.
Kinds:
  weighted: small L, A, T, F, P (weight 1), z (weight 2): weight = power of the scale s in
            L = s, A = a s / c, T = j s / (c^2 V), F = V s f, P = w s, z = y s^2.
  exactL:   L, F, P exact parameters (weight 0); small A, T (weight 1) and z (weight 1); for exact models.
"""
import sys
from collections import defaultdict
from pathlib import Path
from flint import fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "c2"))
sys.path.insert(0, str(HERE.parent))
from own_lib import TR, raw_table, PROFILES  # noqa: E402

PROF = [p for p in PROFILES if p != "omF"]  # b hF hFF hFFF hFFFF omG lFF lFG lGG mFFF mFFG mFGG mGGG


class Frozen:
    def __init__(self, kind, order, prof=None, glob_k=False, extra_params=()):
        """prof: dict name -> fmpq or None (symbolic); 'o' is omF. Missing names are symbolic."""
        prof = dict(prof or {})
        sym = [p for p in PROF + ["o"] if prof.get(p) is None]
        params = sym + ["k", "Y", "Y3"] + list(extra_params)
        if kind == "weighted":
            small = {"L": 1, "A": 1, "T": 1, "F": 1, "P": 1, "z": 2}
        elif kind == "axial1":
            small = {"P": 1, "z": 1, "A": 1, "T": 1}
            params = ["L", "F"] + params
        elif kind == "affine2":  # P exact (weight 0), F = L (P + V) - 16 P V + n, n small normal
            small = {"n": 1, "z": 1, "A": 1, "T": 1}
            params = ["L", "P"] + params
        elif kind == "exactL":
            small = {"A": 1, "T": 1, "z": 1}
            params = ["L", "F", "P"] + params
        else:
            raise ValueError(kind)
        self.kind = kind
        self.r = r = TR(["c", "d", "V"], small, params, order)
        g = r.g
        self.pv = {}
        for p in PROF + ["o"]:
            self.pv[p] = g[p] if prof.get(p) is None else r.ctx.constant(fmpq(prof[p]))
        self.o = self.pv["o"]
        if glob_k:  # K0 = 2 lFG + o omG = (4 - o) k / c
            self.pv["lFG"] = r.red(((4 - self.o) * g["k"] * g["ic"] - self.o * self.pv["omG"]) / 2)
        self.glob_k = glob_k
        c, d, V, P, z, A, T, L = (g[s] for s in ("c", "d", "V", "P", "z", "A", "T", "L"))
        F = r.red(L * (P + V) - 16 * P * V + g["n"]) if kind == "affine2" else g["F"]
        self.Fx = F
        b, hF = self.pv["b"], self.pv["hF"]
        self.Hs = r.red(hF + 2 * b * T * (c - d) - b * b * T * T)
        self.field = {}
        self.put("c", P)
        self.put("d", V)
        self.put("P", z)
        self.put("T", 2 * T * (L * T * (c + d) - A))
        self.put("A", -A * A + L * L * T * T * self.Hs)
        self.put("L", 2 * L * (A - L * T * (c + d)))
        EF = r.red(-2 * L * T * (c + d) * F + 2 * (4 - self.o) * A * T * L * L * self.Hs)
        if kind != "affine2":
            self.put("F", EF)
        self.put("V", g["Y"])
        self.put("z", g["Y3"])
        self.laurent = {}
        self.cache = {}
        # C3 -> E V
        self.jets = self.make_jets(3)
        C3 = self.convert("C3")
        self.EV, self.pivC3 = self.solve_lin(C3, "Y")
        self.put("V", self.EV)
        if kind == "affine2":
            self.put("n", EF - self.field["L"] * (P + V) - L * (z + self.EV) + 16 * (z * V + P * self.EV))
            self.put("n", EF - self.field["L"] * (P + V) - L * (self.field["P"] + self.field["V"])
                     + 16 * (self.field["P"] * V + P * self.field["V"]))
        self.jets = self.make_jets(3)
        W11 = self.convert("W11")
        self.Ez, self.pivW11 = self.solve_lin(W11, "Y3")
        self.put("z", self.Ez)
        self.jets = self.make_jets(7)
        assert self.convert("C3") == 0 and self.convert("W11") == 0

    def put(self, name, val):
        r = self.r
        self.field[name] = r.red(val)
        if name in r.units:
            self.field["i" + name] = r.red(-self.field[name] * r.g["i" + name] ** 2)

    def E(self, f, field=None):
        r = self.r
        field = self.field if field is None else field
        out = r.zero
        for v, val in field.items():
            if val == 0:
                continue
            df = f.derivative(v)
            if df != 0:
                out += r.red(df * val)
        return r.red(out)

    def make_jets(self, kmax):
        jets = {}
        for nm in ("c", "d"):
            cur = self.r.g[nm]
            for k in range(kmax + 1):
                jets[f"{nm}{k}"] = cur
                cur = self.E(cur)
        return jets

    def solve_lin(self, f, Y):
        r = self.r
        i = r.names.index(Y)
        assert all(e[i] <= 1 for e, _ in f.terms())
        a = r.coeff(f, Y, 1)
        b = r.coeff(f, Y, 0)
        a0 = r.part(a, 0)
        ia0 = r.inv_monomial(a0)
        eps = r.red((a - a0) * ia0)
        geo, term = r.one, r.one
        for _ in range(r.order + 2):
            term = r.red(-term * eps)
            if term == 0:
                break
            geo += term
        return r.red(-b * ia0 * geo), a0

    def convert(self, name):
        r, g = self.r, self.r.g
        tab = raw_table(name)
        j0 = max(a + j for i, a, j, jm, pm, co in tab)
        m = min(i - j for i, a, j, jm, pm, co in tab if a == 0)
        out = r.zero
        groups = defaultdict(lambda: r.zero)
        for i, a, j, jm, pm, co in tab:
            et, el = i - a - j - m, j0 - a - j
            assert el >= 0
            pv = r.ctx.constant(co)
            for v, e in pm:
                pv = r.red(pv * self.pv["o" if v == "omF" else v] ** e)
            if pv == 0:
                continue
            jv = r.one
            for v, e in jm:
                for _ in range(e):
                    jv = r.red(jv * self.jets[v])
            if et >= 0:
                if (et + a + (el if self.kind == "weighted" else 0)) * 1 > r.order + 2:
                    continue
                out += r.red(pv * jv * g["T"] ** et * g["A"] ** a * g["L"] ** el)
            else:
                assert et == -1 and a >= 2, (name, et, a)
                groups[(a, el, jm)] += r.red(pv * jv)
        lau = []
        for (a, el, jm), pv in groups.items():
            # profile factor must be divisible by (4 - o), except the K0 group of H30 (k = c K0/(4 - o))
            q, rem = self.div4(pv, name)
            lau.append((a, el, jm, str(pv)[:200]))
            out += r.red(q * self.Fx * g["A"] ** (a - 2) * g["L"] ** el)
        self.laurent[name] = lau
        return r.red(out)

    def div4(self, pv, name):
        """pv = (4 - o) q exactly; for H30's K0 term write K0 = (4 - o) k / c first."""
        r, g = self.r, self.r.g
        if not self.glob_k and name in ("H30",):
            # replace lFG by ((4 - o) k / c - o omG)/2 in this group only
            lfg = g["lFG"] if "lFG" in r.names else None
            if lfg is not None and pv.derivative("lFG") != 0:
                pv = r.subs(pv, {"lFG": r.red(((4 - self.o) * g["k"] * g["ic"] - self.o * self.pv["omG"]) / 2)})
        if "o" in r.names:
            # divide by (4 - o) as a polynomial in o: substitute o = 4 - u and check divisibility by u
            terms = defaultdict(dict)
            io = r.names.index("o")
            # f(o) = (4 - o) q(o): q = -(f(o) - f(4))/(o - 4); require f(4) = 0
            f4 = r.subs(pv, {"o": r.ctx.constant(4)})
            assert f4 == 0, (name, "Laurent group not divisible by 4 - o", str(pv)[:300])
            # synthetic division by (o - 4)
            deg = max(e[io] for e, _ in pv.terms())
            coeffs = [r.coeff(pv, "o", k) for k in range(deg + 1)]
            qc = [r.zero] * deg
            acc = r.zero
            for k in range(deg, 0, -1):
                acc = r.red(coeffs[k] + 4 * acc) if k < deg else coeffs[k]
                qc[k - 1] = acc
            qq = r.zero
            for k, cf in enumerate(qc):
                qq += r.red(cf * g["o"] ** k)
            assert r.red(qq * (g["o"] - 4) - pv) == 0
            return r.red(-qq), None
        ov = self.o
        raise NotImplementedError("numeric o: not needed")

    def row(self, key):
        if key not in self.cache:
            self.cache[key] = self.E(self.row(key[1:])) if key.startswith("D") else self.convert(key)
        return self.cache[key]
