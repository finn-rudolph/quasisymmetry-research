module

public import FifthNull
public import FifthEntries
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! A homogeneous, local verifier of steps 2,3,4 in the original recursion.
Each solve is verified as a single polynomial identity before a new component
can enter the next equation. The trial coefficient is fixed by column one.
Only previously proved cells are differentiated on the arc. -/

@[expose] public section

namespace QS.Fifth.Step

open Polynomial Pressure RankDisk DiskRows Quartic Arithmetic Sparse QS.Fifth.Affine

noncomputable section

def old (d : PressureData) (m : ℕ) := shape d (m-1)

def withT (d : PressureData) (m : ℕ) : Triple :=
  ⟨(old d m).N, (old d m).L, (pre d m).T⟩

def withN (d : PressureData) (m : ℕ) : Triple :=
  ⟨(pre d m).N, (old d m).L, (pre d m).T⟩

def center (d : PressureData) (ω : ℝ) (y : ℕ → ℝ) (xs : List Atom) (l : ℝ) :=
  (factor y (d.k l) (-η d ω l) xs).coeff 0

def test (d : PressureData) (m : ℕ) (ω : ℝ) (y : ℕ → ℝ) (xs : List Atom) :=
  trial (pre d m) m (center d ω y xs)

variable {m r a D : ℕ} {d : PressureData} {S : Set ℝ} {A ω l : ℝ} {y : ℕ → ℝ}
    {xs dz : List Atom} {P Q : Poly}

/-- The sign convention agrees with Close: Q is the new polynomial. -/
theorem stay (h : Cell d S ω y xs r P) (hr : r < m) (hp : HighOrder m (Q-P)) :
    Cell d S ω y xs r Q := by
  intro l hl
  rw [h l hl]
  ext i
  by_cases hi : i ≤ r
  · rw [part_at _ _ _ hi, part_at _ _ _ hi, cf_eq_of_highOrder hp (by omega)]
  · simp [part_coeff, hi]

theorem empty (h : LowDeg (m-1) P) (hm : 1 ≤ m) (l : ℝ) : part l m P = 0 :=
  part_vanish _ _ _ (fun i j he => cf_above P h (by omega))

theorem bounds (d : PressureData) (hm : 2 ≤ m) :
    LowDeg (m-1) (old d m).N ∧ LowDeg (m-1) (old d m).L ∧ LowDeg (m-1) (old d m).T := by
  obtain ⟨i,rfl⟩ : ∃ i, m = i+2 := ⟨_, (Nat.sub_add_cancel hm).symm⟩
  exact ⟨(shape_NT d i).1, (shape_bounds d i).2, (shape_NT d i).2⟩

theorem closeT (d : PressureData) (hm : 2 ≤ m) : Close m (old d m) (withT d m) :=
  ⟨(Close.refl m (old d m)).N, (Close.refl m (old d m)).L,
    (before_close d hm (old d m)).T⟩

theorem closeN (d : PressureData) (hm : 2 ≤ m) : Close m (old d m) (withN d m) :=
  ⟨(before_close d hm (old d m)).N, (Close.refl m (old d m)).L,
    (before_close d hm (old d m)).T⟩

theorem closeTrial (d : PressureData) (hm : 2 ≤ m) (ω : ℝ) (y : ℕ → ℝ) (xs : List Atom) :
    Close m (old d m) (test d m ω y xs) :=
  (before_close d hm _).trans (trial_close _ m _)

theorem closeShape (d : PressureData) (hm : 2 ≤ m) :
    Close m (old d m) (shape d m) := by
  rw [shape_eq d hm]
  exact (before_close d hm _).trans (trial_close _ m _)

theorem part_deg (P : Poly) (l : ℝ) (m : ℕ) : part l m (degreePart P m) = part l m P := by
  ext i
  by_cases hi : i ≤ m
  · rw [part_at _ _ _ hi, part_at _ _ _ hi, cf_degreePart, ite_eq_left (by omega)]
  · simp [part_coeff, hi]

theorem part_integral (P : Poly) (l : ℝ) (hm : 1 ≤ m) :
    derivative (part l m (integralV (degreePart P (m-1)))) = part l (m-1) P := by
  ext i
  rw [coeff_derivative, part_coeff, part_coeff]
  by_cases hi : i < m
  · rw [ite_eq_left (by omega), ite_eq_left (by omega), cf_integralV_succ, cf_degreePart,
      ite_eq_left (by omega), show m-(i+1)=m-1-i by omega]
    push_cast
    field_simp
  · rw [ite_eq_right (by omega), ite_eq_right (by omega)]
    simp

theorem part_u_pow (l : ℝ) (m : ℕ) : part l m (u^m) = 1 := by
  induction m with
  | zero => simp [part_zero, cf_one]
  | succ m ih => rw [pow_succ', part_u, ih]

theorem eq_first (p q : ℝ[X]) (h0 : p.coeff 0 = q.coeff 0)
    (hd : derivative p = derivative q) : p = q := by
  ext i
  cases i with
  | zero => exact h0
  | succ i =>
    have h := congrArg (fun z : ℝ[X] => z.coeff i) hd
    simp only [coeff_derivative] at h
    exact mul_right_cancel₀ (by positivity) h

/-- Rescale after the equation, so all arithmetic checks use small integers. -/
theorem stepT (hm : 2 ≤ m)
    (he : ∀ l ∈ S, part l m (Pressure.euler d (old d m)) +
      Polynomial.C (m:ℝ) * factor y (d.k l) (-η d ω l) xs = 0) :
    Cell d S ω y xs m (pre d m).T := by
  intro l hl
  have hn : (m:ℝ) ≠ 0 := by positivity
  change _ = part l m ((old d m).T - scalar (1 / (m:ℝ)) *
    degreePart (Pressure.euler d (old d m)) m)
  rw [part_sub, empty (bounds d hm).2.2 (by omega), scalar, part_axial, part_deg,
    eq_neg_of_add_eq_zero_left (he l hl), mul_neg, zero_sub, neg_neg, ← mul_assoc, ← map_mul,
    one_div, inv_mul_cancel₀ hn, map_one, one_mul]

theorem stepN (hr : d.RegularOn S) (hm : 2 ≤ m)
    (hg : ∀ l ∈ S, part l m (longResidual d (withT d m)) -
      Polynomial.C (2*d.k l) * factor y (d.k l) (-η d ω l) xs = 0) :
    Cell d S ω y xs m (pre d m).N := by
  intro l hl
  have hn : 2*d.k l ≠ 0 := mul_ne_zero (by norm_num) (hr.positive l hl).ne'
  change _ = part l m ((old d m).N + axial (fun l => 1/(2*d.k l)) *
    degreePart (longResidual d (withT d m)) m)
  rw [part_add, empty (bounds d hm).1 (by omega), zero_add, part_axial, part_deg,
    sub_eq_zero.mp (hg l hl), ← mul_assoc, ← map_mul, one_div, inv_mul_cancel₀ hn, map_one, one_mul]

theorem stepL (ctx : Frame d S a A ω y) (hm : 2 ≤ m) (hd : agrees D dz (vTerms xs) = true)
    (hj : ∀ l ∈ S, part l (m-1) (jacResidual d (withN d m)) +
      Polynomial.C ((d.k l)⁻¹) * factor y (d.k l) (-η d ω l) dz = 0) :
    Cell d S ω y xs m (test d m ω y xs).L := by
  intro l hl
  have hk := (ctx.clk.reg.positive l hl).ne'
  change _ = part l m ((old d m).L - axial d.k *
    integralV (degreePart (jacResidual d (withN d m)) (m-1)) +
    axial (center d ω y xs) * u^m)
  rw [part_add, part_sub, empty (bounds d hm).2.1 (by omega), part_axial, part_axial,
    part_u_pow, mul_one]
  apply eq_first
  · simp [center, part_coeff, cf_integralV_zero]
  · have hv : factor y (d.k l) (-η d ω l) dz =
        derivative (factor y (d.k l) (-η d ω l) xs) := by
      rw [ctx.same hl hd, vTerms_ok]
      simp [Tag.val]
    rw [map_add, derivative_C, add_zero, zero_sub, map_neg, derivative_C_mul,
      part_integral _ _ (by omega), eq_neg_of_add_eq_zero_left (hj l hl),
      mul_neg, neg_neg, ← mul_assoc, ← map_mul, mul_inv_cancel₀ hk, map_one, one_mul, hv]

theorem stepFinal (hr : d.RegularOn S) (hm : 2 ≤ m)
    (ht : Cell d S ω y xs m (test d m ω y xs).L)
    (hc : ∀ l ∈ S,
      (part l (m-1) (du (Pv d (test d m ω y xs)) - dv (Pu d (test d m ω y xs)))).coeff 1 = 0) :
    Cell d S ω y xs m (shape d m).L := by
  intro l hl
  have he := hc l hl
  rw [part_at _ _ _ (by omega)] at he
  have hc' : Pressure.column d (test d m ω y xs) m 1 l = 0 := by
    rw [cf_column _ _ (by omega), Pi.mul_apply, he, mul_zero]
  have hf := (var_pivot (d:=d) hm (hr.positive l hl) hr.transverse _).mp hc'
  rw [ht l hl, test, shape_eq d hm, trial, trial]
  simp only [part_add, part_axial, hf]

theorem stepN_end (hm : 2 ≤ m) (h : Cell d S ω y xs m (pre d m).N) :
    Cell d S ω y xs m (shape d m).N := by rw [shape_eq d hm]; exact h

theorem stepT_end (hm : 2 ≤ m) (h : Cell d S ω y xs m (pre d m).T) :
    Cell d S ω y xs m (shape d m).T := by rw [shape_eq d hm]; exact h

end

end QS.Fifth.Step

#print axioms QS.Fifth.Step.stepT
#print axioms QS.Fifth.Step.stepN
#print axioms QS.Fifth.Step.stepL
#print axioms QS.Fifth.Step.stepFinal
