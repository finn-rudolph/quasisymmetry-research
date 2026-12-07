#!/usr/bin/env python3
"""M157 referee, items 2-3 on the type-(iii) chart, in my engine fj.py (formal jets):
  * lowest coefficients of M146's 12 residuals (R0..R7 from rows_jet.txt; Du, Dv, De from field.txt, cleared as M155;
    Da), of the raw frame rows (res_L45.json: L4_W11, L4_H03, L5_*; X64's C3);
  * De_low versus c0 d0 W11_low / 32 (the pivot), at the leading relations;
  * the S = 4 branch: Singular, lowest-order systems of several residual sets, generic w0 and on w0 = +-2 x0."""
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import fj  # noqa: E402
from fj import S, D, ctx, g  # noqa: E402
from w11_iii_own import to_leading, fac, lg, LN  # noqa: E402
from flint import fmpq  # noqa: E402
from qslib import singular  # noqa: E402

ROOT = fj.ROOT
t0 = time.time()


def read_polys(path):
    txt = path.read_text()
    return {m.group(1): fj.parse_sing(m.group(2)) for m in re.finditer(r"poly (\w+) = ([^;]*);", txt)}


CJ, EJ = fj.CJ, fj.EJ
env = {"t": fj.t, "ti": fj.tinv, "c": fj.c, "ci": fj.ci, "d": fj.d, "di": fj.di, "a": fj.a,
       "u": CJ[1] * fj.ci, "v": EJ[1] * fj.di}
for j in range(2, 7):
    env[f"r{j}"] = CJ[j] * fj.ci
    env[f"s{j}"] = EJ[j] * fj.di
env["e"] = (env["r2"] - env["s2"]) * fmpq(1, 2)


def lowest(q, name):
    q = S(fj.normal_inv(q.F), q.s)
    co = fj.by_p(q)
    k = min(co)
    f = co[k]
    deg = f.degrees()
    if deg[fj.IDX["iG"]] or deg[fj.IDX["iH"]]:
        raise SystemExit(f"{name}: inverse of c or d left in the lowest coefficient")
    return k, to_leading(fj.at_leading(f))


fld = read_polys(ROOT / "swarm/M146/attach/rows/field.txt")
rows = read_polys(ROOT / "swarm/M146/attach/rows/rows_jet.txt")
low = {}
A = fj.eval_frame(fld["A"], env)
De_ch = fj.eval_frame(fld["D_e"], env)
cdt = fj.c * fj.d * fj.t
Be = (env["r3"] - env["u"] * env["r2"] - env["s3"] + env["v"] * env["s2"]) * fmpq(1, 2) - De_ch
low["De"] = lowest(cdt * cdt * Be, "De")
low["Du"] = lowest(cdt * ((env["r2"] + env["s2"]) * fmpq(1, 2) - A), "Du")
low["Dv"] = lowest(cdt * ((env["r2"] + env["s2"]) * fmpq(1, 2) - A), "Dv")   # Dv = Du on eta = (r2-s2)/2
low["Da"] = lowest(D(fj.a) - (S(g["hF"]) - fj.a * fj.a - fj.t * fj.c * (2 * fj.dl)), "Da")
for nm in ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]:
    low[nm] = lowest(fj.eval_frame(rows[nm], env), nm)
    print(f"  {nm} done ({time.time()-t0:.0f}s)", flush=True)
low["W11"] = lowest(fj.eval_frame(fj.res_row("L4_W11"), fj.FRAME), "W11")
low["C3"] = lowest(fj.eval_frame(fj.c3_row(), fj.FRAME), "C3")
for nm in ["L4_H03", "L5_W12", "L5_W21", "L5_H04", "L5_H13", "L5_H22", "L5_H31", "L5_H40"]:
    low["raw_" + nm] = lowest(fj.eval_frame(fj.res_row(nm), fj.FRAME), nm)
print(f"evaluated ({time.time()-t0:.0f}s)")
for nm, (k, f) in low.items():
    print(f"{nm}: lowest p^{k}, {len(f)} terms")

x0, l0, w0 = lg["x0"], lg["l0"], lg["w0"]
rel = {"l0": -2 * x0, "omF": 10 * w0 ** 2 - 40 * x0 ** 2}


def at(f, r):
    return f.compose(*[r.get(n, lg[n]) for n in LN])


print("De lowest at the leading relations:", fac(at(low["De"][1], rel)))
c0 = (x0 - l0 * fmpq(1, 2) + w0) * fmpq(1, 2)
d0 = (x0 - l0 * fmpq(1, 2) - w0) * fmpq(1, 2)
print("orders: De", low["De"][0], " W11", low["W11"][0], " (W11 here uncleared; cleared by t: +2)")
diff = low["De"][1] - c0 * d0 * low["W11"][1] * fmpq(1, 32)
print("De_low - c0 d0 W11_low/32: ", "0" if diff == 0 else f"{len(diff)} terms;", "at the leading relations:",
      fac(at(diff, rel)))
print("Du lowest at the leading relations:", fac(at(low["Du"][1], rel)))

# ---- Singular: lowest-order systems
SETS = {
    "M146 twelve (R0..R7, Du, Dv, De, Da)": ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31",
                                            "R7_H40", "Du", "Dv", "De", "Da"],
    "M146 twelve + raw W11": ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40", "Du",
                              "Dv", "De", "Da", "W11"],
    "M146 R0..R7 + C3 + Da (no W11)": ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31",
                                       "R7_H40", "C3", "Da"],
    "raw frame rows C3, Da, H03, L5 (no W11)": ["C3", "Da"] + ["raw_" + n for n in ["L4_H03", "L5_W12", "L5_W21",
                                                "L5_H04", "L5_H13", "L5_H22", "L5_H31", "L5_H40"]],
    "raw frame rows with W11": ["C3", "Da", "W11"] + ["raw_" + n for n in ["L4_H03", "L5_W12", "L5_W21", "L5_H04",
                                                      "L5_H13", "L5_H22", "L5_H31", "L5_H40"]],
}
VARS = [n for n in LN if n not in ("x0", "w0", "l0")] + ["l0", "w0", "x0", "ih"]
ELIM = "*".join(n for n in LN if n not in ("x0", "w0", "omF", "l0")) + "*ih"


def sing(f):
    return str(f).replace("**", "^")


for side, wsub in (("generic w0", None), ("w0 = 2 x0 (d0 = 0)", 2), ("w0 = -2 x0 (c0 = 0)", -2)):
    for tag, names in SETS.items():
        polys = []
        for nm in names:
            f = low[nm][1]
            if wsub is not None:
                f = f.compose(*[wsub * x0 if n == "w0" else lg[n] for n in LN])
            if f != 0:
                polys.append(sing(f))
        script = f"""
ring r = 0, ({','.join(VARS)}), dp;
ideal I = {', '.join(polys)}, ih*dl*x0 - 1;
ideal G = std(I);
{singular.emit("unit", "(reduce(1, G) == 0)")}
ideal E = eliminate(I, {ELIM});
{singular.emit("elim", "E")}
"""
        run = singular.run(script, timeout=500, max_rss_gb=2, cores="0-11")
        if not run.ok:
            print(f"[{side}] {tag}: NOT OK ({run.reason}) -- unfinished, no result")
            continue
        print(f"[{side}] {tag}: unit = {run.values['unit']}; eliminant in (omF, l0, w0, x0): {run.values['elim']}"
              f"  ({run.seconds:.1f}s)", flush=True)
print(f"total {time.time()-t0:.0f}s")
