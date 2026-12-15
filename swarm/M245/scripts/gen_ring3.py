"""M245 stage B: normal forms of the atoms of R32 (b = 0, tilt law) as polynomials in the differential generators
w, iw, x_n, y_n, s, f_n over the profile constants, WITHOUT the relation w·iw = 1, so that every Rep lemma is
closed by `ring`. Emits QS/Lib/RankRowsRing3Data.lean (definitions) and QS/Lib/RankRowsRing3Rep.lean (Rep lemmas).
Derivation: Dw = 2 w x0, Div = -2 iw x0, Dx_n = x_{n+1}, Dy_n = y_{n+1}, Ds = -h - 2 y0 iw, Df_n = f_{n+1}."""
import json
import re
import sys
from pathlib import Path
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr

ROOT = Path(__file__).resolve().parents[3]
LP = ROOT / "lean-pressure"
N = 8
w, v, s = sp.symbols("w v s")
X = sp.symbols(f"x0:{N}")
Y = sp.symbols(f"y0:{N}")
F = sp.symbols(f"f0:{N}")
ch, ce, cj, cd3, ca3, cI, P, P1, A1 = sp.symbols("ch ce cj cd3 ca3 cI P P1 A1")
Hs = {(a, b): sp.Symbol(f"H{a}{b}") for a in range(6) for b in range(6)}
GENS = [w, v, s] + list(X) + list(Y) + list(F)
CONSTS = [ch, ce, cj, cd3, ca3, cI, P, P1, A1] + list(Hs.values())
Ds = -ch - 2 * Y[0] * v


def D(e):
    e = sp.expand(e)
    r = sp.diff(e, w) * 2 * w * X[0] + sp.diff(e, v) * (-2 * v * X[0]) + sp.diff(e, s) * Ds
    for n in range(N - 1):
        r += sp.diff(e, X[n]) * X[n + 1] + sp.diff(e, Y[n]) * Y[n + 1] + sp.diff(e, F[n]) * F[n + 1]
    for g in (X[N - 1], Y[N - 1], F[N - 1]):
        assert sp.diff(e, g) == 0, "raise N"
    return sp.expand(r)


NAME = {"w₂": "W2", "n₂": "N2", "l₂": "L2", "w₃": "W3", "n₃": "N3", "l₃": "L3"}


def tr(lean):
    t = lean
    t = re.sub(r"deriv \(coeff \((\w+) d\) (\d) (\d)\) l", lambda m: f"DA_{NAME[m.group(1)]}_{m.group(2)}{m.group(3)}", t)
    t = re.sub(r"coeff \((\w+) d\) (\d) (\d) l", lambda m: f"A_{NAME[m.group(1)]}_{m.group(2)}{m.group(3)}", t)
    t = t.replace("deriv (d.f 2) l", "f1").replace("d.f 2 l", "f0")
    t = t.replace("deriv d.s l", "Ds_")
    t = t.replace("(d.K l)⁻¹", "v").replace("d.K l", "w")
    t = t.replace("d.L₀ l", "x0").replace("d.τ l", "(y0 + cI)").replace("d.s l", "s")
    t = re.sub(r"d\.c\.higher (\d) (\d)", r"H\1\2", t)
    for a, b in (("d.c.P₁", "P1"), ("d.c.A₁", "A1"), ("d.c.d₃", "cd3"), ("d.c.a₃", "ca3"), ("d.c.e", "ce"),
                 ("d.c.h", "ch"), ("d.c.j", "cj"), ("d.c.I", "cI"), ("d.c.P", "P")):
        t = t.replace(a, b)
    t = t.replace("^", "**")
    assert "d." not in t and "⁻¹" not in t and "deriv" not in t and "coeff" not in t, t
    return t


ATOM = {}


def ev(lean):
    t = tr(lean)
    ns = {"w": w, "v": v, "s": s, "Ds_": Ds, "f0": F[0], "f1": F[1], "x0": X[0], "y0": Y[0], "ch": ch, "ce": ce,
          "cj": cj, "cd3": cd3, "ca3": ca3, "cI": cI, "P": P, "P1": P1, "A1": A1}
    ns.update({f"H{a}{b}": Hs[a, b] for (a, b) in Hs})
    for k, e in ATOM.items():
        ns["A_" + k] = e
        ns["DA_" + k] = D(e)
    return sp.expand(parse_expr(t, local_dict=ns))


M225 = {
    "W2_20": "-(1 / 2) * (d.L₀ l * (d.K l)⁻¹)",
    "W2_11": "1 / 2 * (d.K l * (d.c.h + deriv d.s l))",
    "W2_02": "1 / 2 * (d.K l * d.L₀ l)",
    "N2_20": "1 / 2 * (d.L₀ l ^ 2 * (d.K l)⁻¹ + d.K l * (d.c.h + deriv d.s l + d.τ l * (d.K l)⁻¹) ^ 2 - 2 + "
             "d.c.P * d.c.h) - deriv (coeff (w₂ d) 2 0) l - (d.c.h + deriv d.s l) * coeff (w₂ d) 1 1 l",
    "N2_11": "d.L₀ l * d.τ l + d.K l * (d.c.h + deriv d.s l + d.τ l * (d.K l)⁻¹) * d.L₀ l - "
             "deriv (coeff (w₂ d) 1 1) l - 2 * (d.c.h + deriv d.s l) * coeff (w₂ d) 0 2 l",
    "N2_02": "1 / 2 * (d.K l * d.τ l ^ 2) + 1 / 2 * (d.K l * d.L₀ l ^ 2) - deriv (coeff (w₂ d) 0 2) l",
    "L2_11": "1 + 2 * coeff (n₂ d) 2 0 l",
    "L2_02": "coeff (n₂ d) 1 1 l / 2",
}
A = json.loads((ROOT / "swarm/M245/scripts/stageA.json").read_text())
ORDER = []
for k in ["W2_20", "W2_11", "W2_02", "N2_20", "N2_11", "N2_02", "L2_11", "L2_02"]:
    ATOM[k] = ev(M225[k]); ORDER.append(k)
for k in ["W3_30", "W3_21", "W3_12", "W3_03", "N3_30", "N3_21", "N3_12", "N3_03"]:
    src = A[k.replace("W3", "w₃").replace("N3", "n₃")]
    ATOM[k] = ev(src); ORDER.append(k)
area = {ij: ev(A[f"A₃_{ij}"]) for ij in ("20", "11", "02")}
ATOM["L3_21"] = area["20"]; ATOM["L3_12"] = sp.expand(area["11"] / 2); ATOM["L3_03"] = sp.expand(area["02"] / 3)
ORDER += ["L3_21", "L3_12", "L3_03"]
ATOM["E2B3"] = ev(A["E₂B₃_12"]); ATOM["E1B3"] = ev(A["E₁B₃_03"]); ORDER += ["E2B3", "E1B3"]
R32 = sp.expand(ATOM["E2B3"] - 3 * ATOM["E1B3"])
for k in ORDER:
    print(k, len(sp.Add.make_args(ATOM[k])), file=sys.stderr)

# --- independent check of the whole identity (mod w·iw = 1) before any Lean
x0, x1, y0, y1 = X[0], X[1], Y[0], Y[1]
H22, H13, H04 = Hs[2, 2], Hs[1, 3], Hs[0, 4]
m = -s
G = x0**2 + y0**2
E = G + w / 4
Q = sp.expand(4 * D(E) + 2 * ce * w * m)
S_ = x0 * Y[1] - y0 * X[1] + (E + G) * y0
a_ = sp.expand(D(S_) + sp.Rational(3, 2) * ce * (w * m * y0 - x0))
phi = sp.expand(w * (H22 / 2 + 3 * H13 * m / 2 + 3 * H04 * m**2) + 3 * H04 * v
                + ce * (2 * w * y0 + w * (2 * cI + P / 2 - sp.Rational(1, 2)) - cI**2 + G) / 4)
init20 = (4 * cI + 6 * P * ch * y0 - 2 * P - 10 * y0 + w * (ca3 - 3 * cd3 * s + 3 * ce * s**2 - cj * s**3)
          + (8 * cI**2 * y0 - 2 * cI * X[1] - 8 * cI * y0**2 + ce - cj * s - 8 * x0**2 * y0 - 2 * x0 * Y[1]
             + 2 * X[1] * y0 - 16 * y0**3 - Y[2]) * v)
R20 = sp.expand(2 * w * F[1] + init20)
LHS = sp.expand(R32 + 4 * (D(a_) - phi) + 2 * cI * D(Q) + (2 * y0 * D(Q) - (2 * x0 * y0 - Y[1]) * Q) / 3)
RHS = sp.expand(w / 6 * D(D(R20)))
L_ = {ch: 1, cj: 0, cd3: 0}
diff = sp.expand((LHS - RHS).subs(L_))
red = sp.expand(sp.together(diff.subs(v, 1 / w)) * w**12)
print("identity mod w·iw = 1 in L:", sp.simplify(red) == 0, file=sys.stderr)
q, r = sp.div(sp.Poly(diff, *GENS), sp.Poly(w * v - 1, *GENS))
print("remainder zero:", r.is_zero, file=sys.stderr)
json.dump({"cofactor_terms": len(q.terms())}, sys.stderr)
(ROOT / "swarm/M245/scripts/ring3.txt").write_text(
    "\n".join(f"{k} := {sp.sstr(ATOM[k])}" for k in ORDER) + f"\nCOFACTOR := {sp.sstr(q.as_expr())}\n")

# ---------------------------------------------------------------- Lean emission
CN = {ch: "d.c.h", ce: "d.c.e", cj: "d.c.j", cd3: "d.c.d₃", ca3: "d.c.a₃", cI: "d.c.I", P: "d.c.P", P1: "d.c.P₁",
      A1: "d.c.A₁"}
CN.update({Hs[a, b]: f"d.c.higher {a} {b}" for (a, b) in Hs})


def lean_const(c):
    c = sp.expand(c)
    if c == 0:
        return "0"
    parts = []
    for mon, r in sp.Poly(c, *CONSTS).terms():
        r = sp.Rational(r)
        num = f"({r.p} : ℝ)" if r.q == 1 else f"(({r.p} : ℝ) / {r.q})"
        fac = [num]
        for g, e in zip(CONSTS, mon):
            if e:
                fac.append(CN[g] + (f" ^ {e}" if e > 1 else ""))
        parts.append(" * ".join(fac))
    return " + ".join(parts)


def gen_ring(g):
    if g == w: return "gw d J"
    if g == v: return "gv d J"
    if g == s: return "gs d J"
    for n in range(N):
        if g == X[n]: return f"gx d hJ {n}"
        if g == Y[n]: return f"gy d hJ {n}"
        if g == F[n]: return f"gF d hJ {n}"
    raise ValueError(g)


def gen_real(g, pt="p", hj="hreg.isOpen"):
    if g == w: return f"d.K ↑{pt}"
    if g == v: return f"(d.K ↑{pt})⁻¹"
    if g == s: return f"d.s ↑{pt}"
    if g == X[0]: return f"d.L₀ ↑{pt}"
    if g == Y[0]: return f"(d.τ ↑{pt} - d.c.I)"
    if g == F[0]: return f"d.f 2 ↑{pt}"
    for n in range(1, N):
        if g == X[n]: return f"ev {pt} (gx d {hj} {n})"
        if g == Y[n]: return f"ev {pt} (gy d {hj} {n})"
        if g == F[n]: return f"ev {pt} (gF d {hj} {n})"
    raise ValueError(g)


def lean_poly(e, ctx):
    e = sp.expand(e)
    if e == 0:
        return "0"
    terms = sp.Poly(e, *GENS).terms()
    out = []
    for mon, c in terms:
        fac = []
        for g, k in zip(GENS, mon):
            if k:
                base = gen_ring(g) if ctx == "ring" else gen_real(g)
                fac.append(f"{base} ^ {k}" if k > 1 else base)
        cst = lean_const(c)
        if ctx == "ring":
            out.append(" * ".join([f"cst J ({cst})"] + fac))
        else:
            out.append(" * ".join([f"({cst})"] + fac))
    return "\n    + ".join(out)


DEFNAME = {k: "e" + k.replace("_", "_") for k in ORDER}
TARGET = {"W2_20": "coeff (w₂ d) 2 0", "W2_11": "coeff (w₂ d) 1 1", "W2_02": "coeff (w₂ d) 0 2",
          "N2_20": "coeff (n₂ d) 2 0", "N2_11": "coeff (n₂ d) 1 1", "N2_02": "coeff (n₂ d) 0 2",
          "L2_11": "coeff (l₂ d) 1 1", "L2_02": "coeff (l₂ d) 0 2",
          "E2B3": "coeff (d.E₂ (d.before 3)) 1 2", "E1B3": "coeff (d.E₁ (d.before 3)) 0 3"}
for k in ORDER:
    if k[:2] in ("W3", "N3", "L3"):
        nm = {"W3": "w₃", "N3": "n₃", "L3": "l₃"}[k[:2]]
        TARGET[k] = f"coeff ({nm} d) {k[3]} {k[4]}"
FIRST = {"W2_20": "rw [cf_w₂_20 hb p (K_ne hreg p)]", "W2_11": "rw [cf_w₂_11 hb p (K_ne hreg p)]",
         "W2_02": "rw [cf_w₂_02 hb p (K_ne hreg p)]", "N2_20": "rw [cf_n₂_20 hb p (K_ne hreg p)]",
         "N2_11": "rw [cf_n₂_11 hb p (K_ne hreg p)]", "N2_02": "rw [cf_n₂_02 hb p (K_ne hreg p)]",
         "L2_11": "rw [cf_l₂_11 hb]", "L2_02": "rw [cf_l₂_02 hb]",
         "L3_21": "simp only [cf_l₃_21, cf_A₃_20 hb]", "L3_12": "simp only [cf_l₃_12, cf_A₃_11 hb]",
         "L3_03": "simp only [cf_l₃_03, cf_A₃_02 hb]",
         "E2B3": "rw [cf_E₂B₃_12 hb p]", "E1B3": "rw [cf_E₁B₃_03 hb p]"}
for k in ORDER:
    if k[:2] in ("W3", "N3"):
        nm = {"W3": "w₃", "N3": "n₃"}[k[:2]]
        FIRST[k] = f"rw [cf_{nm}_{k[3:]} hb p]"

PUSH = ("map_add, map_sub, map_mul, map_neg, map_pow, map_ofNat, Derivation.leibniz, Derivation.leibniz_pow, "
        "smul_eq_mul, nsmul_eq_mul, δ_cst, δ_gw hreg, δ_gv hreg, δ_gs₀ hreg hric hb, δ_gx, δ_gy, δ_gF, ev_cst, "
        "ev_gw hreg p, ev_gv hreg p, ev_gx0 hreg p, ev_gy0 hreg p, ev_gs hreg p, ev_gF0 hreg hb p, "
        "Nat.cast_ofNat, Nat.cast_one, Nat.reduceSub, Nat.reduceAdd, pow_one, pow_zero, one_mul, mul_one, "
        "zero_add, mul_zero, zero_mul, add_zero, sub_zero, neg_zero")

elem = """module

public import QS.Lib.RankRowsRing3
import Mathlib.Tactic.Ring

/-! M245. **The coefficients of the recursion of 12 through degree three as differential polynomials** (`b = 0`,
tilt law): normal forms in the generators of `RankRowsRing3` (`w, iw, xₙ, yₙ, s, fₙ`), and their `Rep` lemmas.
`eR32` represents the row `R₃₂`. Generated by `swarm/M245/scripts/gen_ring3.py` (sympy, without the relation
`w · iw = 1`, so that each `Rep` lemma closes by `ring`); every lemma is proved here. -/

@[expose] public section

namespace QS.RankRows

open QS.Pressure QS.RankOne QS.PressureRowModel QS.RankDisk

noncomputable section

set_option linter.unusedSimpArgs false
set_option linter.unusedVariables false

variable {d : Data} {J : Set ℝ}

"""
CHUNKS = {}
for k in ORDER:
    terms = sp.Add.make_args(sp.expand(ATOM[k]))
    if len(terms) <= 40:
        elem += f"def {DEFNAME[k]} (d : Data) (hJ : IsOpen J) : smooth J :=\n    {lean_poly(ATOM[k], 'ring')}\n\n"
        CHUNKS[k] = [DEFNAME[k]]
        continue
    # split by generator monomials into chunks of at most 30 monomials
    pt = sp.Poly(sp.expand(ATOM[k]), *GENS).terms()
    names = []
    for c0 in range(0, len(pt), 30):
        part = sum(sp.Mul(cf, *[g**e for g, e in zip(GENS, mon)]) for mon, cf in pt[c0:c0 + 30])
        nm = f"{DEFNAME[k]}_{c0 // 30}"
        names.append(nm)
        elem += f"def {nm} (d : Data) (hJ : IsOpen J) : smooth J :=\n    {lean_poly(part, 'ring')}\n\n"
    elem += f"def {DEFNAME[k]} (d : Data) (hJ : IsOpen J) : smooth J :=\n    " + " + ".join(f"{n} d hJ" for n in names) + "\n\n"
    CHUNKS[k] = [DEFNAME[k]] + names
done = []
for k in ORDER:
    rev = []
    for b in done:
        rev.append(f"← rep_{DEFNAME[b]} hreg hric hb p")
        rev.append(f"← RankDisk.Rep.deriv hreg.isOpen (rep_{DEFNAME[b]} hreg hric hb) p")
    rev += ["← ev_gF1 hreg hb p", "hric p p.2", "hb", "Pi.add_apply", "Pi.mul_apply", "Pi.one_apply",
            "Pi.ofNat_apply", "zero_mul", "sub_zero"]
    unfold = ", ".join(n for b in done + [k] for n in CHUNKS[b])
    if k in ("E2B3", "E1B3"):
        elem += ("set_option maxHeartbeats 2000000 in -- one `ring` over the substituted curl coefficient "
                 "(about 10^3 monomials)\n")
    elem += f"""theorem rep_{DEFNAME[k]} (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep ({DEFNAME[k]} d hreg.isOpen) ({TARGET[k]}) := fun p => by
  {FIRST[k]}
  try simp only [{", ".join(rev)}]
  simp only [{unfold}, {PUSH}]
  ring

"""
    done.append(k)
elem += """/-- `R₃₂ = E₂(before 3)₁₂ - 3 E₁(before 3)₀₃`. -/
def eR32 (d : Data) (hJ : IsOpen J) : smooth J := eE2B3 d hJ - cst J 3 * eE1B3 d hJ

theorem rep_eR32 (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep (eR32 d hreg.isOpen) (d.row 3 2) := fun p => by
  rw [row_three_two hb p, eR32, map_sub, map_mul, ev_cst, rep_eE2B3 hreg hric hb p,
    rep_eE1B3 hreg hric hb p]

"""
elem += "end\n\nend QS.RankRows\n"
(LP / "QS/Lib/RankRowsRing3Elem.lean").write_text(elem)

# cofactor for the final identity (real context at the point p)
(ROOT / "swarm/M245/scripts/cofactor.lean.txt").write_text(lean_poly(q.as_expr(), "real"))
print("emitted", file=sys.stderr)
