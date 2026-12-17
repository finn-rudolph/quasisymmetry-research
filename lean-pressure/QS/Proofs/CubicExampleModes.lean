module

public import QS.Defs.PressureClock
import QS.Proofs.DiskRowsDirect
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.Ring

/-! A pair of degree j first affects the row with m = j + 1. In particular
all four late oscillators can be changed together at level four. -/

@[expose] public section

namespace QS.CubicExample

open Pressure RankDisk DiskRows

noncomputable section

/-- The order argument for the pivot in DiskRows.column_same works for
every column below the first affected degree. -/
theorem column_eq (d : PressureData) {j m i : ℕ} (hj : 1 ≤ j) (h4 : j ≤ 4)
    (hm : m ≤ j) (hm' : 1 ≤ m) (hi : i < m) :
    C d m i = C (d.without j) m i := by
  have hh := shape_same d hj h4 (m-1) (by omega)
  rw [Nat.sub_add_cancel hm'] at hh
  rw [C, C, hh, cf_column d _ hi, cf_column _ _ hi]
  have ho : HighOrder j ((du (Pv d (shape (d.without j) m)) - dv (Pu d (shape (d.without j) m))) -
      (du (Pv (d.without j) (shape (d.without j) m)) -
        dv (Pu (d.without j) (shape (d.without j) m)))) := by
    rw [curl_diff d _ hj h4]
    exact rot_order ((transported_order _ _).mul_left _)
  rw [cf_eq_of_highOrder ho (by omega)]

theorem lower_P4 (d : PressureData) (J : Set ℝ) {j : ℕ} (hj : 3 ≤ j) (h4 : j ≤ 4) :
    P4 d J ↔ P4 (d.without j) J := by
  have h {m i : ℕ} := column_eq d (m := m) (i := i) (show 1 ≤ j by omega) h4
  unfold P4 Q
  rw [h (m := 2) (by omega) (by decide) (i := 0) (by decide),
    h hj (by decide) (i := 2) (by decide), h hj (by decide) (i := 0) (by decide)]
  rfl

theorem compatible {d : PressureData} {J : Set ℝ} (hg : 0 < d.profiles.g)
    (hb : d.profiles.b 0 3 = 0) (h₂ : d.profiles.j₂ = 0) (h₄ : d.profiles.j₄ = 0)
    (hn : d.profiles.g * d.profiles.n = 1) : d.CompatibleOn J := by
  refine ⟨hg, hb, Or.inr ⟨h₂, h₄, 1, 1, ?_, ?_⟩⟩
  · exact ⟨by decide, by decide, by decide, by simpa using hn⟩
  · exact fun _ m _ _ h => (h (one_dvd m)).elim

def allLate (d : PressureData) : PressureData :=
  { d with modes := {
    a := fun j m => if (j = 3 ∧ (m = 1 ∨ m = 3)) ∨ (j = 4 ∧ (m = 2 ∨ m = 4)) then
      fun l => Real.cos (m * d.profiles.n * l) else d.modes.a j m
    b := fun j m => if (j = 3 ∧ (m = 1 ∨ m = 3)) ∨ (j = 4 ∧ (m = 2 ∨ m = 4)) then
      fun l => Real.sin (m * d.profiles.n * l) else d.modes.b j m } }

variable {d : PressureData} {J : Set ℝ}

theorem late_regular (h : d.RegularOn J) : (allLate d).RegularOn J := by
  refine ⟨h.isOpen, h.transverse, h.positive, h.curvature, h.torsion, h.tilt, ?_⟩
  intro j m hj hm
  by_cases hi : (j = 3 ∧ (m = 1 ∨ m = 3)) ∨ (j = 4 ∧ (m = 2 ∨ m = 4))
  · simp only [TransportPairs.OscillatesOn, allLate, hi, ite_true]
    refine ⟨by fun_prop, by fun_prop, fun l _ => ?_⟩
    have hu := (hasDerivAt_id' l).const_mul ((m : ℝ) * d.profiles.n)
    rw [hu.cos.deriv, hu.sin.deriv]
    constructor <;> ring
  · simpa only [TransportPairs.OscillatesOn, allLate, hi, ite_false] using h.modes j m hj hm

theorem late_particular (h : d.ParticularThrough J 2) : (allLate d).ParticularThrough J 2 := by
  intro j m hj hm
  simpa only [TransportPairs.AbsentOn, allLate, show j ≠ 3 by omega, show j ≠ 4 by omega,
    false_and, or_self, ite_false] using h j m hj hm

theorem late_P4 (h : P4 d J) : P4 (allLate d) J := by
  have e : ((allLate d).without 3).without 4 = (d.without 3).without 4 := by
    unfold PressureData.without TransportPairs.without allLate
    congr 2 <;> funext j m <;> by_cases hj : j = 3 <;> by_cases hk : j = 4 <;> simp [hj, hk]
  have lower (x : PressureData) : P4 x J ↔ P4 ((x.without 3).without 4) J :=
    (lower_P4 x J le_rfl (by decide)).trans (lower_P4 _ J (by decide) le_rfl)
  rw [lower, e]
  exact (lower d).mp h

theorem late_unit (d : PressureData) (j m : ℕ) (hj : 3 ≤ j) (hj' : j ≤ 4)
    (hm : TransportPairs.slot j m) (l : ℝ) :
    (allLate d).modes.a j m l ^ 2 + (allLate d).modes.b j m l ^ 2 = 1 := by
  have hi : (j = 3 ∧ (m = 1 ∨ m = 3)) ∨ (j = 4 ∧ (m = 2 ∨ m = 4)) := by
    unfold TransportPairs.slot at hm
    omega
  simp only [allLate, hi, ite_true, Real.cos_sq_add_sin_sq]

end
end QS.CubicExample
