"""X88 referee: own engine for the velocity boundary and the state limit (no X88 or X75 code imported).

Raw rows only: swarm/X64/lane/polys/C3.txt (level 3) and swarm/X73/brief/res_L45.json (levels 4, 5).
Own dictionary: the section Kb = 1, K = 1/t (mirror of X88's K = 1 section). Variables of charge zero:
  t = 1/(K Kb), c = Kb Q/K, d = K Qb/Kb, a = g/K, b = gb/Kb = a + dl t (dl = delta), r_j = Q_j/Q, s_j = Qb_j/Qb,
  u = r_1, v = s_1, e = (r_2 - s_2)/2.
So K0 = 1/t, Kb0 = 1, u0 = t, ub0 = 1, g0 = a/t, gb0 = a + dl t, Q0 = c/t, Qb0 = d t, Q_j = Q0 r_j, Qb_j = Qb0 s_j.
A raw row of charge m equals K^m f; f = t^m * row(section). W rows: the factor I is dropped.
Level 2 (README of X64 polys), derived by hand in REVIEW.md:
  Dt = t(2(c+d-a) - dl t), Da = hF - a^2 - 2 dl t c, Dc = c(u + dl t + 2(c-d)), Dd = d(v - dl t - 2(c-d)).
C3 is solved for A = (r2+s2)/2, W11 for X = De. Charged derivative of a row: D f + m (a - 2c) f.
Differences to X88 on purpose: H03 is used with its raw charge 3 (not as the charge-0 scalar), the derivatives are
computed literally with the full field at numeric profiles (no Taylor series, no principal field), and faces are
taken after differentiation.
Usage: own.py top|boundary|full|field   (writes polynomials to swarm/X88/review/own_<mode>.json)
"""
import json
import random
import re
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "swarm/X88/review"
PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
ROWS = ("L4_H03", "L5_W12", "L5_W21", "L5_H04", "L5_H13", "L5_H22", "L5_H31", "L5_H40")
POS = ("t", "c", "d")
VEL = ("a", "u", "v", "e")
NAMES = ("t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e", "dl", "G", "P1", "P2", *PROF)
R = fmpq_mpoly_ctx.get(NAMES)
X = dict(zip(NAMES, R.gens()))
IDX = {n: i for i, n in enumerate(NAMES)}
ONE, ZERO = R.constant(1), R.constant(0)
INVPAIRS = ((0, 1), (2, 3), (4, 5))


def norm(f):
    out = defaultdict(fmpq)
    for ex, co in zip(f.monoms(), f.coeffs()):
        ex = list(ex)
        for i, j in INVPAIRS:
            m = min(ex[i], ex[j])
            ex[i] -= m
            ex[j] -= m
        out[tuple(ex)] += co
    return R.from_dict({k: v for k, v in out.items() if v})


def raw():
    txt = (ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")
    poly = sp.Poly(sp.sympify(txt))
    gens = [str(g) for g in poly.gens]
    rows = {"C3": [(Fraction(int(sp.Rational(co).p), int(sp.Rational(co).q)),
                    [(gens[i], e) for i, e in enumerate(m) if e]) for m, co in poly.terms()]}
    for k, tl in json.loads((ROOT / "swarm/X73/brief/res_L45.json").read_text()).items():
        rows[k] = [(Fraction(n, dd), [tuple(x) for x in f]) for n, dd, f in tl]
    return rows


CHARGE = {"K0": 1, "Kb0": -1, "g0": 1, "gb0": -1, "u0": -1, "ub0": 1}


def charge_of(factors):
    m = 0
    for k, e in factors:
        if k in CHARGE:
            m += CHARGE[k] * e
        elif re.fullmatch(r"Qb\d", k):
            m -= 2 * e
        elif re.fullmatch(r"Q\d", k):
            m += 2 * e
    return m


def section_value(terms, env, strip_i):
    """Row at the section, multiplied by t^m. env: values of r1..r6, s1..s6 and the profiles."""
    t, ti, c, d, a = X["t"], X["ti"], X["c"], X["d"], X["a"]
    dl = env.get("dl", X["dl"])
    base = {"K0": ti, "Kb0": ONE, "u0": t, "ub0": ONE, "g0": a * ti, "gb0": a + dl * t,
            "Q0": c * ti, "Qb0": d * t}
    for j in range(1, 7):
        if f"r{j}" in env:
            base[f"Q{j}"] = c * ti * env[f"r{j}"]
            base[f"Qb{j}"] = d * t * env[f"s{j}"]
    for p in PROF:
        base[p] = env.get(p, X[p])
    charges = {charge_of(f) for _, f in terms}
    assert len(charges) == 1
    m = charges.pop()
    cache = {}
    total = ZERO
    for co, factors in terms:
        part = ONE * fmpq(co.numerator, co.denominator)
        ni = 0
        for k, e in factors:
            if k == "I":
                ni += e
                continue
            if (k, e) not in cache:
                cache[k, e] = norm(base[k] ** e)
            part *= cache[k, e]
        assert ni == (1 if strip_i else 0), (ni, factors)
        total += part
    tm = (X["t"] if m >= 0 else ti) ** abs(m)
    return m, norm(total * tm)


class Field:
    def __init__(self, profiles, dl):
        """profiles: dict name -> fmpq or None (symbolic). dl: fmpq or None."""
        self.env = {p: (X[p] if v is None else ONE * v) for p, v in profiles.items()}
        self.dl = X["dl"] if dl is None else ONE * dl
        self.rows = raw()
        t, ti, c, ci, d, di, a, u, v, e = (X[k] for k in NAMES[:10])
        dlv = self.dl
        # C3: solve A = (r2+s2)/2 (coefficient of r2 and of s2 checked equal)
        env = dict(self.env, r1=u, s1=v)
        for k in ("r2", "s2", "r3", "s3", "r4", "s4", "r5", "s5", "r6", "s6"):
            env[k] = ZERO
        env["dl"] = dlv
        env["r2"], env["s2"] = X["P1"], X["P2"]
        _, c3 = section_value(self.rows["C3"], env, False)
        assert c3.degrees()[IDX["P1"]] == 1 and c3.degrees()[IDX["P2"]] == 1
        l1, l2 = c3.derivative(IDX["P1"]), c3.derivative(IDX["P2"])
        assert l1 == l2 == norm(8 * c * d * ti), (l1, l2)
        rest = norm(c3 - l1 * X["P1"] - l2 * X["P2"])
        print("C3: coefficient of r2 and of s2:", l1, flush=True)
        self.A = norm(-rest * t * ci * di / 16)
        self.base_field = {
            "t": norm(t * (2 * (c + d - a) - dlv * t)),
            "c": norm(c * (u + dlv * t + 2 * (c - d))),
            "d": norm(d * (v - dlv * t - 2 * (c - d))),
            "a": norm(self.env["hF"] - a * a - 2 * dlv * t * c),
            "u": norm(self.A + e - u * u),
            "v": norm(self.A - e - v * v),
        }
        for k, ik in (("t", "ti"), ("c", "ci"), ("d", "di")):
            self.base_field[ik] = norm(-X[ik] ** 2 * self.base_field[k])
        # W11: r3 = D(r2) + u r2 with D(r2) = D(A) + De; put De = G placeholder
        DA = self.D(self.A, partial=True)
        r2, s2 = norm(self.A + e), norm(self.A - e)
        env.update(r2=r2, s2=s2, r3=norm(DA + X["G"] + u * r2), s3=norm(DA - X["G"] + v * s2))
        assert set(k for k in env if k[:1] in "rs" and env[k] != ZERO) <= {"r1", "s1", "r2", "s2", "r3", "s3"}
        _, w11 = section_value(self.rows["L4_W11"], env, True)
        assert w11.degrees()[IDX["G"]] == 1
        lin = w11.derivative(IDX["G"])
        rest = norm(w11 - lin * X["G"])
        print("W11/i: coefficient of De:", lin, flush=True)
        assert lin == norm(32 * c * d)
        self.base_field["e"] = norm(-rest * ci * di / 32)
        # check: both rows vanish
        self.jets(3)
        assert not section_value(self.rows["C3"], self.jenv(), False)[1]
        assert not section_value(self.rows["L4_W11"], self.jenv(), True)[1]
        print("C3 and W11 vanish on the solved field", flush=True)

    def D(self, f, partial=False):
        out = ZERO
        for k, val in self.base_field.items():
            df = f.derivative(IDX[k])
            if df:
                out += df * val
        if partial:
            assert not f.derivative(IDX["e"])
        return norm(out)

    def jets(self, top):
        u, v = X["u"], X["v"]
        self.r = {1: u, 2: norm(self.A + X["e"])}
        self.s = {1: v, 2: norm(self.A - X["e"])}
        for j in range(2, top):
            self.r[j + 1] = norm(self.D(self.r[j]) + u * self.r[j])
            self.s[j + 1] = norm(self.D(self.s[j]) + v * self.s[j])

    def jenv(self):
        env = dict(self.env, dl=self.dl)
        for j in self.r:
            env[f"r{j}"], env[f"s{j}"] = self.r[j], self.s[j]
        return env

    def outputs(self, orders=3):
        """[(name, charge, [F0, F1, F2])], charged derivatives, literal."""
        self.jets(8 if orders == 3 else 6 + orders - 1)
        env = self.jenv()
        res = []
        for name in ROWS:
            t0 = time.time()
            m, f = section_value(self.rows[name], env, "_W" in name)
            p = norm(m * (X["a"] - 2 * X["c"]))
            ders = [f]
            for _ in range(orders - 1):
                f = norm(self.D(f) + p * f)
                ders.append(f)
            print(name, "charge", m, "terms", [len(g) for g in ders], f"{time.time()-t0:.1f}s", flush=True)
            res.append((name, m, ders))
        return res


def weight(name, grading):
    if name in ("t", "c", "d"):
        return 1 if grading == "state" else 0
    if name in ("ti", "ci", "di"):
        return -1 if grading == "state" else 0
    if name in ("a", "u", "v"):
        return 1
    if name == "e":
        return 2
    return 0


def degrees(f, grading):
    w = [weight(n, grading) for n in NAMES]
    return [sum(wi * ei for wi, ei in zip(w, ex)) for ex in f.monoms()]


def face(f, grading, deg):
    ds = degrees(f, grading)
    assert max(ds) <= deg, (max(ds), deg)
    return R.from_dict({ex: co for ex, co, dd in zip(f.monoms(), f.coeffs(), ds) if dd == deg})


def rand_profiles(seed, keep=()):
    rnd = random.Random(seed)
    return {p: (None if p in keep else fmpq(rnd.randint(-50, 50), rnd.randint(1, 9))) for p in PROF}


def dump(path, polys):
    data = [{",".join(map(str, ex)): str(co) for ex, co in zip(f.monoms(), f.coeffs())} for f in polys]
    path.write_text(json.dumps({"names": NAMES, "polys": data}))


def mode_field():
    """Velocity-leading and state-leading field with all profiles and dl symbolic."""
    F = Field({p: None for p in PROF}, None)
    t, ti, c, ci, d, di, a, u, v, e = (X[k] for k in NAMES[:10])
    s = u + v
    G = norm((X["omF"] - 4) * ti * ci * di / 16)
    expected = dict(t=-2 * t * a, c=c * u, d=d * v, a=-a * a,
                    u=G * a * a - a * s / 4 + e - u * s, v=G * a * a - a * s / 4 - e - v * s,
                    e=5 * a * a * (v - u) / 4 + 5 * a * e / 2 - e * s)
    for k in ("t", "c", "d", "a", "u", "v", "e"):
        f = F.base_field[k]
        dv = max(degrees(f, "velocity"))
        top = face(f, "velocity", weight(k, "velocity") + 1)
        ok = not norm(top - norm(expected[k]))
        st = face(f, "state", weight(k, "state") + 1)
        prof_free = all(ex[IDX[p]] == 0 for ex in st.monoms() for p in PROF)
        print(f"D{k}: terms {len(f)}, velocity degree {dv}, velocity-leading part = X88 (3): {ok}; "
              f"state degree {max(degrees(f,'state'))} (bound {weight(k,'state')+1}), state-leading profile-free: {prof_free}")
        assert ok and prof_free and max(degrees(f, "state")) <= weight(k, "state") + 1
    # eta^2 coefficient of Xi = 6 H03 / K^3 ... H03 in this section: f = t^3 * H03(section) = (Xi - hFFF)/6
    F.jets(4)
    m, h03 = section_value(F.rows["L4_H03"], F.jenv(), False)
    xi = norm(6 * h03 + X["hFFF"])
    assert xi.degrees()[IDX["e"]] == 2
    lead = norm(xi.derivative(IDX["e"]).derivative(IDX["e"]) / 2)
    print("H03 charge", m, "; coefficient of e^2 in 6 H03 + hFFF:", lead)
    print("hFFF absent from Xi:", xi.degrees()[IDX["hFFF"]] == 0)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "field":
        mode_field()


TABLE_D = dict(zip(ROWS, (4, 5, 5, 6, 6, 6, 6, 6)))   # X88's table, compared below, not used for the faces
TABLE_B = dict(zip(ROWS, (8, 8, 7, 11, 10, 9, 8, 7)))
HR = fmpq_mpoly_ctx.get(("a", "u", "v", "w", "h"))


def to_hom(f, deg, pos):
    """Evaluate positions, e = 2 w^2, homogenize to deg in (a,u,v,w,h)."""
    out = defaultdict(fmpq)
    for ex, co in zip(f.monoms(), f.coeffs()):
        val = co
        for k, (ip, ii) in zip(POS, ((0, 1), (2, 3), (4, 5))):
            val *= pos[k] ** (ex[ip] - ex[ii])
        rest = [ex[i] for i in range(10, len(NAMES))]
        assert not any(rest), "parameters left"
        a, u, v, e = ex[6:10]
        val *= 2 ** e
        vdeg = a + u + v + 2 * e
        assert vdeg <= deg
        out[(a, u, v, 2 * e, deg - vdeg)] += val
    return HR.from_dict({k: v for k, v in out.items() if v})


def mode_top(seed):
    F = Field(rand_profiles(seed), fmpq(1))
    gens = []
    for name, m, ders in F.outputs():
        d0, b0 = max(degrees(ders[0], "velocity")), max(degrees(ders[0], "state"))
        assert (d0, b0) == (TABLE_D[name], TABLE_B[name]), (name, d0, b0)
        for j, f in enumerate(ders):
            st = face(f, "state", b0 + j)     # asserts the bound b0 + j
            assert max(degrees(f, "velocity")) <= d0 + j
            assert all(ex[IDX[p]] == 0 for ex in st.monoms() for p in PROF)
            g = to_hom(st, d0 + j, {"t": fmpq(1), "c": fmpq(3), "d": fmpq(5)})
            gens.append(g)
            print(name, j, "state face terms", len(st), "top generator terms", len(g), flush=True)
    path = OUT / f"own_top_{seed}.json"
    path.write_text(json.dumps([{",".join(map(str, ex)): str(co) for ex, co in zip(g.monoms(), g.coeffs())}
                                for g in gens]))
    print("wrote", path)


if __name__ == "__main__" and sys.argv[1] == "top":
    mode_top(int(sys.argv[2]))


def mode_boundary(seed):
    """Velocity faces at symbolic positions, omF and dl symbolic, other profiles random."""
    F = Field(rand_profiles(seed, keep=("omF",)), None)
    t, ti, c, ci, d, di, G = X["t"], X["ti"], X["c"], X["d"], X["d"], X["di"], X["G"]
    c, ci = X["c"], X["ci"]
    omsub = norm(4 + 16 * X["t"] * X["c"] * X["d"] * G)
    BR = fmpq_mpoly_ctx.get(("a", "u", "v", "e", "G"))
    faces, samples = [], []
    rnd = random.Random(seed + 100)
    pos = {k: fmpq(rnd.randint(1, 30), rnd.randint(1, 7)) for k in POS}
    omv, dlv = fmpq(rnd.randint(-30, 30), rnd.randint(1, 7)), fmpq(rnd.randint(1, 30), rnd.randint(1, 7))
    for name, m, ders in F.outputs():
        d0 = max(degrees(ders[0], "velocity"))
        assert d0 == TABLE_D[name]
        for j, f in enumerate(ders):
            vf = face(f, "velocity", d0 + j)
            assert all(ex[IDX[p]] == 0 for ex in vf.monoms() for p in PROF if p != "omF")
            assert all(ex[IDX["dl"]] == 0 for ex in vf.monoms())
            gs = [g if n != "omF" else omsub for n, g in zip(NAMES, R.gens())]
            vf = norm(vf.compose(*gs))
            groups = defaultdict(dict)
            for ex, co in zip(vf.monoms(), vf.coeffs()):
                unit = (ex[0] - ex[1], ex[2] - ex[3], ex[4] - ex[5])
                groups[unit][(ex[6], ex[7], ex[8], ex[9], ex[IDX["G"]])] = co
            assert len(groups) == 1, (name, j, list(groups))
            (unit, poly), = groups.items()
            faces.append(BR.from_dict(poly))
            print(name, j, "velocity face: position unit", unit, "terms", len(poly), flush=True)
            # full generator at a random numeric point (positions, omF, dl), profiles as in this run
            sub = [g for g in R.gens()]
            sub[IDX["omF"]] = ONE * omv
            sub[IDX["dl"]] = ONE * dlv
            full = norm(f.compose(*sub))
            samples.append(to_hom(full, d0 + j, pos))
    G0 = (omv - 4) / (16 * pos["t"] * pos["c"] * pos["d"])
    print("sample point: positions", pos, "omF", omv, "dl", dlv, "G", G0)
    for tag, gens, ring in (("boundary", faces, BR), ("sample", samples, HR)):
        path = OUT / f"own_{tag}_{seed}.json"
        path.write_text(json.dumps({"names": ring.names(), "G": str(G0),
                                    "polys": [{",".join(map(str, ex)): str(co) for ex, co in
                                               zip(g.monoms(), g.coeffs())} for g in gens]}))
        print("wrote", path)


if __name__ == "__main__" and sys.argv[1] == "boundary":
    mode_boundary(int(sys.argv[2]))
