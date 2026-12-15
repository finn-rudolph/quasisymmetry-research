"""M245: R31 (b = 0, tilt law) in the differential generators of RankRowsRing3, its comparison with Data.r31 of
RankMixedRowData modulo `Df2 = fd2` (R20 = 0 on the open set: f1 = fd2, f2 = D fd2, f3 = D² fd2) and w·iw = 1,
and the Lean emission:
  QS/Lib/RankRowsRing31Elem.lean      (normal forms of the two curl coefficients of R31, rep_eR31)
  QS/Proofs/RankMixedLowThreeOne.lean (RankMixed.Row31Reduced)
Reuses the atoms and the emission helpers of gen_ring3.py (executed here up to its own identity check)."""
import json
import re
import sys
from pathlib import Path
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr

ROOT = Path(__file__).resolve().parents[3]
LP = ROOT / "lean-pressure"
SRC3 = ROOT / "swarm/M245/scripts/gen_ring3.py"
src = SRC3.read_text()
part1 = src.split("# --- independent check")[0]
part2 = src.split("# ---------------------------------------------------------------- Lean emission")[1].split(
    "\nelem = ")[0]
g = {"__file__": str(SRC3), "__name__": "gen_ring3_part"}
exec(part1, g)
exec(part2, g)
w, v, s, X, Y, F, Hs, D = g["w"], g["v"], g["s"], g["X"], g["Y"], g["F"], g["Hs"], g["D"]
ch, ce, cj, cd3, ca3, cI, P, P1, A1 = (g[k] for k in "ch ce cj cd3 ca3 cI P P1 A1".split())
GENS, CONSTS, ATOM, ORDER = g["GENS"], g["CONSTS"], g["ATOM"], g["ORDER"]
lean_poly, DEFNAME, PUSH = g["lean_poly"], g["DEFNAME"], g["PUSH"]
OK = set(GENS) | set(CONSTS)

S31 = json.loads((ROOT / "swarm/M245/scripts/stage31.json").read_text())
NEW = {"E2B3_21": "E₂B₃_21", "E1B3_12": "E₁B₃_12"}
for k, key in NEW.items():
    ATOM[k] = g["ev"](S31[key])
    bad = ATOM[k].free_symbols - OK
    assert not bad, (k, bad)
    print(k, len(sp.Add.make_args(ATOM[k])), file=sys.stderr)
R31 = sp.expand(2 * ATOM["E2B3_21"] - 2 * ATOM["E1B3_12"])

# --- Data.fd2, Data.r31 from the Lean source (M232's generated data)
data = (LP / "QS/Data/RankMixedRowData.lean").read_text()


def body(name):
    m = re.search(rf"^def {name} \(c : [^\n]*:=\n(.*?)\n\n", data, re.S | re.M)
    return m.group(1)


def parse_data(t):
    t = " ".join(t.split()).replace("algebraMap ℝ R ", "")
    t = re.sub(r"\((-?\d+(?: / \d+)?) : ℝ\)", r"(\1)", t)
    t = re.sub(r"\(c\.higher (\d) (\d)\)", r"H\1\2", t)
    t = re.sub(r"c\.higher (\d) (\d)", r"H\1\2", t)
    for a, b in (("c.P₁", "P1"), ("c.A₁", "A1"), ("c.d₃", "cd3"), ("c.a₃", "ca3"), ("c.e", "ce"),
                 ("c.h", "ch"), ("c.j", "cj"), ("c.I", "cI"), ("c.P", "P")):
        t = t.replace(a, b)
    t = re.sub(r"\(x (\d)\)", r"X\1", t)
    t = re.sub(r"\(y (\d)\)", r"Y\1", t)
    t = re.sub(r"\biw\b", "v", t)
    t = re.sub(r"\bm\b", "(-s)", t)
    t = re.sub(r"\bf\b", "f0", t)
    t = t.replace("^", "**")
    assert "c." not in t and "ℝ" not in t, t
    ns = {"w": w, "v": v, "s": s, "f0": F[0], "ch": ch, "ce": ce, "cj": cj, "cd3": cd3, "ca3": ca3, "cI": cI,
          "P": P, "P1": P1, "A1": A1}
    ns.update({f"X{n}": X[n] for n in range(len(X))})
    ns.update({f"Y{n}": Y[n] for n in range(len(Y))})
    ns.update({f"H{a}{b}": Hs[a, b] for (a, b) in Hs})
    e = sp.expand(parse_expr(t, local_dict=ns))
    assert e.free_symbols <= OK, e.free_symbols - OK
    return e


FD2 = parse_data(body("fd2"))
r31 = sp.expand(sum(parse_data(body(f"r31_{i}")) for i in range(3)))
L_ = {ch: 1, cj: 0, cd3: 0}


def modwv(e):
    q, r = sp.div(sp.Poly(sp.expand(e), *GENS), sp.Poly(w * v - 1, *GENS))
    return q.as_expr(), r.as_expr()


# sanity: R20 = 2w (f1 - fd2) in L (the proved row20_identity)
init20 = (4 * cI + 6 * P * ch * Y[0] - 2 * P - 10 * Y[0] + w * (ca3 - 3 * cd3 * s + 3 * ce * s**2 - cj * s**3)
          + (8 * cI**2 * Y[0] - 2 * cI * X[1] - 8 * cI * Y[0]**2 + ce - cj * s - 8 * X[0]**2 * Y[0]
             - 2 * X[0] * Y[1] + 2 * X[1] * Y[0] - 16 * Y[0]**3 - Y[2]) * v)
_, r20 = modwv((2 * w * F[1] + init20 - 2 * w * (F[1] - FD2)).subs(L_))
print("R20 = 2w(f1 - fd2) mod w·iw = 1:", r20 == 0, file=sys.stderr)
assert r20 == 0

diff = sp.expand((R31 - r31).subs(L_))
FS = [n for n in range(1, len(F)) if diff.has(F[n])]
print("f-jets in R31 - r31:", FS, file=sys.stderr)
FD = {1: FD2}
for n in range(2, max(FS + [1]) + 1):
    FD[n] = sp.expand(D(FD[n - 1]).subs(L_))
T = sp.symbols(f"t1:{max(FS + [1]) + 1}")
Pt = sp.expand(diff.subs({F[n]: FD[n] + T[n - 1] for n in FS}))
C = {}
rest = Pt
for n in sorted(FS, reverse=True):
    lower = sp.expand(rest.subs(T[n - 1], 0))
    C[n] = sp.expand(sp.cancel((rest - lower) / T[n - 1]))
    rest = lower
P0 = rest
assert not any(P0.has(t) for t in T)
q, r = modwv(P0)
print("R31 - r31 = 0 mod (Df2 = fd2, w·iw = 1):", r == 0, file=sys.stderr)
assert r == 0
back = {T[n - 1]: F[n] - FD[n] for n in FS}
C = {n: sp.expand(c.subs(back)) for n, c in C.items()}
print("cofactor terms:", len(sp.Add.make_args(q)), {n: len(sp.Add.make_args(c)) for n, c in C.items()},
      file=sys.stderr)
(ROOT / "swarm/M245/scripts/ring31.txt").write_text(
    "\n".join(f"{k} := {sp.sstr(ATOM[k])}" for k in NEW) + f"\nCOFACTOR := {sp.sstr(q)}\n" +
    "".join(f"C{n} := {sp.sstr(c)}\n" for n, c in C.items()))

# ---------------------------------------------------------------- RankRowsRing31Elem.lean
elem = """module

public import QS.Lib.RankRowsRing3Elem
public import QS.Lib.RankRowsCoeff31
import Mathlib.Tactic.Ring

/-! M245. **The curl coefficients of `R₃₁` as differential polynomials** (`b = 0`, tilt law), in the generators of
`RankRowsRing3`, over the atoms of `RankRowsRing3Elem`. `eR31` represents the row `R₃₁`. Generated by
`swarm/M245/scripts/gen_ring31.py` (sympy, without the relation `w · iw = 1`); every lemma is proved here. -/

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
    pt = sp.Poly(sp.expand(ATOM[k]), *GENS).terms()
    CHUNKS[k] = [DEFNAME[k]] + ([f"{DEFNAME[k]}_{c0 // 30}" for c0 in range(0, len(pt), 30)] if len(pt) > 40
                                else [])
BASE = [k for k in ORDER if k not in ("E2B3", "E1B3")]
FIRST = {"E2B3_21": "rw [cf_E₂B₃_21 hb p]", "E1B3_12": "rw [cf_E₁B₃_12 hb p]"}
TARGET = {"E2B3_21": "coeff (d.E₂ (d.before 3)) 2 1", "E1B3_12": "coeff (d.E₁ (d.before 3)) 1 2"}
for k in NEW:
    DEFNAME[k] = "e" + k
    pt = sp.Poly(sp.expand(ATOM[k]), *GENS).terms()
    names = []
    for c0 in range(0, len(pt), 30):
        part = sum(sp.Mul(cf, *[gg**e for gg, e in zip(GENS, mon)]) for mon, cf in pt[c0:c0 + 30])
        nm = f"{DEFNAME[k]}_{c0 // 30}"
        names.append(nm)
        elem += f"def {nm} (d : Data) (hJ : IsOpen J) : smooth J :=\n    {lean_poly(part, 'ring')}\n\n"
    elem += (f"def {DEFNAME[k]} (d : Data) (hJ : IsOpen J) : smooth J :=\n    " +
             " + ".join(f"{n} d hJ" for n in names) + "\n\n")
    CHUNKS[k] = [DEFNAME[k]] + names
    rev = []
    for b in BASE:
        rev.append(f"← rep_{DEFNAME[b]} hreg hric hb p")
        rev.append(f"← RankDisk.Rep.deriv hreg.isOpen (rep_{DEFNAME[b]} hreg hric hb) p")
    rev += ["← ev_gF1 hreg hb p", "hric p p.2", "hb", "Pi.add_apply", "Pi.mul_apply", "Pi.one_apply",
            "Pi.ofNat_apply", "zero_mul", "sub_zero"]
    unfold = ", ".join(n for b in BASE + [k] for n in CHUNKS[b])
    elem += ("set_option maxHeartbeats 2000000 in -- one `ring` over the substituted curl coefficient "
             "(about 10^3 monomials)\n")
    elem += f"""theorem rep_{DEFNAME[k]} (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep ({DEFNAME[k]} d hreg.isOpen) ({TARGET[k]}) := fun p => by
  {FIRST[k]}
  simp only [{", ".join(rev)}]
  simp only [{unfold}, {PUSH}]
  ring

"""
elem += """/-- `R₃₁ = 2 E₂(before 3)₂₁ - 2 E₁(before 3)₁₂`. -/
def eR31 (d : Data) (hJ : IsOpen J) : smooth J := cst J 2 * eE2B3_21 d hJ - cst J 2 * eE1B3_12 d hJ

theorem rep_eR31 (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep (eR31 d hreg.isOpen) (d.row 3 1) := fun p => by
  rw [row_three_one hb p, eR31, map_sub, map_mul, map_mul, ev_cst, rep_eE2B3_21 hreg hric hb p,
    rep_eE1B3_12 hreg hric hb p]

end

end QS.RankRows
"""
(LP / "QS/Lib/RankRowsRing31Elem.lean").write_text(elem)

# ---------------------------------------------------------------- RankMixedLowThreeOne.lean
PUSHF = ("map_zero, " + PUSH + ", δ_ofNat, Derivation.map_one_eq_zero, δ_alg, AlgHom.commutes, map_one, "
         "Algebra.algebraMap_self_apply")
unfold31 = ", ".join(CHUNKS["E2B3_21"] + CHUNKS["E1B3_12"])
hs = ""
lc = [f"({lean_poly(q, 'real')}) * hK"]
for n in FS:
    hs += f"""  have h{n} := congrArg (ev p) (gF_eq_iter hreg hric hb hL he h20 {n - 1})
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, efd2, Data.fd2,
    {PUSHF}] at h{n}
"""
    lc.append(f"({lean_poly(C[n], 'real')}) * h{n}")
LOCS = " ".join(f"h{n}" for n in FS) + " ⊢"
final = f"""module

public import QS.Proofs.RankMixedJets
public import QS.Lib.RankRowsRing31Elem
import QS.Proofs.RankMixedLowTwo
import QS.Proofs.RankMixedLowThree
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Calculus.Deriv.Basic

/-! M245. **`RankMixed.Row31Reduced`** (degree three of 14).

`R₃₁` (`RankRowsRing31Elem.rep_eR31`, the two curl coefficients of `before 3` for `b = 0`) is compared with
M232's `Data.r31` at each point of the open set, modulo the prescription `Df₂ = fd₂` (from `R₂₀ = 0` and the
proved `row20_identity_proof`, pivot `2w`) and its derivatives, which hold as identities of `smooth J`
(`gF_eq_iter`). The multipliers come from sympy (`swarm/M245/scripts/gen_ring31.py`, which writes this file). -/

@[expose] public section

namespace QS.RankMixed

open QS.Pressure QS.RankOne QS.PressureRowModel QS.RankDisk QS.RankRows

noncomputable section

set_option linter.unusedSimpArgs false

variable {{d : RankOne.Data}} {{J : Set ℝ}}

theorem δ_alg (hJ : IsOpen J) (r : ℝ) : δ hJ (algebraMap ℝ (smooth J) r) = 0 := δ_cst hJ r

/-- Elements of `smooth J` with the same values are equal. -/
theorem smooth_ext {{a b : smooth J}} (h : ∀ l : J, ev l a = ev l b) : a = b :=
  Subtype.ext (funext h)

theorem rep_gx (hreg : d.RegularOn J) (n : ℕ) : RankDisk.Rep (gx d hreg.isOpen n) (deriv^[n] d.L₀) := by
  induction n with
  | zero => exact fun p => ev_gx0 hreg p
  | succ n ih =>
    intro p
    rw [← δ_gx, Function.iterate_succ_apply']
    exact RankDisk.Rep.deriv hreg.isOpen ih p

theorem rep_gy (hreg : d.RegularOn J) (n : ℕ) : RankDisk.Rep (gy d hreg.isOpen n) (deriv^[n] (y d)) := by
  induction n with
  | zero => exact fun p => ev_gy0 hreg p
  | succ n ih =>
    intro p
    rw [← δ_gy, Function.iterate_succ_apply']
    exact RankDisk.Rep.deriv hreg.isOpen ih p

theorem xj_ev (hreg : d.RegularOn J) (p : J) (n : ℕ) : xj d p n = ev p (gx d hreg.isOpen n) :=
  (rep_gx hreg n p).symm

theorem yj_ev (hreg : d.RegularOn J) (p : J) (n : ℕ) : yj d p n = ev p (gy d hreg.isOpen n) :=
  (rep_gy hreg n p).symm

/-- `fd₂` in the generators. -/
def efd2 (d : RankOne.Data) (hJ : IsOpen J) : smooth J :=
  Data.fd2 d.c (gw d J) (gv d J) (-gs d J) (gF d hJ 0) (gx d hJ) (gy d hJ)

theorem rep_efd2 (hreg : d.RegularOn J) (hb : d.c.b = 0) :
    RankDisk.Rep (efd2 d hreg.isOpen)
      (fun l => Data.fd2 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l)) := fun p => by
  have hx : (fun i => ev p (gx d hreg.isOpen i)) = xj d p := funext fun i => (xj_ev hreg p i).symm
  have hy : (fun i => ev p (gy d hreg.isOpen i)) = yj d p := funext fun i => (yj_ev hreg p i).symm
  rw [efd2, Data.fd2_map, hx, hy, map_neg, ev_gw hreg p, ev_gv hreg p, ev_gs hreg p, ev_gF0 hreg hb p]
  rfl

/-- Under `R₂₀ = 0` on the open set, `Df₂ = fd₂` there, so `δⁿ f₂ = δⁿ⁻¹ fd₂` in `smooth J`. -/
theorem gF_eq_iter (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) (hL : d.c.InL)
    (he : d.c.e ≠ 0) (h20 : ∀ l ∈ J, d.row 2 0 l = 0) (n : ℕ) :
    gF d hreg.isOpen (n + 1) = (δ hreg.isOpen)^[n] (efd2 d hreg.isOpen) := by
  have h1 : gF d hreg.isOpen 1 = efd2 d hreg.isOpen := by
    refine smooth_ext fun p => ?_
    rw [ev_gF1 hreg hb p, rep_efd2 hreg hb p]
    have e := row20_identity_proof d J hL he hreg hric p p.2
    rw [h20 p p.2] at e
    have hw : w d p ≠ 0 := K_ne hreg p
    rcases mul_eq_zero.mp e.symm with h | h
    · exact absurd h (mul_ne_zero two_ne_zero hw)
    · exact sub_eq_zero.mp h
  induction n with
  | zero => simpa using h1
  | succ n ih => rw [← δ_gF, ih, Function.iterate_succ_apply']

/-- `R₃₁ = r₃₁` at each point of the open set where `R₂₀ = 0`. -/
theorem row31_point (hL : d.c.InL) (he : d.c.e ≠ 0) (hreg : d.RegularOn J) (hric : d.RiccatiOn J)
    (h20 : ∀ l ∈ J, d.row 2 0 l = 0) (p : J) :
    d.row 3 1 p = Data.r31 d.c (w d p) (w d p)⁻¹ (m d p) (d.f 2 p) (xj d p) (yj d p) := by
  have hL' := hL
  obtain ⟨hh, hb, hj, _, hd⟩ := hL'
  have hd3 := hd he
  have hK : d.K p * (d.K p)⁻¹ = 1 := mul_inv_cancel₀ (K_ne hreg p)
{hs}  rw [← rep_eR31 hreg hric hb p]
  simp only [Data.r31, Data.r31_0, Data.r31_1, Data.r31_2, Algebra.algebraMap_self_apply, w, m,
    xj_ev hreg p, yj_ev hreg p, ev_gx0 hreg p, ev_gy0 hreg p]
  simp only [eR31, {unfold31}, {PUSHF}]
  simp only [hh, hj, hd3] at {LOCS}
  linear_combination {(chr(10) + "    + ").join(lc)}

theorem row31_reduced_proof : Row31Reduced := by
  intro d J hL he hreg hric h20 l hl
  exact row31_point hL he hreg hric h20 ⟨l, hl⟩

end

end QS.RankMixed
"""
(LP / "QS/Proofs/RankMixedLowThreeOne.lean").write_text(final)
print("emitted", file=sys.stderr)
