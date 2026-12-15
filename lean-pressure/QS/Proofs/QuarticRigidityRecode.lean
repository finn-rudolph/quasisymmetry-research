module

public import QS.Proofs.QuarticRigidityChart
import QS.Lib.CertSum
import QS.Lib.CertUnit
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Independent check of the change of variables from the K, η basis
to the differential chart. Compare the rows after multiplication by k²⁰,
modulo the conic equation and the two reciprocal relations. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert PressureInput

noncomputable section

def code (m : ℕ) : ℕ :=
  2 * digit m 5 + digit m 6 + digit m 1 * 256 ^ 2 + digit m 4 * 256 ^ 3 +
    digit m 0 * 256 ^ 5 + digit m 6 * 256 ^ 6 + digit m 7 * 256 ^ 7 + digit m 8 * 256 ^ 8 +
    digit m 3 * 256 ^ 9 + digit m 2 * 256 ^ 12 + m / 256 ^ 13 * 256 ^ 13

def valid (m r : ℕ) : Bool := decide (
  m / 256 ^ 13 = r / 256 ^ 13 ∧
  digit m 9 = 0 ∧ digit m 10 = 0 ∧ digit m 11 = 0 ∧ digit m 12 = 0 ∧
  digit r 0 = 2 * digit m 5 + digit m 6 ∧ digit r 1 = 0 ∧ digit r 2 = digit m 1 ∧
  digit r 3 = digit m 4 ∧ digit r 4 = 0 ∧ digit r 5 = digit m 0 ∧ digit r 6 = digit m 6 ∧
  digit r 7 = digit m 7 ∧ digit r 8 = digit m 8 ∧ digit r 9 = digit m 3 ∧
  digit r 10 = 0 ∧ digit r 11 = 0 ∧ digit r 12 = digit m 2)

def recode (p : CPoly) : CPoly := p.map (fun t => (t.1, code t.2))

def face : CPoly :=
  [(1, 2), (1, 256 ^ 1 + 256 ^ 1), (-2, 256 ^ 5), (1, 256 ^ 6 + 256 ^ 6)]

def transfer (p j q : CPoly) (L : ℕ) : Bool :=
  p.all (fun t => valid t.2 (code t.2)) &&
  noCarry (orAll [(1, 20)]) (orAll j) && noCarry (orAll face) (orAll q) &&
  isNil (redP (addP (mulP face q) (addP (shiftP L 0 (recode p)) (negP (mulP [(1, 20)] j)))))

variable {d : PressureData} {J : Set ℝ} {a A w l₀ : ℝ}

theorem high (d : PressureData) (A w l : ℝ) (i : ℕ) :
    Raw.point d A w l (13+i) = vars d A w (13+i) l := by
  rw [show 13+i = i+13 by omega]
  simp only [Raw.point, vars, ite_eq_right (show i + 13 ≠ 0 by omega),
    ite_eq_right (show i + 13 ≠ 1 by omega), ite_eq_right (show i + 13 ≠ 5 by omega),
    ite_eq_right (show i + 13 ≠ 6 by omega), ite_eq_right (show ¬ i + 13 < 12 by omega)]
  rfl

private theorem low (d : PressureData) (A w l : ℝ) {m r : ℕ} (hv : valid m r = true) :
    (∏ i ∈ Finset.range 13, Raw.point d A w l i ^ digit m i) =
    ∏ i ∈ Finset.range 13, vars d A w i l ^ digit r i := by
  simp only [valid, decide_eq_true_eq] at hv
  obtain ⟨_,h9,h10,h11,h12,e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12⟩ := hv
  simp only [Finset.prod_range_succ, Finset.prod_range_zero, h9,h10,h11,h12,
    e0,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,e12, pow_zero, one_mul, mul_one]
  norm_num [vars, Tables.value, Raw.point, Raw.base, PressureData.kSq, eta_eq,
    pow_add, pow_mul, mul_pow]
  ring

theorem mono_code (d : PressureData) (A w l : ℝ) {m r : ℕ} (hv : valid m r = true) :
    mono (Raw.point d A w l) m = mono (fun i => vars d A w i l) r := by
  rw [mono_eq_prod (Raw.point d A w l) (m := m) (N := 13 + (m+r)) (by omega),
    mono_eq_prod (fun i => vars d A w i l) (m := r) (N := 13 + (m+r)) (by omega),
    Finset.prod_range_add _ 13 (m+r), Finset.prod_range_add _ 13 (m+r), low d A w l hv]
  congr 1
  refine Finset.prod_congr rfl fun i _ => ?_
  simp only [valid, decide_eq_true_eq] at hv
  rw [high]
  simp only [digit, pow_add, ← Nat.div_div_eq_div_mul, hv.1]

theorem eval_code (d : PressureData) (A w l : ℝ) (p : CPoly)
    (hv : p.all (fun t => valid t.2 (code t.2)) = true) :
    val (vars d A w) l (recode p) = eval (Raw.point d A w l) p := by
  unfold val recode
  induction p with
  | nil => rfl
  | cons t p ih =>
    simp only [List.all_cons, Bool.and_eq_true] at hv
    rw [List.map_cons, eval_cons, eval_cons, ih hv.2, mono_code _ _ _ _ hv.1]

theorem eval_face (h : ConicInput d J a A w l₀) {l : ℝ} (hl : l ∈ J) :
    val (vars d A w) l face = 0 := by
  simp only [val, face, eval_cons, eval_nil,
    show 2 = (256 : ℕ) ^ 0 + 256 ^ 0 by decide,
    mono_add_unit _ (256 ^ 0) 0 (by decide), mono_add_unit _ (256 ^ 1) 1 (by decide),
    mono_add_unit _ (256 ^ 6) 6 (by decide), mono_unit]
  change (↑(1 : ℤ)) * (d.k l * d.k l) + (↑(1 : ℤ) * ((d.k l)⁻¹ * (d.k l)⁻¹) +
    (↑(-2 : ℤ) * A + (↑(1 : ℤ) * (z d w l * z d w l) + 0))) = 0
  push_cast
  linear_combination relation h hl

theorem transfer_sound (h : ConicInput d J a A w l₀) {p j q : CPoly} {L D : ℕ} {F : ℝ → ℝ}
    (ht : transfer p j q L = true) (hL : L ≠ 0)
    (hj : ∀ l ∈ J, val (vars d A w) l j = (D : ℝ) * L * F l) :
    Raw.Formula d J A w D p F := by
  intro l hl
  simp only [transfer, Bool.and_eq_true] at ht
  obtain ⟨⟨⟨h1,h2⟩,h3⟩,h4⟩ := ht
  have hr := val_redP ((env h).guards l hl)
    (addP (mulP face q) (addP (shiftP L 0 (recode p)) (negP (mulP [(1, 20)] j))))
  rw [isNil_eq_true h4] at hr
  have hk : val (vars d A w) l [(1, 20)] = (d.k l) ^ 20 := by
    simp only [val, eval_cons, eval_nil, Int.cast_one, one_mul, add_zero, mono]
    rw [show 20 = 1 + 19 by decide, Finset.prod_range_add]
    rw [Finset.prod_eq_one (s := Finset.range 19) (f := fun i => vars d A w (1+i) l ^
      digit (1+19) (1+i)) (by
        intro i _
        have hlt : 1+19 < 256 ^ (1+i) := by
          rw [pow_add, pow_one]
          have : 0 < (256 : ℕ)^i := by positivity
          omega
        rw [digit, Nat.div_eq_of_lt hlt, Nat.zero_mod, pow_zero])]
    simp only [Finset.prod_range_one, mul_one]
    rfl
  have hs := val_shiftP (x := vars d A w) (l := l) L (recode p)
  rw [eval_code d A w l p h1] at hs
  have hz := eval_face h hl
  have hj' := hj l hl
  unfold val at hr hs hz hk hj'
  rw [eval_nil, eval_addP, eval_addP, eval_negP, eval_mulP _ _ _ h2, eval_mulP _ _ _ h3,
    hk, hs, hz, hj'] at hr
  apply mul_left_cancel₀ (show (L : ℝ) ≠ 0 by exact_mod_cast hL)
  push_cast at hr
  unfold PressureData.kSq
  linear_combination -hr

end

end QS.Quartic.Ellipse
