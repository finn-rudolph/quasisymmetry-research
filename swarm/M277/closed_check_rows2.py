"""M277. Second-engine check of the certified closed members of closed_certify2_<family>.txt (families sm, ff, fp, fm):
X162's rows Q2, C32, Q3 with free shear and both kernels, evaluated in 40-digit arithmetic on the conic at the refined
midpoints (known to about 1e-28).  A row counts as zero if |row| / |largest term| < 1e-20.

Run: swarm/sw run M277 swarm/M277/closed_check_rows2.py > swarm/M277/closed_check_rows2.txt
ff: constants from X31's formulas (b11 = 0, c21 = c03 = 0), no pair.  fp: constants and the first pair from
pairs/pairs_2_1_shear.json at pp = pps(A, W, I2) (the plateau locus); j2 must come out zero.
sm: constants and the second pair from pairs/pairs_-1_2_shear.json with the free values a2C = 0.37, c30 = -0.21.
fm: constants and the first pair from pairs/pairs_-2_1_shear.json; j2 must come out zero.
Evidence level: numerical (to 1e-20), second engine.  The functions below are copied from pairs_analyze.py.
"""
import json
import re
import sys
import sympy as sp

sys.path.insert(0, "swarm/X162")
import cartesian as C

DPS = 40
A, W = sp.symbols("A W", positive=True)
I2, j2, pp, b11, b20, c30, c03, a2C, l = sp.symbols("I2 j2 pp b11 b20 c30 c03 a2C l")
LOC = dict(A=A, W=W, I2=I2, j2=j2, pp=pp, b11=b11, b20=b20, c30=c30, c03=c03, a2C=a2C)


def load(lam, pairs, shear):
    d = json.load(open(f"swarm/M277/pairs/pairs_{lam}_{pairs}_{'shear' if shear else 'plateau'}.json"))
    d["solved"] = {k: sp.sympify(v, locals=LOC) for k, v in d["solved"].items()}
    d["eqs"] = {k: sp.sympify(v, locals=LOC) for k, v in d["eqs"].items()}
    return d


# ---------------- X162 rows with free shear and both kernels (literal convention)
orig = C.data


def data_mixed(top, plateau):
    assert not plateau
    S, beta, I, G, om = orig(top, False)
    g, u, v = C.g, C.u, C.v
    beta = dict(beta)
    beta[1] = beta[1] + g['a'] * u + g['b'] * v
    beta[2] = beta[2] + g['c'] * (u * u - v * v) + 2 * g['d'] * u * v
    return S, beta, I, G, om


C.data = data_mixed
ROWS = C.raw(top=4, plateau=False)
NAMES = C.names
for key in ("Q2", "C32", "Q3"):
    deg = dict(zip(NAMES, ROWS[key].degrees()))
    print(f"X162 row {key} with kernels and free shear: {len(ROWS[key])} terms; degrees in a, b, c, d, j2:",
          [int(deg[s]) for s in ("a", "b", "c", "d", "j2")])


def check(label, lam, Av, Wv, I2v, consts, pairC):
    """consts: dict of constants (numbers); pairC: dict h -> (aC, bC).  Returns worst relative residual."""
    Av, Wv, I2v = (sp.Float(str(z), DPS) if not isinstance(z, sp.Float) else z for z in (Av, Wv, I2v))
    n = lam * Wv
    J = I2v - (n - Wv) * Av
    e = sp.sqrt(Av**2 - 1)
    K = Av + e * sp.cos(2 * Wv * l)
    sig = sp.diff(K, l) / (2 * Wv * K)
    x = -n * sig
    p = sp.diff(K, l) / (2 * K) + x
    Y = (J - Wv / K) - I2v + n / K
    ric = sp.diff(x, l) - (x**2 + n**2 * (1 - 1 / K**2) + 2 * n * Y / K)
    xi, eta = K - Av, -sp.diff(K, l) / (2 * Wv)
    pv = {}
    for h, (aC, bC) in pairC.items():
        d = sp.Rational(lam) * h / 2
        assert d.q == 1
        z = (aC + sp.I * bC) * (xi + sp.sign(d) * sp.I * eta) ** abs(int(d))
        pv["ab"[0] if h == 1 else "c"] = sp.re(sp.expand(z))
        pv["b" if h == 1 else "d"] = sp.im(sp.expand(z))
    Pj, Tj = [p], [Y]
    for _ in range(5):
        Pj.append(sp.diff(Pj[-1], l)); Tj.append(sp.diff(Tj[-1], l))
    worst = sp.Float(0)
    for lv in ("0.3", "1.1", "2.3"):
        lv = sp.Float(lv, DPS)
        kv = sp.sqrt(sp.N(K.subs(l, lv), DPS))
        v = {"k": kv, "ki": 1 / kv, "nu": n, "ni": 1 / n, "x": sp.N(x.subs(l, lv), DPS), "I2": I2v}
        for j in range(6):
            v[f"P{j}"] = sp.N(Pj[j].subs(l, lv), DPS); v[f"T{j}"] = sp.N(Tj[j].subs(l, lv), DPS)
        for s_ in "abcd":
            v[s_] = sp.N(pv[s_].subs(l, lv), DPS) if s_ in pv else sp.Float(0)
        v.update({k_: sp.N(val, DPS) for k_, val in consts.items()})
        assert abs(sp.N(ric.subs(l, lv), DPS)) < sp.Float(10) ** (-30)
        for name in ("Q2", "C32", "Q3"):
            tot, big = sp.Float(0, DPS), sp.Float(0, DPS)
            for mon, c in ROWS[name].to_dict().items():
                term = sp.Rational(int(c.p), int(c.q))
                for nm, ex in zip(NAMES, mon):
                    ex = int(ex)
                    if ex:
                        term = term * v[nm] ** ex
                tot += term
                big = max(big, abs(term))
            worst = max(worst, abs(tot) / big)
    amp = {h: (sp.N(a_, 8), sp.N(b_, 8)) for h, (a_, b_) in pairC.items()}
    print(f"   [{label}] X162 rows at 3 values of l: largest |row|/|largest term| = {sp.N(worst, 3)} "
          f"{'PASS' if worst < sp.Float(10) ** (-20) else 'FAIL'}; pair amplitudes {amp}, j2 = {sp.N(consts['j2'], 8)}, "
          f"pp = {sp.N(consts['pp'], 8)}")
    return worst < sp.Float(10) ** (-20)


def consts_at(d, vals):
    out = {}
    for nm in ["b20", "b11", "b02", "pp", "c30", "c21", "c12", "c03", "I4", "j2"]:
        if nm in d["solved"]:
            out[nm] = sp.N(d["solved"][nm].subs(vals), DPS)
        else:
            out[nm] = sp.N(vals.get(LOC.get(nm), 0), DPS)
    return out


def pair_at(d, vals, h):
    def get(nm):
        if nm in d["solved"]:
            return sp.N(d["solved"][nm].subs(vals), DPS)
        return sp.N(vals.get(LOC.get(nm, sp.Symbol(nm)), 0), DPS)
    return get(f"a{h}C"), get(f"b{h}C")


# ---------------- the certified members
import os
F = lambda s_: sp.Float(s_, DPS)
TH = sp.Float(10) ** (-20)
members = []
for fam in ("sm", "ff", "fp", "fm"):
    fn = f"swarm/M277/closed_certify2_{fam}.txt"
    if not os.path.exists(fn):
        continue
    kind, cur = None, None
    for line in open(fn):
        m = re.match(r"(ff|fp|sm|fm)  p/q = (\d+)/(\d+)", line)
        if m:
            kind = (m.group(1), int(m.group(2)), int(m.group(3)))
        if "refined:" in line:
            mids = re.findall(r"(\w+) = \[(-?[0-9.]+) \+/-", line.split("| g")[0])
            cur = (kind, {k: F(v) for k, v in mids})
        if "CERTIFIED CLOSED" in line and cur is not None:
            members.append(cur)
            cur = None
data31 = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
As, Js, nus, oms = sp.symbols("A J nu om")
X31 = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data31[blk].items()}
d = load("2", "1", True)
dp = load("2", "1", False)
q1 = sp.expand(sp.numer(sp.together(d["eqs"]["C32[0,0]"])))
q2 = sp.expand(sp.numer(sp.together(dp["eqs"]["Q3[2,0]"])))
lin = sp.expand(q1 * sp.Poly(q2, pp).LC() - q2 * sp.Poly(q1, pp).LC())
pps = sp.solve(lin, pp)[0]
dsm = load("-1", "2", True)
dfm = load("-2", "1", True)
ok = True
print()
for (kd, p_, q_), m in members:
    a_, b_, rho_ = m["a"], m["b"], m["rho"]
    om = 1 / sp.sqrt(a_ * b_)
    Av = (a_ / b_ + b_ / a_) / 2
    Jv = rho_ * om
    if kd == "ff":
        n_ = m["n"]
        sub = {As: Av, Js: Jv, nus: n_, oms: om}
        cc = {k: sp.N(v.subs(sub), DPS) for k, v in X31.items()}
        cc.update(c21=sp.Float(0), c03=sp.Float(0))
        print(f"ff p/q = {p_}/{q_}: A = {sp.N(Av, 12)}, om = {sp.N(om, 12)}, n = {sp.N(n_, 12)}; pp = {sp.N(cc['pp'], 3)} (must vanish)")
        ok &= abs(cc["pp"]) < TH
        ok &= check(f"ff {p_}/{q_}", n_ / om, Av, om, Jv + (n_ - om) * Av, cc, {})
    elif kd == "fp":
        Iv = Jv + om * Av
        vals = {A: Av, W: om, I2: Iv, c03: 0}
        vals[pp] = sp.N(pps.subs(vals), DPS)
        cc = consts_at(d, vals)
        pr = pair_at(d, vals, 1)
        print(f"fp p/q = {p_}/{q_}: A = {sp.N(Av, 12)}, om = {sp.N(om, 12)}, I2 = {sp.N(Iv, 12)}; j2 = {sp.N(cc['j2'], 3)} (must vanish)")
        ok &= abs(cc["j2"]) < TH
        ok &= check(f"fp {p_}/{q_}", 2, Av, om, Iv, cc, {1: pr})
    elif kd == "sm":
        Iv = Jv - 2 * om * Av
        vals = {A: Av, W: om, I2: Iv, a2C: F("0.37"), c30: F("-0.21"), c03: 0}
        cc = consts_at(dsm, vals)
        print(f"sm p/q = {p_}/{q_}: A = {sp.N(Av, 12)}, om = {sp.N(om, 12)}, I2 = {sp.N(Iv, 12)}; remaining equation E = "
              f"{sp.N(list(dsm['eqs'].values())[0].subs(vals), 3)} (must vanish)")
        ok &= check(f"sm {p_}/{q_}", -1, Av, om, Iv, cc, {2: pair_at(dsm, vals, 2)})
    else:
        Iv = Jv - 3 * om * Av
        vals = {A: Av, W: om, I2: Iv, c03: 0}
        cc = consts_at(dfm, vals)
        print(f"fm p/q = {p_}/{q_}: A = {sp.N(Av, 12)}, om = {sp.N(om, 12)}, I2 = {sp.N(Iv, 12)}; j2 = {sp.N(cc['j2'], 3)} (must vanish)")
        ok &= abs(cc["j2"]) < TH
        ok &= check(f"fm {p_}/{q_}", -2, Av, om, Iv, cc, {1: pair_at(dfm, vals, 1)})
print(f"\nmembers checked: {len(members)}")
print("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
