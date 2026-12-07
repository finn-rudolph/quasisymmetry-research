#!/usr/bin/env python3
"""Referee of M155: the finite (clause C) coefficient equations recomputed with my own engine (engine.py).

usage: finite.py CASE         CASE in R1, R2, S43, S2nz, S2p1, S2m1, III
Series with symbolic coefficients (zero at the gaps of the semigroup), scaled truncation M; the coefficient
equations name[k] for the lane's order ranges.  Writes review/fin_<CASE>.json: {"eqs": {name[k]: str},
"vars": [...], "used": [...]} and reports which coefficient symbols occur (they must lie within the lane's chart).
"""
import json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import Eng, EngP, load_twisted, NAMES, CONSTS
from flint import fmpq

HERE = Path(__file__).resolve().parent
ORD_BOUNDED = {n: (0, 3) for n in NAMES}
ORD_Q = {"R0_Xi": (0, 5), "R1_W12": (-1, 4), "R2_W21": (-1, 4), "R3_H04": (0, 5), "R4_H13": (0, 5),
         "R5_H22": (0, 5), "R6_H31": (0, 5), "R7_H40": (0, 5), "Du": (0, 5), "Dv": (0, 5), "De": (-1, 4),
         "Da": (0, 6)}
ORD_R = {"R0_Xi": (0, 9), "R1_W12": (-5, 4), "R2_W21": (-5, 4), "R3_H04": (0, 9), "R4_H13": (0, 9),
         "R5_H22": (0, 9), "R6_H31": (0, 9), "R7_H40": (0, 9), "Du": (0, 9), "Dv": (0, 9), "De": (-5, 4),
         "Da": (0, 14)}
ORD_III = {"R0_Xi": (-3, 1), "R1_W12": (-3, 1), "R2_W21": (-3, 1), "R3_H04": (-4, 1), "R4_H13": (-4, 1),
           "R5_H22": (-4, 1), "R6_H31": (-4, 1), "R7_H40": (-4, 1), "Du": (-2, 1), "Dv": (-2, 1),
           "De": (-3, 1), "Da": (-2, 1)}
GAPS10 = {1, 2, 4, 7}
CASES = {
    # e, shifts (x, l, w), leading (x0, l0, w0), orders, gaps, nlane (coefficients declared by the lane)
    "R1": dict(e=1, sh=(0, 0, 0), lead=("1", "1", None), ords=ORD_BOUNDED, gaps=set(), nlane=4),
    "R2": dict(e=1, sh=(0, 0, 0), lead=("1", "2", None), ords=ORD_BOUNDED, gaps=set(), nlane=4),
    "S43": dict(e=2, sh=(0, 0, 1), lead=("1", "4/3", None), ords=ORD_Q, gaps=set(), nlane=9),
    "S2nz": dict(e=2, sh=(0, 0, 1), lead=("1", "2", None), ords=ORD_Q, gaps=set(), nlane=9),
    "S2p1": dict(e=10, sh=(0, 0, 5), lead=("1", "2", "1"), ords=ORD_R, gaps=GAPS10, nlane=25),
    "S2m1": dict(e=10, sh=(0, 0, 5), lead=("1", "2", "-1"), ords=ORD_R, gaps=GAPS10, nlane=25),
    "III": dict(e=2, sh=(1, 1, 1), lead=(None, None, None), ords=ORD_III, gaps=set(), nlane=7),
}


def eval_consts(poly):
    """a Singular polynomial string whose constants were replaced by (p/q): expand to a polynomial string in TW"""
    from flint import fmpq_mpoly_ctx
    from engine import TW
    ctx = fmpq_mpoly_ctx.get(tuple(TW), "degrevlex")
    g = dict(zip(TW, ctx.gens()))
    return eval(poly.replace("^", "**"), {"__builtins__": {}}, {**g, "fmpq": fmpq}) if False else _ev(poly, ctx, g)


def _ev(poly, ctx, g):
    out = ctx.constant(0)
    for term in re.findall(r"[+-]?[^+-]+", poly.replace(" ", "").replace("(-", "(~")):
        co = fmpq(1)
        mono = ctx.constant(1)
        sign = -1 if term.startswith("-") else 1
        term = term.lstrip("+-")
        for f in term.split("*"):
            m = re.fullmatch(r"\((~?)(\d+)(/(\d+))?\)(\^(\d+))?", f)
            if m:
                v = fmpq(int(m.group(2)), int(m.group(4) or 1)) * (-1 if m.group(1) else 1)
                co *= v ** int(m.group(6) or 1)
            elif re.fullmatch(r"\d+(/\d+)?", f):
                co *= fmpq(*map(int, f.split("/")))
            else:
                m = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                mono = mono * g[m.group(1)] ** int(m.group(3) or 1)
        out = out + mono * co * sign
    return out


def num(v):
    return fmpq(*map(int, v.split("/")))


def main(case, M=None, mode="exact"):
    """mode exact: symbols x_i for i < nlane, x_i = 0 beyond (the lane's chart; whether the declared coefficients
    depend on x_i, i >= nlane, is tested by mode tail: random rationals for every constant and every x_i with
    i < nlane, symbols for nlane <= i < M)"""
    import random
    random.seed(155)
    cfg = CASES[case]
    e, (sx, sl, sw) = cfg["e"], cfg["sh"]
    tw = load_twisted()
    # scaled truncation: enough for the highest order + the largest shift (checked below)
    syms = []
    for k in "xlw":
        for i in range(40):
            if i in cfg["gaps"] or (i == 0 and cfg["lead"]["xlw".index(k)] is not None):
                continue
            if (mode in ("exact", "prec")) == (i < cfg["nlane"]):
                syms.append(f"{k}{i}")
    names = syms + CONSTS
    rnd = {}

    def make(M):
        eng = (EngP if mode == "prec" else Eng)(names, M, e, None, -sl, None)
        g = eng.g

        def ser(k, s):
            co = []
            for i in range(cfg["nlane"] if mode == "prec" else M):
                if i in cfg["gaps"]:
                    co.append(eng.zero)
                elif i == 0 and cfg["lead"]["xlw".index(k)] is not None:
                    co.append(eng.ctx.constant(num(cfg["lead"]["xlw".index(k)])))
                elif f"{k}{i}" in g:
                    co.append(g[f"{k}{i}"])
                elif mode in ("exact", "prec"):
                    co.append(eng.zero)
                else:
                    r = rnd.setdefault(f"{k}{i}", fmpq(random.randint(-50, 50), random.randint(1, 9)))
                    co.append(eng.ctx.constant(r))
            return eng.series(co, s)
        eng.setup(ser("x", sx), ser("l", sl), ser("w", sw))
        if mode not in ("exact", "prec"):
            for cn in CONSTS:
                r = rnd.setdefault(cn, fmpq(random.randint(-50, 50), random.randint(1, 9)))
            eng.consts_value = {cn: rnd[cn] for cn in CONSTS}
        return eng
    eqs = {}
    used = set()
    for nm in NAMES:
        t0 = time.time()
        lo, hi = cfg["ords"][nm]
        s = make(1).evaluate(tw[nm]["poly"])[1]     # the shift does not depend on M
        Mr = M or (hi + s + 1)
        if mode == "prec":
            Mr = hi + s + 1     # a cap: nothing beyond the declared orders is computed
        eng = make(Mr)
        poly = tw[nm]["poly"]
        if mode not in ("exact", "prec"):
            # constants -> the random values (textual substitution on the Singular string)
            import re as _re
            poly = _re.sub(r"\b(" + "|".join(sorted(CONSTS, key=len, reverse=True)) + r")\b",
                           lambda m_: f"({rnd[m_.group(1)]})", poly)
            poly = str(eval_consts(poly))
        Q = eng.evaluate(poly)
        F, s2 = Q
        assert s2 == s and hi + s < len(F), f"{nm}: order {hi} beyond the precision (scaled {len(F)}, shift {s})"
        for m in range(-s, lo):
            assert F[m + s] == 0, f"{nm}: nonzero coefficient at p^{m} below the declared range"
        for m in range(lo, hi + 1):
            c = eng.coeff_at(Q, m)
            eqs[f"{nm}[{m}]"] = str(c)
            for v, d in zip(names, c.degrees()):
                if d > 0 and v not in CONSTS:
                    used.add(v)
        print(f"{nm}: shift {s}, M {Mr}, orders {lo}..{hi} ({time.time()-t0:.1f} s)", flush=True)
        del eng, Q, F
        import gc; gc.collect()
    if mode not in ("exact", "prec"):
        print("tail mode: coefficient symbols x_i (i >= nlane) occurring in the declared coefficients:",
              sorted(used) if used else "none")
        return
    bad = sorted(v for v in used if int(v[1:]) >= cfg["nlane"])
    print("coefficient symbols used:", sorted(used, key=lambda v: (v[0], int(v[1:]))))
    print("symbols beyond the lane's chart:", bad if bad else "none")
    (HERE / f"fin_{case}.json").write_text(json.dumps({"eqs": eqs, "vars": names, "used": sorted(used)}))


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], None, a[1] if len(a) > 1 else "exact")
