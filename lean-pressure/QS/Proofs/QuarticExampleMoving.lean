module

public import QS.Defs.PressureArc
import QS.Proofs.QuarticExampleLower
import QS.Proofs.QuarticExampleGeometry
import QS.Proofs.QuarticExampleRoot
import QS.Proofs.QuarticExampleRows
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith

/-! The particular full-speed conic of X164, with negative frequency as in
companion 22. Its two nonzero shear coefficients will remain in the
quartic example of companion 23. -/

namespace QS.QuarticExample

open Cert Quartic Quartic.RawFull

noncomputable section

private def profile (t : ℝ) : PressureProfiles where
  b i j := read (strengthAt i j) t
  g := 1
  n := -t
  I₂ := read Input.current t
  I₄ := read Input.I4 t
  I₆ := 0
  j₂ := read Input.j2 t
  j₄ := 1
  pp := 0
  pp2 := read Input.pp2 t
  pp4 := 0

private def moving (t : ℝ) := conic (profile t) 1 (read Input.amp t) (-t)

private def v (t l : ℝ) := Raw.point (moving t) (read Input.amp t) (-t) l

/-- Slot zero in the substituted polynomial is the algebraic parameter.
The other free slots are evaluated at the actual point on the conic. -/
private def x (t l : ℝ) (i : ℕ) := if i = 0 then t else v t l i

private theorem strength_ok (y : ℕ → ℝ) (i j : ℕ) :
    (strengthAt i j).Represents y (read (strengthAt i j) (y 0)) := by
  apply represents_read
  all_goals unfold strengthAt; split <;> decide

private theorem unchanged (t l : ℝ) (i : ℕ) (hi : i ≠ 0) :
    Scaled.Represents (x t l) ⟨1, [(1, 256 ^ i)]⟩ (v t l i) := by
  simp [Scaled.Represents, mono_unit, x, hi]

private theorem preliminary (t l : ℝ) (i : ℕ) :
    (assign i).Represents (x t l) (if i = 4 then read Input.invn t else v t l i) := by
  by_cases hi : i < 20
  · interval_cases i
    · exact represents_read (x t l) (p := Input.amp) (by decide) (by decide)
    · change Input.freq.Represents (x t l) (-t)
      simp [Scaled.Represents, Input.freq, show mono (x t l) 1 = t from mono_unit (x t l) 0]
    · exact represents_read (x t l) (p := Input.current) (by decide) (by decide)
    · exact unchanged t l 3 (by decide)
    · exact represents_read (x t l) (p := Input.invn) (by decide) (by decide)
    all_goals try exact unchanged t l _ (by decide)
    · exact represents_read (x t l) (p := Input.I4) (by decide) (by decide)
    · exact represents_read (x t l) (p := Input.j2) (by decide) (by decide)
    · change Scaled.Represents (x t l) ⟨1, []⟩ 0
      simp [Scaled.Represents]
    · exact represents_read (x t l) (p := Input.pp2) (by decide) (by decide)
  · simp only [assign, hi, ite_false, show i ≠ 4 by omega, v, Raw.point, show i ≠ 5 by omega,
      show i ≠ 6 by omega, Raw.base]
    split <;> try omega
    simp only [Tables.value, show ¬i < 12 by omega, hi, ite_false]
    exact strength_ok (x t l) _ _

private theorem is_root {t : ℝ} (he : equation t = 0) (l : ℝ) :
    (Input.constant : ℝ) + eval (x t l) Input.tail = 0 := by
  rw [poly_eval _ (by decide)]
  exact he

private theorem assignment {t : ℝ} (he : equation t = 0) (l : ℝ) (i : ℕ) :
    (assign i).Represents (x t l) (v t l i) := by
  have hp := preliminary t l
  have hi := Scaled.check_ok hp (by decide : Input.constant ≠ 0) (is_root he l) inverse
  simp only [eval_cons, eval_nil, mono_zero, mono_add_unit _ (256^1) 4 (by decide),
    mono_unit, Int.cast_neg, Int.cast_one, mul_one, one_mul, add_zero] at hi
  change -1 + (-t) * read Input.invn t = 0 at hi
  have hv : read Input.invn t = (-t)⁻¹ := eq_inv_of_mul_eq_one_right (by linarith)
  by_cases h : i = 4
  · subst i
    have hu := hp 4
    rw [ite_eq_left rfl, hv] at hu
    exact hu
  · simpa only [h, ite_false] using hp i

/-- The arithmetic check is on the raw numerators. Cancel the scale
2160 K¹⁰ after specializing to the actual functions. -/
private theorem vanish {t : ℝ} (he : equation t = 0) (hA : 1 < read Input.amp t)
    {p : CPoly} {f : ℝ → ℝ}
    (hf : Raw.Formula (moving t) Set.univ (read Input.amp t) (-t) den p f)
    (hz : zeroRow p = true) (l : ℝ) : f l = 0 := by
  have hy := Scaled.check_ok (assignment he l) (by decide : Input.constant ≠ 0) (is_root he l) hz
  have hh := (hf l (Set.mem_univ _)).symm.trans hy
  rw [moving, conic_square hA] at hh
  exact (mul_eq_zero.mp ((mul_eq_zero.mp hh).resolve_left (by norm_num [den]))).resolve_left
    (pow_ne_zero _ (K_pos hA _ _).ne')

private theorem p5 {t : ℝ} (ht : 0 < t) (he : equation t = 0) (hA : 1 < read Input.amp t)
    (hc : [pQ2, pC32, pQ3, pC42, pC43, pQ4].all zeroRow = true) :
    Pressure.P5 (moving t) Set.univ := by
  have hn : (profile t).n = 1 * (-t) := (one_mul _).symm
  have hw := (neg_lt_zero.mpr ht).ne
  have h : Lower.Given (moving t) Set.univ 1 (read Input.amp t) (-t) 0 :=
    ⟨conic_regular hA hw 1 (-t), fun j m hj => conic_particular (profile t) 1 _ _ j m (by omega),
      conic_form (.inl rfl) hA hw hn⟩
  have H := Lower.lower h
  simp only [List.all_cons, List.all_nil, Bool.and_eq_true] at hc
  obtain ⟨q₂, c₃₂, q₃, c₄₂, c₄₃, q₄, _⟩ := hc
  exact ⟨⟨conic_riccati hA hn, fun l _ =>
    ⟨vanish he hA H.q2 q₂ l, vanish he hA H.c32 c₃₂ l, vanish he hA H.q3 q₃ l⟩⟩,
    fun l _ => ⟨vanish he hA H.c42 c₄₂ l, vanish he hA H.c43 c₄₃ l, vanish he hA H.q4 q₄ l⟩⟩

/-- The first witness for ParticularConics with the shear needed for QuarticRigidity. -/
public theorem fullSpeed :
    ∃ (d : PressureData) (A w : ℝ), d.RegularOn Set.univ ∧ d.MovesOn Set.univ ∧
      d.ParticularThrough Set.univ 4 ∧ Pressure.P5 d Set.univ ∧
      d.HasConicOn Set.univ 1 A w 0 ∧ d.profiles.n < 0 ∧ d.profiles.pp = 0 ∧
      d.profiles.pp2 < 0 ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 := by
  obtain ⟨t, ht, he, hA, hj, hpp⟩ := root
  have hw := neg_lt_zero.mpr ht
  exact ⟨moving t, read Input.amp t, -t, conic_regular hA hw.ne _ _,
    conic_moves hA hw.ne _ _, conic_particular _ _ _ _, p5 ht he hA rows,
    conic_form (.inl rfl) hA hw.ne (one_mul _).symm, hw, rfl, hpp, mul_ne_zero hj.ne one_ne_zero⟩

end
end QS.QuarticExample
