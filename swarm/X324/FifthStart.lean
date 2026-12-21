module

public import FifthStep
import Mathlib.Tactic.Ring

/-! Initial and central pieces for the small homogeneous verifier. -/

@[expose] public section

namespace QS.Fifth.Step

open Polynomial Pressure RankDisk DiskRows Quartic Arithmetic Sparse QS.Fifth.Affine

noncomputable section

def mon (i : ℕ) (p : ℤ) (e : ℕ) : Atom := ⟨i,p,e,⟨1,[(1,0)]⟩⟩

def kn : List Atom := [mon 0 (-1) 0]
def kp : List Atom := [mon 0 1 0]

theorem mon_ok (i : ℕ) (p : ℤ) (e : ℕ) (y : ℕ → ℝ) (k b : ℝ) :
    (mon i p e).value y k b = monomial i (k^p*b^e) := by
  simp [mon, Atom.value, Factor.atPoint, Cert.eval_cons, Cert.eval_nil, Cert.mono_zero]

theorem kn_ok (y : ℕ → ℝ) (k b : ℝ) :
    factor y k b kn = Polynomial.C (k⁻¹) := by
  simp [kn, factor, mon_ok, monomial_zero_left]

theorem kp_ok (y : ℕ → ℝ) (k b : ℝ) :
    factor y k b kp = Polynomial.C k := by
  simp [kp, factor, mon_ok, monomial_zero_left]

variable {m a : ℕ} {d : PressureData} {S : Set ℝ} {A ω l : ℝ} {y : ℕ → ℝ} {P Q : Poly}

theorem part_central (l : ℝ) (h : HighOrder 1 (Q-P)) :
    part l 0 Q = part l 0 P := by
  rw [part_zero, part_zero, cf_eq_of_highOrder h (by decide)]

theorem zero_low (h : LowDeg (m-1) P) (hm : 2 ≤ m) : Cell d S ω y [] m P := by
  intro l hl
  rw [data_zero, empty h (by omega)]

theorem old_origin (d : PressureData) (hm : 2 ≤ m) : Close 1 origin (old d m) := by
  obtain ⟨i,rfl⟩ : ∃ i, m = i+2 := ⟨_, (Nat.sub_add_cancel hm).symm⟩
  exact (leading_center d).trans ((shape_bounds d i).1.of_le (by decide))

theorem vanish (d : PressureData) (hm : 2 ≤ m) (l : ℝ) :
    part l 0 (old d m).N = 0 ∧ part l 0 (old d m).L = 0 ∧ part l 0 (old d m).T = 0 ∧
    part l m (old d m).N = 0 ∧ part l m (old d m).L = 0 ∧ part l m (old d m).T = 0 := by
  have h := old_origin d hm
  obtain ⟨hn,hl,ht⟩ := bounds d hm
  rw [part_central l h.N,part_central l h.L,part_central l h.T,
    empty hn (by omega),empty hl (by omega),empty ht (by omega)]
  simp [origin, part_zero, cf_zero]

theorem unit (l : ℝ) {X : Triple} (h : Close 1 unitT X) :
    part l 0 X.N = 0 ∧ part l 0 X.L = 0 ∧ part l 0 X.T = 1 := by
  rw [part_central l h.N,part_central l h.L,part_central l h.T]
  simp [unitT, part_zero, cf_zero, cf_one]

theorem atT (d : PressureData) (hm : 2 ≤ m) (l : ℝ) :
    (part l 0 (Xl d (withT d m)).N = 0 ∧ part l 0 (Xl d (withT d m)).L = 0 ∧
      part l 0 (Xl d (withT d m)).T = 1) ∧
    (part l 0 (W d (withT d m)).N = 0 ∧ part l 0 (W d (withT d m)).L = 0 ∧
      part l 0 (W d (withT d m)).T = 1) := by
  have h := centered d ((old_origin d hm).trans ((closeT d hm).of_le (by omega)))
  exact ⟨unit l h.1, unit l h.2⟩

theorem atN (d : PressureData) (hm : 2 ≤ m) (l : ℝ) :
    part l 0 (Xl d (withN d m)).N = 0 ∧ part l 0 (Xl d (withN d m)).L = 0 ∧
    part l 0 (Xl d (withN d m)).T = 1 ∧
    part l (m-1) (du (withN d m).L) = 0 ∧ part l (m-1) (dv (withN d m).L) = 0 := by
  have h := centered d ((old_origin d hm).trans ((closeN d hm).of_le (by omega)))
  obtain ⟨hn,hl,ht⟩ := unit l h.1
  have hv : part l m (withN d m).L = 0 := empty (bounds d hm).2.1 (by omega) _
  refine ⟨hn,hl,ht,?_,?_⟩
  · rw [part_du, Nat.sub_add_cancel (by omega), hv]
    simp [U]
  · rw [part_dv, Nat.sub_add_cancel (by omega), hv, map_zero]

theorem initial (ctx : Frame d S a A ω y) :
    Cell d S ω y kn 1 (shape d 1).N ∧
    Cell d S ω y [mon 0 (-1) 1, mon 1 1 0] 1 (shape d 1).L ∧
    Cell d S ω y [] 1 (shape d 1).T := by
  refine ⟨?_,?_,?_⟩
  · intro l hl
    simp [kn_ok, shape, leading, part, Finset.sum_range_succ, cf_axial_mul, cf_u, monomial_zero_left]
  · intro l hl
    have hk := (ctx.clk.reg.positive l hl).ne'
    have hz : d.k l * d.σ l = (d.k l)⁻¹ * (-η d ω l) := by
      rw [ctx.clk.tilt l hl, Fifth.b]
      field_simp
    simp [factor, mon_ok, shape, leading, part, Finset.sum_range_succ, cf_axial_mul, cf_add, cf_u, cf_v,
      monomial_zero_left, hz, add_comm]
  · intro l hl
    simp [data_zero, shape, leading, part, cf_zero]

end

end QS.Fifth.Step

#print axioms QS.Fifth.Step.initial
