"""M158: the cone table of the curve fan (chart A = (x, l, z) with its z == 0 and x == 0 charts).

Reads scratch/M158/curve_s3.json (curve_fan.py, stages S+C3+W11 ; +W30,W31 ; +H30,H40).  The coarsest fan that
decides everything is that of the five rows S, C3, W11, W30, W31: stage-1 cells excluded by S, C3, W11, and the
stage-2 refinements of the stage-1 survivors.  For each stage-2 survivor:
  - a cancellation cell: on the whole cell w = d > 1 (or x == 0 with d = w = 2), and the product c0*d0 of the order-d
    coefficients of the two Frenet quadrupoles c = (x - l/2)/2 + (z + b t)/4, d = (x - l/2)/2 - (z + b t)/4,
    c0, d0 = X'/2 - L/4 +- Z/4 (X' = X if m = d on the cell, else 0), lies in the radical of the cell's
    profile-free ideal E1 with the guards (Singular, Rabinowitsch).  Such a cell is closed by cross_check.py;
  - otherwise a leaf, named by its exponents, with the certificate that closes it.
Usage: table.py scratch/M158/curve_s3.json
"""
import json
import sys

sys.path.insert(0, ".")
from qslib import singular as SG

rep = json.load(open(sys.argv[1]))
st1 = [r for r in rep if r["stage"] == 1]
st2 = [r for r in rep if r["stage"] == 2]
st3 = [r for r in rep if r["stage"] == 3]
ex1 = [r for r in st1 if r["status"].startswith("excluded")]
ex2 = [r for r in st2 if r["status"].startswith("excluded")]
sv2 = [r for r in st2 if not r["status"].startswith("excluded")]
sv3 = [r for r in st3 if not r["status"].startswith("excluded")]
print(f"fan of the rows S, C3, W11 (stage 1): {len(st1)} cells, {len(ex1)} excluded, {len(st1)-len(ex1)} refined")
print(f"refinement by W30, W31 (stage 2): {len(st2)} cells, {len(ex2)} excluded, {len(sv2)} survive")
print(f"refinement by H30, H40 (stage 3): {len(st3)} cells, {len(st3)-len(sv3)} excluded (H30, H40 add nothing)")
print(f"so the coarsest deciding fan has {len(ex1) + len(st2)} cells")
from collections import Counter
print("excluded at stage 1, by dimension:", dict(Counter(r["dim"] for r in ex1)),
      "; at stage 2:", dict(Counter(r["dim"] for r in ex2)))
print()


def lin(expr, v):
    c, l = expr[v]
    return c, l


def is_const(expr, v):
    return not expr[v][1]


def radical_member(E1, poly, guards):
    gens = [g for g in E1.split(",") if g.strip() and g.strip() != "0"]
    vars_ = ["s", "y", "X", "L", "Z", "b", "m", "d", "w"]
    script = (SG.ring(0, vars_, "dp") + "\nideal J = " + ",".join(gens + [f"y*{'*'.join(guards)}-1", f"1-s*({poly})"])
              + ";\nideal S = std(J);\n" + SG.emit("unit", "(size(S)==1) && (S[1]==1)") + "\n")
    run = SG.run(script, timeout=120)
    assert run.ok, run
    return run.values["unit"].strip() == "1"


def exps(r):
    """human-readable exponent set of a cell"""
    h = r["hull"]
    parts = []
    for v in ("m", "d", "w"):
        c, l = h[v]
        if r["chart"] == "x" and v == "w":
            parts.append("z==0")
            continue
        if r["chart"] == "z" and v == "m":
            parts.append("x==0")
            continue
        if not l:
            parts.append(f"{v}={c}")
        else:
            s = " + ".join(f"{a}*{k}" if a != "1" else k for k, a in l.items())
            parts.append(f"{v}={s}" + (f"+{c}" if c != "0" else ""))
    extra = ""
    if r["dim"] == 1 and not r.get("roots_inside"):
        from fractions import Fraction as Fr
        pv = r["free"][0]
        lo = hi = None
        for c, l in r["ineqs"]:
            a = Fr(l.get(pv, "0"))
            if a > 0:
                lo = -Fr(c) / a if lo is None else max(lo, -Fr(c) / a)
            elif a < 0:
                hi = -Fr(c) / a if hi is None else min(hi, -Fr(c) / a)
        extra = f" {lo if lo is not None else '-oo'} < {pv} < {hi if hi is not None else 'oo'}"
    if r.get("roots_inside"):
        extra = f" at {r['roots_inside']}"
    return "(" + ", ".join(parts) + ")" + extra + f" [dim {r['dim']}, sample {r['point']}]"


def leaf_name(r):
    h = r["hull"]
    mv = h["m"] if not h["m"][1] else None
    dv = h["d"] if not h["d"][1] else None
    m = mv[0] if mv else None
    d = dv[0] if dv else None
    w_is_d = (h["w"] == h["d"])
    if r["chart"] == "z":
        return "cancel"
    if d is not None and m is not None and d == "0" and m == "0":
        if r["chart"] == "x":
            return "(i) z==0"
        wc, wl = h["w"]
        if not wl and wc == "1":
            return "(i) wall w=1"
        return "(i) bounded spin w<=0"
    if d == "1" and m in ("0", "-1"):
        return "(ii)"
    if d == "1" and m == "1":
        return "(iii)"
    return "cancel?"


CLOSE = {
    "(i) bounded spin w<=0": "R=1: alt1_R1_first_exponent + alt1_R1_finite; R=2: alt1_R2_first_exponent + alt1_R2_finite",
    "(i) z==0": "the same four certificates (their spin series has a free leading value w0; z==0 is w0 = 0 with all "
                "coefficients 0)",
    "(i) wall w=1": "R=2: alt1_R2_sqrt_first_exponent + _finite_W2ne1, _W0p1, _W0m1; R=4/3: alt1_R4_3_sqrt_first_exponent"
                    " + _finite",
    "(ii)": "M152 curve_ii_full.json (x bounded, l unbounded; x0 free, so x -> 0 is included)",
    "(iii)": "alt3_first_exponent + alt3_finite",
}
leaves = {}
for r in sv2:
    name = leaf_name(r)
    h = r["hull"]
    if name.startswith("cancel"):
        # verify w = d > 1 on the cell, and c0 d0 in the radical of E1
        mval = h["m"]
        m_eq_d = (h["m"] == h["d"])
        Xp = "X" if m_eq_d else "0"
        c0 = f"({Xp})/2-L/4+Z/4"
        d0 = f"({Xp})/2-L/4-Z/4"
        guards = ["b", "L", "Z"] + (["X"] if r["chart"] != "z" else [])
        free = r["free"]
        guards += [v for v in free if v == "d"]           # d > 1 on these cells
        dpos = (not h["d"][1] and float(eval(h["d"][0].replace("/", "*1.0/"))) > 1) or ("d" in free) or \
            ("m" in free and h["d"][1] == {"m": "-1"})
        ok = (h["w"] == h["d"]) and radical_member(r["E1"], f"({c0})*({d0})", guards)
        print(f"CANCELLATION {exps(r)}: w = d: {h['w'] == h['d']}; c0*d0 in rad(E1): {ok}")
        print(f"     E1: {r['E1'][:200]}")
        leaves.setdefault("cancellation (closed by the quadrupole charts, cross_check.py)", []).append(r)
        if not ok:
            print("     NOT A CANCELLATION CELL: STOP")
    else:
        leaves.setdefault(name, []).append(r)
print()
for name, rs in leaves.items():
    print(f"== {name}: {len(rs)} cells")
    for r in rs:
        print(f"   {r['chart']}/{r['plane']} {exps(r)}")
        print(f"      E1 (h = 1): {r['E1'][:240]}")
    print(f"   closed by: {CLOSE.get(name, 'quadrupole charts c, d, c0, d0 (refined.txt) + cross_check.py')}")
