module

public import QS.Proofs.CubicExampleMoving
public import QS.Proofs.CubicExampleModes
import QS.Proofs.DiskRowsIncrements
import QS.Proofs.CubicFirstExclusionArc
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! X158 S uses the complex pair i b (K - A + iη) at index one.
Its two components have the required signed transport. The oscillator
norm is positive even at a turn, where the cosine component vanishes. -/

@[expose] public section

namespace QS.CubicExample

open Pressure Quartic
open scoped ContDiff

noncomputable section

def force (d : PressureData) (A w b : ℝ) : PressureData :=
  { d with modes := {
    a := fun j m => if j = 3 ∧ m = 1 then fun l => -b * η d w l else 0
    b := fun j m => if j = 3 ∧ m = 1 then fun l => b * ξ d A l else 0 } }

variable {d : PressureData} {A w b : ℝ}

theorem force_without (hm : d.modes = ⟨0, 0⟩) :
    (force d A w b).without 3 = d := by
  have he : (force d A w b).modes.without 3 = d.modes := by
    rw [hm]
    unfold TransportPairs.without force
    congr 1 <;> funext j m <;> by_cases hj : j = 3 <;> simp [hj]
  rw [PressureData.without, he]
  rfl

theorem force_regular (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ 2 A w 0) :
    (force d A w b).RegularOn Set.univ := by
  refine ⟨hr.isOpen, hr.transverse, hr.positive, hr.curvature, hr.torsion, hr.tilt, ?_⟩
  intro j m _ _
  by_cases hm : j = 3 ∧ m = 1
  · obtain ⟨rfl,rfl⟩ := hm
    have hk : ContDiff ℝ ∞ d.k := contDiffOn_univ.mp hr.curvature
    have hd : ContDiff ℝ ∞ (deriv d.k) := ContDiff.deriv' (by simpa using hk)
    have hη : ContDiff ℝ ∞ (η d w) := (hk.mul hd).neg.div_const w
    have hξ : ContDiff ℝ ∞ (ξ d A) := (hk.pow 2).sub contDiff_const
    refine ⟨(contDiff_const.mul hη).contDiffOn, (contDiff_const.mul hξ).contDiffOn, ?_⟩
    intro l hl
    obtain ⟨hx,hy⟩ := (orbit hr hc).spin l hl
    simp only [force, and_self, ite_true, Nat.cast_one, hc.2.2.2.1]
    rw [(hy.const_mul (-b)).deriv, (hx.const_mul b).deriv]
    constructor <;> ring
  · simp only [TransportPairs.OscillatesOn, force, hm, ite_false]
    exact ⟨contDiffOn_const, contDiffOn_const, fun l _ => by simp⟩

theorem force_active (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ 2 A w 0)
    (hb : 0 < b) (l : ℝ) : (force d A w b).modes.ActiveAt l 3 1 := by
  change 0 < (-b * η d w l) ^ 2 + (b * ξ d A l) ^ 2
  rw [mul_pow, mul_pow, neg_sq, ← mul_add, add_comm (η d w l ^ 2),
    (orbit hr hc).norm l (Set.mem_univ _)]
  exact mul_pos (sq_pos_of_pos hb) (by nlinarith [hc.2.1])

private theorem rate (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ 2 A w 0)
    (l : ℝ) : d.kSq l * d.pD l = w * η d w l := by
  have hk := (hr.positive l (Set.mem_univ _)).ne'
  have hw := hc.2.2.1
  rw [PressureData.pD, PressureData.x, (hc.2.2.2.2 l (Set.mem_univ _)).2.1,
    hc.2.2.2.1, η, PressureData.kSq]
  field_simp
  ring

/-- After multiplication by K the Q₄ increment is polynomial in K alone. -/
private theorem balance (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ 2 A w 0)
    (l : ℝ) (b : ℝ) :
    d.kSq l * ((2 * d.pD l * (-b * η d w l) +
      4 * d.profiles.n * (b * ξ d A l)) / 5) =
    b * w * (10*d.kSq l ^ 2 - 12*A*d.kSq l + 2) / 5 := by
  rw [hc.2.2.2.1, ξ]
  linear_combination -(2*b*η d w l/5) * rate hr hc l -
    (2*b*w/5) * (orbit hr hc).sq (Set.mem_univ l)

/-- Apply the exact terminal increments of 19. -/
theorem force_P5 (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ 2 A w 0)
    (hm : d.modes = ⟨0, 0⟩) (ht : Target d A w b) :
    P5 (force d A w b) Set.univ := by
  have hd := force_without (A := A) (w := w) (b := b) hm
  constructor
  · rw [lower_P4 _ _ (j := 3) le_rfl (by decide), hd]
    exact ht.p4
  intro l hl
  have hi := (DiskRows.increments (force_regular (b := b) hr hc)).cubic l hl
  simp only [deltaQ, deltaC, show 4 - 1 = 3 from rfl, hd] at hi
  obtain ⟨hq,h₂,h₃⟩ := hi
  change Q (force d A w b) 4 l - Q d 4 l =
    (2*d.pD l * (-b*η d w l + 9*0) + 4*d.profiles.n * (b*ξ d A l + 9*0))/5 at hq
  change C (force d A w b) 4 2 l - C d 4 2 l = (b*ξ d A l - 9*0)/5 at h₂
  change C (force d A w b) 4 3 l - C d 4 3 l = (3*0 - -b*η d w l)/5 at h₃
  refine ⟨?_, ?_, ?_⟩
  · rw [ξ] at h₂
    linear_combination h₂ + ht.c42 l
  · linear_combination h₃ + ht.c43 l
  · apply mul_left_cancel₀ (show d.kSq l ≠ 0 from pow_ne_zero 2 (hr.positive l hl).ne')
    linear_combination d.kSq l * hq + ht.q4 l + balance hr hc l b

/-- At the chosen initial turn the sine component is nonzero, so the
cosine component has nonzero derivative. -/
theorem force_varies (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ 2 A w 0)
    (hb : 0 < b) : ∃ s t : ℝ, (force d A w b).modes.a 3 1 s ≠
      (force d A w b).modes.a 3 1 t := by
  have hx : ξ d A 0 ≠ 0 := by
    rw [ξ, (hc.2.2.2.2 0 (Set.mem_univ _)).1, sub_zero, mul_zero, Real.cos_zero, mul_one,
      add_sub_cancel_left]
    exact (Real.sqrt_pos.mpr (by nlinarith [hc.2.1])).ne'
  have hd := (((orbit hr hc).spin 0 (Set.mem_univ _)).2.const_mul (-b)).deriv
  by_contra! h
  have he : (fun l => -b * η d w l) = fun _ => -b * η d w 0 := funext fun l => h l 0
  rw [he, deriv_const] at hd
  exact mul_ne_zero (neg_ne_zero.mpr hb.ne') (mul_ne_zero
    (mul_ne_zero two_ne_zero hc.2.2.1) hx) hd.symm

end
end QS.CubicExample
