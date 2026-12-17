module

public import QS.Proofs.CubicExampleSubstitution
public import QS.Proofs.CubicExampleLower
public import QS.Proofs.CubicExampleGeometry
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! Identify every input in the substitution with the unforced half-speed
conic. Cancel 2160 K¹⁰ in the first five rows. In Q₄ leave one K on
the row, to avoid dividing by K in the forcing term. -/

@[expose] public section

namespace QS.CubicExample

open Cert Arithmetic QuarticExample Quartic Quartic.RawHalf

noncomputable section

def profile (t : ℝ) : PressureProfiles where
  b i j := (strengthAt i j).read t
  g := t⁻¹
  n := t
  I₂ := Input.current.read t
  I₄ := Input.I4.read t
  I₆ := 0
  j₂ := 0
  j₄ := 0
  pp := Input.pp.read t
  pp2 := Input.pp2.read t
  pp4 := 0

def base (t : ℝ) := conic (profile t) 2 (Input.amp.read t) (Input.freq.read t)

theorem speed (t : ℝ) : (profile t).n = 2 * Input.freq.read t := by
  norm_num [Input.freq, Profile.read, horner, profile]
  ring

private def v (t l : ℝ) := Raw.point (base t) (Input.amp.read t) (Input.freq.read t) l

private theorem strength (t K E : ℝ) (i j : ℕ) :
    Rep t K E (fixed (strengthAt i j)) ((strengthAt i j).read t) := by
  apply fixed_ok
  unfold strengthAt
  split <;> decide

/-- First read the candidate inverse as a polynomial. Unsupported slots
have zero denominator and cannot enter any successful check. -/
private theorem preliminary (t l : ℝ) (i : ℕ) :
    Rep t (v t l 5) (v t l 6) (assign i) (if i = 4 then Input.invw.read t else v t l i) := by
  by_cases hi : i < 20
  · interval_cases i
    · exact fixed_ok (p := Input.amp) (by decide)
    · exact fixed_ok (p := Input.freq) (by decide)
    · exact fixed_ok (p := Input.current) (by decide)
    · exact bad_ok
    · exact fixed_ok (p := Input.invw) (by decide)
    · simpa only [pow_one, pow_zero, mul_one] using!
        (axis_ok (t := t) (K := v t l 5) (E := v t l 6) 1 0)
    · simpa only [pow_one, pow_zero, one_mul] using!
        (axis_ok (t := t) (K := v t l 5) (E := v t l 6) 0 1)
    all_goals try exact bad_ok
    · exact fixed_ok (p := Input.I4) (by decide)
    · change Rep t _ _ (fixed ⟨1,0,[]⟩) 0
      simp [Rep, fixed, horner]
    · exact fixed_ok (p := Input.pp) (by decide)
    · exact fixed_ok (p := Input.pp2) (by decide)
  · obtain ⟨k, rfl⟩ : ∃ k, i = k + 20 := ⟨i-20, by omega⟩
    rw [assign, ite_eq_right hi, ite_eq_right (show k + 20 ≠ 4 by omega)]
    change Rep t _ _ _ (Tables.value (profile t) (k+20))
    rw [Tables.value, ite_eq_right (show ¬k+20 < 12 by omega), ite_eq_right hi]
    exact strength _ _ _ _ _
    all_goals omega

variable {t : ℝ}

private theorem assignment (he : horner (t ^ 4) Input.equation = 0)
    (hi : clears inverseEq [] = true) (l : ℝ) (i : ℕ) :
    Rep t (v t l 5) (v t l 6) (assign i) (v t l i) := by
  have hp := preliminary t l
  have hr := check_ok he (subst_ok hp .nil inverseEq) hi
  simp only [inverseEq, eval_cons, eval_nil, mono_zero, mono_add_unit _ (256^1) 4 (by decide),
    mono_unit, Int.cast_neg, Int.cast_one, mul_one, one_mul, add_zero, ite_true,
    show (1 : ℕ) ≠ 4 by decide, ite_false] at hr
  change -1 + Input.freq.read t * Input.invw.read t = 0 at hr
  have hv : Input.invw.read t = (Input.freq.read t)⁻¹ :=
    eq_inv_of_mul_eq_one_right (by linarith)
  by_cases h : i = 4
  · subst i
    have hu := hp 4
    rw [ite_eq_left rfl, hv] at hu
    exact hu
  · simpa only [h, ite_false] using hp i

private theorem correction_ok {K E u : ℝ} {a : Term} (c : ℤ) (k e : ℕ)
    (h : Rep t K E a u) :
    Rep t K E (correction c k e a) (432 * (c : ℝ) * Input.bC.read t * (K ^ k * E ^ e * u)) := by
  simpa only [correction, Int.cast_mul, Int.cast_ofNat] using normalize_ok
    (times_ok (times_ok (scalar_ok (432*c)) (fixed_ok (p := Input.bC) (by decide)))
      (times_ok (axis_ok k e) h))

private theorem sum42 (t K E : ℝ) :
    Arithmetic.Sum t K E add42 (432 * Input.bC.read t * K ^ 10 * (K - Input.amp.read t)) := by
  have h : Arithmetic.Sum t K E add42 _ :=
    .cons (correction_ok 1 11 0 (scalar_ok 1))
      (.cons (correction_ok (-1) 10 0 (fixed_ok (p := Input.amp) (by decide))) .nil)
  convert h using 1
  push_cast
  ring

private theorem sum43 (t K E : ℝ) :
    Arithmetic.Sum t K E add43 (432 * Input.bC.read t * K ^ 10 * E) := by
  have h : Arithmetic.Sum t K E add43 _ := .cons (correction_ok 1 10 1 (scalar_ok 1)) .nil
  convert h using 1
  push_cast
  ring

private theorem sumQ4 (t K E : ℝ) :
    Arithmetic.Sum t K E addQ4 (432 * Input.bC.read t * Input.freq.read t *
      K ^ 9 * (10*K^2 - 12*Input.amp.read t*K + 2)) := by
  have hw : Rep t K E (fixed Input.freq) (Input.freq.read t) := fixed_ok (by decide)
  have h : Arithmetic.Sum t K E addQ4 _ :=
    .cons (correction_ok 10 11 0 hw)
      (.cons (correction_ok (-12) 10 0 (times_ok (fixed_ok (p := Input.amp) (by decide)) hw))
        (.cons (correction_ok 2 9 0 hw) .nil))
  convert h using 1
  push_cast
  ring

/-- Unforced rows needed to cancel just the index-one cubic with
cosine and sine coefficients -bη and b(K-A). -/
structure Target (d : PressureData) (A w b : ℝ) : Prop where
  p4 : Pressure.P4 d Set.univ
  c42 : ∀ l, Pressure.C d 4 2 l + b * (d.kSq l - A) / 5 = 0
  c43 : ∀ l, Pressure.C d 4 3 l + b * η d w l / 5 = 0
  q4 : ∀ l, d.kSq l * Pressure.Q d 4 l +
    b * w * (10*d.kSq l ^ 2 - 12*A*d.kSq l + 2) / 5 = 0

private theorem identify (he : horner (t ^ 4) Input.equation = 0) (hi : clears inverseEq [] = true)
    {p : CPoly} {f : ℝ → ℝ}
    (hf : Raw.Formula (base t) Set.univ (Input.amp.read t) (Input.freq.read t) den p f)
    {extra : List Term} (hc : clears p extra = true) (l : ℝ) {u : ℝ}
    (hs : Arithmetic.Sum t (v t l 5) (v t l 6) extra u) :
    2160 * ((base t).kSq l ^ 10 * f l) + u = 0 := by
  have hz := check_ok he (subst_ok (assignment he hi l) hs p) hc
  rw [v, hf l (Set.mem_univ _)] at hz
  simpa only [den, Nat.cast_ofNat] using hz

theorem target (ht : 0 < t) (he : horner (t ^ 4) Input.equation = 0)
    (hA : 1 < Input.amp.read t) (hi : clears inverseEq [] = true) (hc : allRows = true) :
    Target (base t) (Input.amp.read t) (Input.freq.read t) (Input.bC.read t) := by
  have hw : Input.freq.read t ≠ 0 := right_ne_zero_of_mul ((speed t) ▸
    (show (profile t).n ≠ 0 from ht.ne'))
  have h : Lower.Given (base t) Set.univ 2 (Input.amp.read t) (Input.freq.read t) 0 :=
    ⟨conic_regular hA (r := profile t) ht.ne' _ _,
      fun j m hj => conic_particular (profile t) 2 _ _ j m (by omega),
      conic_form (.inr rfl) hA hw (speed t)⟩
  have H := Lower.half h
  have hk (l : ℝ) : (base t).kSq l ≠ 0 :=
    pow_ne_zero 2 (h.regular.positive l (Set.mem_univ _)).ne'
  have cancel (l : ℝ) (j : ℕ) (u : ℝ) (hz : 2160 * ((base t).kSq l ^ j * u) = 0) : u = 0 :=
    (mul_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left (by norm_num))).resolve_left
      (pow_ne_zero _ (hk l))
  simp only [allRows, Bool.and_eq_true] at hc
  obtain ⟨⟨⟨⟨⟨q₂, c₃₂⟩, q₃⟩, c₄₂⟩, c₄₃⟩, q₄⟩ := hc
  refine ⟨⟨conic_riccati hA (speed t), fun l _ => ?_⟩, ?_, ?_, ?_⟩
  · exact ⟨cancel l 10 _ (by simpa only [add_zero] using identify he hi H.q2 q₂ l .nil),
      cancel l 10 _ (by simpa only [add_zero] using identify he hi H.c32 c₃₂ l .nil),
      cancel l 10 _ (by simpa only [add_zero] using identify he hi H.q3 q₃ l .nil)⟩
  · intro l
    apply cancel l 10
    have hy := identify he hi H.c42 c₄₂ l (sum42 _ _ _)
    change 2160 * _ + 432 * Input.bC.read t * (base t).kSq l ^ 10 *
      ((base t).kSq l - Input.amp.read t) = 0 at hy
    linear_combination hy
  · intro l
    apply cancel l 10
    have hy := identify he hi H.c43 c₄₃ l (sum43 _ _ _)
    change 2160 * _ + 432 * Input.bC.read t * (base t).kSq l ^ 10 *
      η (base t) (Input.freq.read t) l = 0 at hy
    linear_combination hy
  · intro l
    apply cancel l 9
    have hy := identify he hi H.q4 q₄ l (sumQ4 _ _ _)
    change 2160 * _ + 432 * Input.bC.read t * Input.freq.read t * (base t).kSq l ^ 9 *
      (10*(base t).kSq l ^ 2 - 12*Input.amp.read t*(base t).kSq l + 2) = 0 at hy
    linear_combination hy

end
end QS.CubicExample
