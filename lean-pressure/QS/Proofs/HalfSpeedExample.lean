module

public import QS.Defs.PressureGerms
import QS.Proofs.HalfSpeedExampleRows
import QS.Proofs.HalfSpeedExampleRoot
import QS.Proofs.CubicExampleLower
import QS.Proofs.CubicExampleGeometry
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith

/-! Realization of the common example of 21 and 22. The pressure profiles
are read from the same three parameters as the scalar tests. The row check
is applied at each point, before the removal of the factor 2160 K¹⁰. -/

namespace QS.HalfSpeedExample

open Cert Quartic Quartic.RawHalf QuarticExample

noncomputable section

private def read (x : ℕ → ℝ) (p : Scaled) := eval x p.num / p.den

private def profile (x : ℕ → ℝ) : PressureProfiles where
  b i j := read x (strength i j)
  g := 1
  n := 2 * x 1
  I₂ := x 2
  I₄ := read x current
  I₆ := 0
  j₂ := read x shear
  j₄ := 0
  pp := read x slope
  pp2 := read x curvature
  pp4 := 0

private def exampleData (x : ℕ → ℝ) := conic (profile x) 2 (x 0) (x 1)

private def atPoint (x : ℕ → ℝ) (l : ℝ) := Raw.point (exampleData x) (x 0) (x 1) l

private def triple (p : CPoly) := p.all fun t => Nat.blt t.2 (256^3)

private theorem atPoint_eval (x : ℕ → ℝ) (l : ℝ) {p : CPoly} (hp : triple p = true) :
    eval (atPoint x l) p = eval x p := by
  induction p with
  | nil => simp
  | cons t p ih =>
    rw [triple, List.all_cons, Bool.and_eq_true] at hp
    have ht := Nat.blt_eq.mp hp.1
    rw [eval_cons, eval_cons, ih hp.2, RowLift.mono_eq_prod_lt _ ht, RowLift.mono_eq_prod_lt _ ht]
    rfl

private def good (p : Scaled) := !(Nat.beq p.den 0) && triple p.num

private theorem represents (x : ℕ → ℝ) (l : ℝ) {p : Scaled} (h : good p = true) :
    p.Represents (atPoint x l) (read x p) := by
  simp only [good, Bool.and_eq_true, Bool.not_eq_true'] at h
  have hd : p.den ≠ 0 := fun he => by simp [he] at h
  rw [Scaled.Represents, atPoint_eval x l h.2, read,
    mul_div_cancel₀ _ (by exact_mod_cast hd : (p.den : ℝ) ≠ 0)]

private theorem represents_strength (x : ℕ → ℝ) (l : ℝ) (i j : ℕ) :
    (strength i j).Represents (atPoint x l) (read x (strength i j)) := by
  apply represents
  unfold strength
  split <;> decide +kernel

private theorem assignment (x : ℕ → ℝ) (l : ℝ) (i : ℕ) :
    (assign i).Represents (atPoint x l) (atPoint x l i) := by
  by_cases hi : i < 20
  · have same (j : ℕ) : (unchanged j).Represents (atPoint x l) (atPoint x l j) := by
      simp [unchanged, Scaled.Represents, mono_unit]
    interval_cases i
    all_goals try exact same _
    · exact represents x l (p := current) (by decide +kernel)
    · exact represents x l (p := shear) (by decide +kernel)
    · exact represents x l (p := slope) (by decide +kernel)
    · exact represents x l (p := curvature) (by decide +kernel)
  · simp only [assign, hi, ite_false, atPoint, Raw.point, show i ≠ 5 by omega, show i ≠ 6 by omega,
      Raw.base]
    split <;> try omega
    simp only [Tables.value, show ¬i < 12 by omega, hi, ite_false]
    exact represents_strength x l _ _

private theorem row_zero {x : ℕ → ℝ} (hw : 0 < x 1) (l : ℝ)
    {p test : CPoly} {a : ℤ} {m : ℕ}
    (hc : checkRow p a m test = true) (ht : triple test = true) (hz : eval x test = 0) :
    eval (atPoint x l) p = 0 := by
  simp only [checkRow, Bool.and_eq_true] at hc
  obtain ⟨⟨hd, hcarry⟩, h⟩ := hc
  have hi : atPoint x l 1 * atPoint x l 4 = 1 := mul_inv_cancel₀ hw.ne'
  have e := congrArg (eval (atPoint x l)) (isNil_eq_true h)
  rw [eval_nil, eval_addP, cancel_ok hi, combine_ok (fun _ _ => rfl) (assignment x l) hd,
    eval_shiftP _ _ _ _ (fun t ht i => lt_of_le_of_lt (Nat.add_le_add_left (digit_le_orAll ht i) _)
      (noCarry_spec hcarry i)), atPoint_eval _ _ ht, hz, mul_zero, add_zero] at e
  exact (mul_eq_zero.mp e).resolve_left (by unfold common; positivity)

private theorem vanish {x : ℕ → ℝ} (hA : 1 < x 0) (hw : 0 < x 1)
    {p test : CPoly} {a : ℤ} {m : ℕ} {f : ℝ → ℝ}
    (hf : Raw.Formula (exampleData x) Set.univ (x 0) (x 1) den p f)
    (hc : checkRow p a m test = true) (ht : triple test = true) (hz : eval x test = 0)
    (l : ℝ) : f l = 0 := by
  have e := (hf l (Set.mem_univ _)).symm.trans (row_zero hw l hc ht hz)
  rw [exampleData, conic_square hA] at e
  exact (mul_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (by norm_num [den]))).resolve_left
    (pow_ne_zero _ (K_pos hA _ _).ne')

private theorem p5 {x : ℕ → ℝ} (h : Lower.Given (exampleData x) Set.univ 2 (x 0) (x 1) 0)
    (hw : 0 < x 1) (h3 : eval x testQ3 = 0) (h42 : eval x testC42 = 0)
    (h4 : eval x testQ4 = 0) (hc : identities) : Pressure.P5 (exampleData x) Set.univ := by
  have hA := h.conic.2.1
  have f := Lower.half h
  obtain ⟨q₂, c₃₂, q₃, c₄₂, c₄₃, q₄⟩ := hc
  have hn : (profile x).n = 2 * x 1 := rfl
  exact ⟨⟨conic_riccati hA hn, fun l _ =>
    ⟨vanish hA hw f.q2 q₂ rfl (eval_nil _) l, vanish hA hw f.c32 c₃₂ rfl (eval_nil _) l,
      vanish hA hw f.q3 q₃ (by decide +kernel) h3 l⟩⟩,
    fun l _ => ⟨vanish hA hw f.c42 c₄₂ (by decide +kernel) h42 l,
      vanish hA hw f.c43 c₄₃ rfl (eval_nil _) l, vanish hA hw f.q4 q₄ (by decide +kernel) h4 l⟩⟩

/-- A single analytic conic for both witnesses, with all pairs removed. -/
public theorem halfSpeed :
    ∃ (d : PressureData) (A w : ℝ), d.RegularOn Set.univ ∧ d.AnalyticOn Set.univ ∧
      d.MovesOn Set.univ ∧ d.ParticularThrough Set.univ 3 ∧ Pressure.P5 d Set.univ ∧
      d.HasConicOn Set.univ 2 A w 0 ∧ 0 < d.profiles.n ∧ ∀ l, 0 < d.Gc l := by
  obtain ⟨x, hA, hw, h3, h42, h4⟩ := root
  have hn : (profile x).n = 2 * x 1 := rfl
  have hn' : 0 < (profile x).n := by rw [hn]; positivity
  have h : Lower.Given (exampleData x) Set.univ 2 (x 0) (x 1) 0 :=
    ⟨conic_regular hA hn'.ne' _ _, fun j m hj => conic_particular (profile x) 2 _ _ j m (by omega),
      conic_form (.inr rfl) hA hw.ne' hn⟩
  refine ⟨exampleData x, x 0, x 1, h.regular, CubicExample.analytic h.regular h.conic,
    conic_moves hA hw.ne' _ _, h.particular, p5 h hw h3 h42 h4 rows, h.conic, hn', ?_⟩
  intro l
  rw [exampleData, conic_Gc hA hn]
  have : 0 < x 0 ^ 2 - 1 := by nlinarith
  norm_num
  positivity

end
end QS.HalfSpeedExample
