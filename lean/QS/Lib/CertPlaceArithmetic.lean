module

public import QS.Defs.CertPlacePoly
public import QS.Lib.CertBranchSubstitution
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Evaluation of rational certificate polynomial arithmetic in a rational algebra. -/

public section

namespace QS.Cert.Place

theorem digit_remove {m j k : ℕ} (hk : k ≤ digit m j) (i : ℕ) :
    digit (m - k * 256 ^ j) i = if i = j then digit m i - k else digit m i := by
  induction k generalizing m with
  | zero => simp
  | succ k ih =>
    have hp : digit m j ≠ 0 := by omega
    have hk' : k ≤ digit (m - 256^j) j := by rw [digit_sub_unit hp]; simp; omega
    rw [Nat.succ_mul, Nat.add_comm, ← Nat.sub_sub, ih hk', digit_sub_unit hp]
    by_cases h : i = j <;> simp [h, Nat.sub_sub, Nat.add_comm]

theorem mono_cancelCode {A : Type*} [CommMonoid A] (x : ℕ → A) (ps : Pairs)
    (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2) (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (m : ℕ) :
    mono x (cancelCode ps m) = mono x m := by
  induction ps generalizing m with
  | nil => rfl
  | cons ij ps ih =>
    obtain ⟨i,j⟩ := ij
    let k := min (digit m i) (digit m j)
    have hi : k ≤ digit m i := min_le_left .. 
    have hj : k ≤ digit (m - k * 256^i) j := by
      rw [digit_remove hi, ite_eq_right (Ne.symm (hd _ List.mem_cons_self))]
      exact min_le_right ..
    change mono x (cancelCode ps (m - k * (256^i + 256^j))) = _
    rw [ih (fun a ha => hd a (.tail _ ha)) (fun a ha => hx a (.tail _ ha)),
      Nat.mul_add, ← Nat.sub_sub]
    conv_rhs => rw [Branch.mono_remove x hi, Branch.mono_remove x hj]
    rw [mul_assoc, mul_comm (x j ^ k), ← mul_pow, hx (i,j) List.mem_cons_self, one_pow, mul_one]

theorem eval_reducePairs {A : Type*} [CommRing A] (x : ℕ → A) (ps : Pairs)
    (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2) (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (p : CPoly) :
    eval x (reducePairs ps p) = eval x p := by
  unfold reducePairs
  split
  · rfl
  · rename_i guard
    clear guard
    rw [eval_sumAll]
    induction p with
    | nil => simp
    | cons t ts ih => simp [ih, mono_cancelCode x ps hd hx]

theorem pairsValid_distinct {n : ℕ} {ps : Pairs} (h : pairsValid n ps = true) :
    ∀ ij ∈ ps, ij.1 ≠ ij.2 := by
  simp only [pairsValid, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨hbound, h⟩ := h
  clear hbound
  induction ps with
  | nil => simp
  | cons a ps ih =>
    obtain ⟨i,j⟩ := a
    simp only [List.flatMap_cons, List.cons_append, List.nil_append, List.nodup_cons,
      List.mem_cons, not_or] at h
    intro a ha
    rcases List.mem_cons.mp ha with rfl | ha
    · exact h.1.1
    · exact ih h.2.2 a ha

variable {A : Type*} [CommRing A] [Algebra ℚ A]

@[expose] noncomputable def Poly.qeval (x : ℕ → A) (p : Poly) : A :=
  algebraMap ℚ A (1 / (p.den : ℚ)) * eval x p.num

@[simp] theorem qeval_empty (x : ℕ → A) {p : Poly} (h : p.num = []) : p.qeval x = 0 := by
  simp [Poly.qeval, h]

@[simp] theorem qeval_zero (x : ℕ → A) : Poly.zero.qeval x = 0 := qeval_empty x rfl

theorem qeval_neg (x : ℕ → A) (p : Poly) : p.neg.qeval x = -p.qeval x := by
  simp [Poly.qeval, Poly.neg, eval_negP]

omit [Algebra ℚ A] in
theorem eval_scale_num (x : ℕ → A) (s : ℤ) (p : Poly) :
    eval x (p.scale s).num = s * eval x p.num := by
  by_cases hs : s = 0
  · simp [Poly.scale, hs, Poly.zero]
  · simp [Poly.scale, hs, eval_shiftP x s 0 p.num (fun t _ i => by simp [digit_zero_left, digit_lt]),
      mono_zero]

theorem qeval_reduce (x : ℕ → A) (ps : Pairs) (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) (p : Poly) :
    (p.reduce ps).qeval x = p.qeval x := by
  simp [Poly.qeval, Poly.reduce, eval_reducePairs x ps hd hx]

private theorem add_factors {a b : ℕ} (ha : 0 < a) (hb : 0 < b) :
    0 < b / a.gcd b ∧ 0 < a / a.gcd b ∧ a * (b / a.gcd b) = b * (a / a.gcd b) := by
  have h₁ := Nat.div_mul_cancel (Nat.gcd_dvd_left a b)
  have h₂ := Nat.div_mul_cancel (Nat.gcd_dvd_right a b)
  refine ⟨Nat.div_pos (Nat.gcd_le_right _ hb) (Nat.gcd_pos_of_pos_left _ ha),
    Nat.div_pos (Nat.gcd_le_left _ ha) (Nat.gcd_pos_of_pos_left _ ha), ?_⟩
  calc
    _ = ((a / a.gcd b) * a.gcd b) * (b / a.gcd b) := by rw [h₁]
    _ = ((b / a.gcd b) * a.gcd b) * (a / a.gcd b) := by ac_rfl
    _ = _ := by rw [h₂]

theorem add_den {p q : Poly} (hp : 0 < p.den) (hq : 0 < q.den) : 0 < (p.add q).den := by
  unfold Poly.add
  split <;> try assumption
  split <;> try assumption
  exact Nat.mul_pos hp (add_factors hp hq).1

theorem qeval_add (x : ℕ → A) {p q : Poly} (hp : 0 < p.den) (hq : 0 < q.den) :
    (p.add q).qeval x = p.qeval x + q.qeval x := by
  unfold Poly.add
  split
  next h => simp [qeval_empty x (List.isEmpty_iff.mp h)]
  split
  next h => simp [qeval_empty x (List.isEmpty_iff.mp h)]
  obtain ⟨ha,hb,he⟩ := add_factors hp hq
  let a := q.den / p.den.gcd q.den
  let b := p.den / p.den.gcd q.den
  have frac {u v : ℕ} (hu : 0 < u) (hv : 0 < v) :
      (1 / ((u*v : ℕ) : ℚ)) * v = 1 / u := by push_cast; field_simp
  have hh := frac hp ha
  have hh' := frac hq hb
  rw [← he] at hh'
  unfold Poly.qeval
  simp only [eval_addP, eval_scale_num, Int.cast_natCast, mul_add]
  rw [← mul_assoc, ← mul_assoc]
  congr 1 <;> congr 1
  · simpa using congrArg (algebraMap ℚ A) hh
  · simpa using congrArg (algebraMap ℚ A) hh'

theorem qeval_equal (x : ℕ → A) {p q : Poly} (hp : 0 < p.den) (hq : 0 < q.den)
    (h : p.equal q = true) : p.qeval x = q.qeval x := by
  have hz := qeval_empty x (List.isEmpty_iff.mp h)
  rw [qeval_add x hp (show 0 < q.neg.den from hq), qeval_neg, ← sub_eq_add_neg] at hz
  exact sub_eq_zero.mp hz

theorem mul_spec (x : ℕ → A) {ps : Pairs} (hd : ∀ ij ∈ ps, ij.1 ≠ ij.2)
    (hx : ∀ ij ∈ ps, x ij.1 * x ij.2 = 1) {p q r : Poly} (hp : 0 < p.den)
    (hq : 0 < q.den) (hr : p.mul ps q = some r) :
    0 < r.den ∧ r.qeval x = p.qeval x * q.qeval x := by
  simp only [Poly.mul, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
    Option.some.injEq] at hr
  obtain ⟨f,hf,rfl⟩ := hr
  unfold Branch.checkedMul at hf
  cases h : noCarry (orAll p.num) (orAll q.num) <;> simp [h] at hf
  subst f
  refine ⟨Nat.mul_pos hp hq, ?_⟩
  simp [Poly.qeval, eval_reducePairs x ps hd hx, eval_mulP x _ _ h,
    mul_comm, mul_left_comm, mul_assoc]

end QS.Cert.Place
