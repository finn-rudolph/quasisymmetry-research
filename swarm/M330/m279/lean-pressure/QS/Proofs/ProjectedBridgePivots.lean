module

public import QS.Data.ProjectedBridgeInputs
public import QS.Proofs.ProjectedBridgeRg
public import QS.Data.QuarticRigidityFullPivots
import QS.Lib.CertUnit
import QS.Lib.ProjectedStep
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-! M279 prototype, open item 1 of the bridge in part: thirteen of the eighteen `Pivots` fields from 19's hypotheses.

* c₀₃ = 0 is a conjunct of 19's frozen `CompatibleOn` (`QS/Defs/PressureProfiles.lean`).
* 23's own solves (`QS/Data/QuarticRigidityFullPivots.lean`, raw layout: A, ω, I₂, A⁻¹, ω⁻¹ in slots 0–4, the
  profile constants from slot 12 on as in the tables' chart) give eleven more:
  - `solveb11` = b₁₁, and `solvec21`, `solvee13`, `solvee31` = c₂₁, e₁₃, e₃₁ minus c₀₃, so with c₀₃ = 0 all four
    vanish, which are their values in `Rg`;
  - `solvepp`, `solveb20`, `solveb02`, `solvec30`, `solvec12` give pp, b₂₀, b₀₂, c₃₀, c₁₂ by linear combinations
    with constant coefficients, and `solveI4` gives I₄ with A·A⁻¹ = ω·ω⁻¹ = 1;
  - `solvej2` with `solvec12` (b₁₂ − b₃₀ = −1/6) gives 4j₂ = ω(1 − 2AI₂²): 23's rows force X312's branch V = 0.
* The derived field j₂/n² follows from j₂ and n = ω (`pre_of_j2`).

In 23 these solves hold at `Raw.base d A ω` by `QuarticRigidityFullSummary.lower_results` (e₁₃, e₃₁ are its
internal steps `hsolvee13`, `hsolvee31`).

Open: e₀₄, e₂₂, e₄₀, pp₂ and the derived c₄ (from j₂, pp₂). X312's pp₂ value is not 23's solved one as a function of
(A, ω, I): it has degree 6 in ω against 4, with ω⁶ coefficient (2/A)(9A² − 7)(A² − 1)(2AI₂² − 1). Presumably the
two agree on the zero set of the lower tests (X312 pivots step 4 after its r₃ residue), so those fields need
the tests as hypotheses. Not checked (`swarm/M279/checks/pp2_vs_23.py`, not run). -/

@[expose] public section

namespace QS.Quartic.Ellipse.Bridge

open QS.Cert Tables PressureInput

variable {d : PressureData} {J : Set ℝ} {A w : ℝ}

/-- 19's c₀₃ = 0. -/
theorem c03_of_compatible (h : d.CompatibleOn J) : d.profiles.b 0 3 = 0 := h.2.1

private theorem eval_diff (v : ℕ → ℝ) (i j : ℕ) :
    eval v [((-1 : ℤ), 256 ^ i), ((1 : ℤ), 256 ^ j)] = v j - v i := by
  simp only [eval_cons, eval_nil, mono_unit]
  push_cast
  ring

private theorem zero_field {c : ℝ} (hc : c = 0) :
    ∀ l ∈ J, (↑(1 : ℕ) : ℝ) * c = val (vars d A w) l [] := by
  intro l _
  rw [hc]
  simp [val]

theorem b11_of_solve (h : eval (Raw.base d A w) RawFull.solveb11 = 0) : d.profiles.b 1 1 = 0 := by
  have e : RawFull.solveb11 = [((1 : ℤ), 256 ^ 27)] := rfl
  rw [e] at h
  simp only [eval_cons, eval_nil, mono_unit, Int.cast_one, one_mul, add_zero] at h
  exact h

theorem c21_of_solve (hc : d.profiles.b 0 3 = 0) (h : eval (Raw.base d A w) RawFull.solvec21 = 0) :
    d.profiles.b 2 1 = 0 := by
  have e : RawFull.solvec21 = [((-1 : ℤ), 256 ^ 23), ((1 : ℤ), 256 ^ 33)] := rfl
  rw [e, eval_diff] at h
  change d.profiles.b 2 1 - d.profiles.b 0 3 = 0 at h
  rw [hc, sub_zero] at h
  exact h

theorem e13_of_solve (hc : d.profiles.b 0 3 = 0) (h : eval (Raw.base d A w) RawFull.solvee13 = 0) :
    d.profiles.b 1 3 = 0 := by
  have e : RawFull.solvee13 = [((-1 : ℤ), 256 ^ 23), ((1 : ℤ), 256 ^ 29)] := rfl
  rw [e, eval_diff] at h
  change d.profiles.b 1 3 - d.profiles.b 0 3 = 0 at h
  rw [hc, sub_zero] at h
  exact h

theorem e31_of_solve (hc : d.profiles.b 0 3 = 0) (h : eval (Raw.base d A w) RawFull.solvee31 = 0) :
    d.profiles.b 3 1 = 0 := by
  have e : RawFull.solvee31 = [((-1 : ℤ), 256 ^ 23), ((1 : ℤ), 256 ^ 39)] := rfl
  rw [e, eval_diff] at h
  change d.profiles.b 3 1 - d.profiles.b 0 3 = 0 at h
  rw [hc, sub_zero] at h
  exact h

/-- **Five `Pivots` fields from 19's `CompatibleOn` and 23's solves**, in exactly the form `Pivots` states them. -/
theorem zero_pivots (hc : d.CompatibleOn J)
    (h11 : eval (Raw.base d A w) RawFull.solveb11 = 0) (h21 : eval (Raw.base d A w) RawFull.solvec21 = 0)
    (h13 : eval (Raw.base d A w) RawFull.solvee13 = 0) (h31 : eval (Raw.base d A w) RawFull.solvee31 = 0) :
    d.profiles.b 0 3 = 0 ∧
    (∀ l ∈ J, (↑(1 : ℕ) : ℝ) * d.profiles.b 1 1 = val (vars d A w) l pb11) ∧
    (∀ l ∈ J, (↑(1 : ℕ) : ℝ) * d.profiles.b 2 1 = val (vars d A w) l pc21) ∧
    (∀ l ∈ J, (↑(1 : ℕ) : ℝ) * d.profiles.b 1 3 = val (vars d A w) l pe13) ∧
    (∀ l ∈ J, (↑(1 : ℕ) : ℝ) * d.profiles.b 3 1 = val (vars d A w) l pe31) := by
  have h03 := c03_of_compatible hc
  exact ⟨h03, zero_field (b11_of_solve h11), zero_field (c21_of_solve h03 h21),
    zero_field (e13_of_solve h03 h13), zero_field (e31_of_solve h03 h31)⟩

/-! ### Three row pivots and j₂ by linear combination -/

private theorem mono40 (x : ℕ → ℝ) {m : ℕ} (h : m < 256 ^ 40) :
    mono x m = ∏ i ∈ Finset.range 40, x i ^ digit m i :=
  QS.Projected.mono_eq_prod_lt x h

section Slots

variable (d : PressureData) (A w : ℝ)

private theorem r0 : Raw.base d A w 0 = A := rfl
private theorem r1 : Raw.base d A w 1 = w := rfl
private theorem r2 : Raw.base d A w 2 = d.profiles.I₂ := rfl
private theorem r3 : Raw.base d A w 3 = A⁻¹ := rfl
private theorem r4 : Raw.base d A w 4 = w⁻¹ := rfl
private theorem r14 : Raw.base d A w 14 = d.profiles.j₂ := rfl
private theorem r13 : Raw.base d A w 13 = d.profiles.I₄ := rfl
private theorem r16 : Raw.base d A w 16 = d.profiles.pp := rfl
private theorem r22 : Raw.base d A w 22 = d.profiles.b 0 2 := rfl
private theorem r28 : Raw.base d A w 28 = d.profiles.b 1 2 := rfl
private theorem r32 : Raw.base d A w 32 = d.profiles.b 2 0 := rfl
private theorem r38 : Raw.base d A w 38 = d.profiles.b 3 0 := rfl
private theorem v2 (l : ℝ) : vars d A w 2 l = w := rfl
private theorem v3 (l : ℝ) : vars d A w 3 l = w⁻¹ := rfl
private theorem v9 (l : ℝ) : vars d A w 9 l = A⁻¹ := rfl
private theorem v5 (l : ℝ) : vars d A w 5 l = A := rfl
private theorem v12 (l : ℝ) : vars d A w 12 l = d.profiles.I₂ := rfl

end Slots

theorem pp_of_solve (hpp : eval (Raw.base d A w) RawFull.solvepp = 0) :
    ∀ l ∈ J, (↑(2 : ℕ) : ℝ) * d.profiles.pp = val (vars d A w) l ppp := by
  intro l _
  simp [RawFull.solvepp, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r16] at hpp
  simp [val, ppp, mono40, Finset.prod_range_succ, digit, v2, v5, v12]
  linear_combination hpp

theorem b20_of_solve (hpp : eval (Raw.base d A w) RawFull.solvepp = 0)
    (h20 : eval (Raw.base d A w) RawFull.solveb20 = 0) :
    ∀ l ∈ J, (↑(4 : ℕ) : ℝ) * d.profiles.b 2 0 = val (vars d A w) l pb20 := by
  intro l _
  simp [RawFull.solvepp, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r16] at hpp
  simp [RawFull.solveb20, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r16, r32] at h20
  simp [val, pb20, mono40, Finset.prod_range_succ, digit, v2, v5, v12]
  linear_combination h20 - hpp

theorem b02_of_solve (hpp : eval (Raw.base d A w) RawFull.solvepp = 0)
    (h20 : eval (Raw.base d A w) RawFull.solveb20 = 0) (h02 : eval (Raw.base d A w) RawFull.solveb02 = 0) :
    ∀ l ∈ J, (↑(4 : ℕ) : ℝ) * d.profiles.b 0 2 = val (vars d A w) l pb02 := by
  intro l _
  simp [RawFull.solvepp, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r16] at hpp
  simp [RawFull.solveb20, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r16, r32] at h20
  simp [RawFull.solveb02, mono40, Finset.prod_range_succ, digit, r22, r32] at h02
  simp [val, pb02, mono40, Finset.prod_range_succ, digit, v2, v5, v12]
  linear_combination h20 - hpp + 2 * h02

theorem j2_of_solve (hj : eval (Raw.base d A w) RawFull.solvej2 = 0)
    (hc : eval (Raw.base d A w) RawFull.solvec12 = 0) :
    ∀ l ∈ J, (↑(4 : ℕ) : ℝ) * d.profiles.j₂ = val (vars d A w) l pj2 := by
  intro l _
  simp [RawFull.solvej2, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r14, r28, r38] at hj
  simp [RawFull.solvec12, mono40, Finset.prod_range_succ, digit, r28, r38] at hc
  simp [val, pj2, mono40, Finset.prod_range_succ, digit, v2, v5, v12]
  linear_combination hj - 2 * w * hc

theorem c30_of_solve (h30 : eval (Raw.base d A w) RawFull.solvec30 = 0) :
    ∀ l ∈ J, (↑(48 : ℕ) : ℝ) * d.profiles.b 3 0 = val (vars d A w) l pc30 := by
  intro l _
  simp [RawFull.solvec30, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r3, r4, r38] at h30
  simp [val, pc30, mono40, Finset.prod_range_succ, digit, v2, v3, v5, v9, v12]
  linear_combination h30

theorem c12_of_solve (h30 : eval (Raw.base d A w) RawFull.solvec30 = 0)
    (hc : eval (Raw.base d A w) RawFull.solvec12 = 0) :
    ∀ l ∈ J, (↑(16 : ℕ) : ℝ) * d.profiles.b 1 2 = val (vars d A w) l pc12 := by
  intro l _
  simp [RawFull.solvec30, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r3, r4, r38] at h30
  simp [RawFull.solvec12, mono40, Finset.prod_range_succ, digit, r28, r38] at hc
  simp [val, pc12, mono40, Finset.prod_range_succ, digit, v2, v3, v5, v9, v12]
  linear_combination (8 / 3 : ℝ) * hc + (1 / 3 : ℝ) * h30

theorem I4_of_solve (hA0 : A ≠ 0) (hw0 : w ≠ 0) (h30 : eval (Raw.base d A w) RawFull.solvec30 = 0)
    (hI4 : eval (Raw.base d A w) RawFull.solveI4 = 0) :
    ∀ l ∈ J, (↑(8 : ℕ) : ℝ) * d.profiles.I₄ = val (vars d A w) l pI4 := by
  intro l _
  have hA : A * A⁻¹ = 1 := mul_inv_cancel₀ hA0
  have hAW : A * A⁻¹ * (w * w⁻¹) = 1 := by rw [mul_inv_cancel₀ hA0, mul_inv_cancel₀ hw0, one_mul]
  simp [RawFull.solvec30, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r3, r4, r38] at h30
  simp [RawFull.solveI4, mono40, Finset.prod_range_succ, digit, r0, r1, r2, r13, r38] at hI4
  simp [val, pI4, mono40, Finset.prod_range_succ, digit, v2, v3, v5, v9, v12]
  linear_combination (1 / 3 : ℝ) * hI4 + (A * w / 3) * h30 +
    (2 * w ^ 3 - 8 * w * d.profiles.I₂ ^ 2 + 8 * w ^ 2 * d.profiles.I₂ ^ 3) * hA + 8 * d.profiles.I₂ * hAW

/-- The derived field j₂/n² from the j₂ field and n = ω. -/
theorem pre_of_j2 {l₀ : ℝ} (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hw : w ≠ 0)
    (hj : ∀ l ∈ J, (↑(4 : ℕ) : ℝ) * d.profiles.j₂ = val (vars d A w) l pj2) :
    ∀ l ∈ J, (↑(4 : ℕ) : ℝ) * (d.profiles.j₂ / d.profiles.n ^ 2) = val (vars d A w) l ppre := by
  intro l hl
  have e := hj l hl
  simp [val, pj2, mono40, Finset.prod_range_succ, digit, v2, v5, v12] at e
  have e' : d.profiles.j₂ = (w - 2 * w * A * d.profiles.I₂ ^ 2) / 4 := by linear_combination e / 4
  have hn : d.profiles.n = w := by simpa using h.conic.2.2.2.1
  simp [val, ppre, mono40, Finset.prod_range_succ, digit, v3, v5, v12]
  rw [hn, e']
  field_simp
  ring

/-! ### The bridge with exactly the open fields as hypotheses -/

/-- **Route (a)'s bridge at step 5, reduced to 23's solves and five open fields.** Given 19's `CompatibleOn`,
23's eleven lower solves at `Raw.base d A w` (all derived in 23's `lower_results`) and the five fields e₄₀, e₂₂,
e₀₄, pp₂, c₄ of `Pivots`, the step-5 terminal of 19's recursion on X312's pivot values represents 19's. -/
theorem terminal5_bridge {l₀ : ℝ} (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hc : d.CompatibleOn J)
    (s11 : eval (Raw.base d A w) RawFull.solveb11 = 0) (s21 : eval (Raw.base d A w) RawFull.solvec21 = 0)
    (s13 : eval (Raw.base d A w) RawFull.solvee13 = 0) (s31 : eval (Raw.base d A w) RawFull.solvee31 = 0)
    (spp : eval (Raw.base d A w) RawFull.solvepp = 0) (s20 : eval (Raw.base d A w) RawFull.solveb20 = 0)
    (s02 : eval (Raw.base d A w) RawFull.solveb02 = 0) (sj2 : eval (Raw.base d A w) RawFull.solvej2 = 0)
    (s12 : eval (Raw.base d A w) RawFull.solvec12 = 0) (s30 : eval (Raw.base d A w) RawFull.solvec30 = 0)
    (sI4 : eval (Raw.base d A w) RawFull.solveI4 = 0)
    (e40 : ∀ l ∈ J, (↑(480 : ℕ) : ℝ) * d.profiles.b 4 0 = val (vars d A w) l pe40)
    (e22 : ∀ l ∈ J, (↑(240 : ℕ) : ℝ) * d.profiles.b 2 2 = val (vars d A w) l pe22)
    (e04 : ∀ l ∈ J, (↑(1440 : ℕ) : ℝ) * d.profiles.b 0 4 = val (vars d A w) l pe04)
    (pp2 : ∀ l ∈ J, (↑(24 : ℕ) : ℝ) * d.profiles.pp2 = val (vars d A w) l ppp2)
    (c4 : ∀ l ∈ J, (↑(24 : ℕ) : ℝ) * (2 * d.profiles.j₂ * d.profiles.I₂ - d.profiles.pp2) =
      val (vars d A w) l pc4) :
    Rep (vars d A w) J 5 (Pressure.terminal d (Pressure.shape d 5) 5)
      (terminalO 5 (fifthR Rg) (fiveR Rg) 5) := by
  have hA0 : A ≠ 0 := ne_of_gt (lt_trans one_pos h.conic.2.1)
  have hw0 : w ≠ 0 := h.conic.2.2.1
  obtain ⟨h03, h11, h21, h13, h31⟩ := zero_pivots hc s11 s21 s13 s31
  have hj2 := j2_of_solve (J := J) sj2 s12
  exact terminal5Rg_ok h ⟨b20_of_solve spp s20, h11, b02_of_solve spp s20 s02, c30_of_solve s30, h21,
    c12_of_solve s30 s12, e40, h31, e22, h13, e04, h03, hj2, I4_of_solve hA0 hw0 s30 sI4, pp_of_solve spp, pp2,
    c4, pre_of_j2 h hw0 hj2⟩

end QS.Quartic.Ellipse.Bridge
