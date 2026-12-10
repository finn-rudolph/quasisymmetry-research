module

public import QS.Defs.CertElim
public import QS.Lib.CertModTools
public import Mathlib.Algebra.Polynomial.Degree.Operations
public import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Tactic.Ring

public section
namespace QS.Cert

open ModArith Polynomial

/-- Interpret a descending row, retaining any leading zero slots in the formal degree. -/
@[expose] noncomputable def descending (M : ℕ) : List ℕ → Polynomial (ZMod M)
  | [] => 0
  | a :: t => C (a : ZMod M) * X ^ t.length + descending M t

theorem descending_degree_lt (M : ℕ) (xs : List ℕ) : (descending M xs).degree < xs.length := by
  induction xs with
  | nil => simp [descending]
  | cons a t ih =>
    apply (degree_add_le _ _).trans_lt; apply max_lt
    · exact (degree_C_mul_X_pow_le _ _).trans_lt (WithBot.coe_lt_coe.mpr (Nat.lt_succ_self _))
    · exact ih.trans (WithBot.coe_lt_coe.mpr (Nat.lt_succ_self _))

theorem descending_top (M a : ℕ) (xs : List ℕ) :
    (descending M (a :: xs)).coeff xs.length = a := by
  simp [descending, coeff_eq_zero_of_degree_lt (descending_degree_lt M xs)]

theorem descending_append (M : ℕ) (xs ys : List ℕ) :
    descending M (xs ++ ys) = descending M xs * X ^ ys.length + descending M ys := by
  induction xs with
  | nil => simp [descending]
  | cons a t ih => simp [descending, ih, pow_add]; ring

theorem descending_mod_reverse (M : ℕ) (hm : 0 < M) (xs : List ℤ) :
    descending M (xs.map (modZ M)).reverse = (upoly xs).map (Int.castRingHom (ZMod M)) := by
  induction xs with
  | nil => simp [descending, upoly]
  | cons a t ih =>
    change descending M ((modZ M a :: _).reverse) = (C a + X * upoly t).map _
    simp [List.reverse_cons, descending_append, ih, descending, cast_modZ hm, mul_comm, add_comm]

theorem combPad_length (M a nh : ℕ) (xs ys : List ℕ) : (combPad M a nh xs ys).length = xs.length := by
  induction xs generalizing ys with
  | nil => rfl
  | cons x xs ih =>
    cases ys with
    | nil => change (forceN _ (fun z => z :: combPad M a nh xs [])).length = _; simp [ih]
    | cons y ys => change (forceN _ (fun z => z :: combPad M a nh xs ys)).length = _; simp [ih]

theorem combPad_bounded {M : ℕ} (hm : 0 < M) (a nh : ℕ) (xs ys : List ℕ) :
    ∀ v ∈ combPad M a nh xs ys, v < M := by
  induction xs generalizing ys with
  | nil => simp [combPad]
  | cons x xs ih =>
    cases ys with
    | nil =>
      change ∀ v ∈ forceN _ (fun z => z :: combPad M a nh xs []), _
      simp only [forceN_eq, List.mem_cons, forall_eq_or_imp]
      exact ⟨Nat.mod_lt _ hm, ih _⟩
    | cons y ys =>
      change ∀ v ∈ forceN _ (fun z => z :: combPad M a nh xs ys), _
      simp only [forceN_eq, List.mem_cons, forall_eq_or_imp]
      exact ⟨Nat.mod_lt _ hm, ih _⟩

theorem descending_combPad (M a nh : ℕ) (xs ys : List ℕ) (hle : ys.length ≤ xs.length) :
    descending M (combPad M a nh xs ys) = C (a : ZMod M) * descending M xs +
      C (nh : ZMod M) * descending M ys * X ^ (xs.length - ys.length) := by
  induction xs generalizing ys with
  | nil => have : ys = [] := by simpa using hle
           subst ys; simp [combPad, descending]
  | cons x xs ih =>
    cases ys with
    | nil =>
      change descending M (forceN _ (fun z => z :: combPad M a nh xs [])) = _
      simp [descending, combPad_length, ih [] (by simp)]
      ring
    | cons y ys =>
      have h' : ys.length ≤ xs.length := by simpa using hle
      change descending M (forceN _ (fun z => z :: combPad M a nh xs ys)) = _
      simp only [forceN_eq, descending, combPad_length, ih ys h', List.length_cons,
        Nat.add_sub_add_right, raw_add, raw_mul, raw_mod, ZMod.natCast_mod, Nat.cast_add, Nat.cast_mul, map_add, map_mul]
      have he : X ^ xs.length = (X : Polynomial (ZMod M)) ^ ys.length * X ^ (xs.length - ys.length) := by
        rw [← pow_add, Nat.add_sub_of_le h']
      rw [he]; ring

/-- Removing the leading slot after the pseudo-division step agrees with polynomial subtraction. -/
theorem descending_reduce (M a b : ℕ) (xs ys : List ℕ) (ha : a ≤ M) (hle : ys.length ≤ xs.length) :
    descending M (combPad M b (M-a) xs ys) = C (b : ZMod M) * descending M (a :: xs) +
      descending M (b :: ys) * (- C (a : ZMod M) * X ^ (xs.length - ys.length)) := by
  rw [descending_combPad _ _ _ _ _ hle, Nat.cast_sub ha, ZMod.natCast_self, zero_sub]
  simp only [descending, map_neg]
  have he : X ^ xs.length = (X : Polynomial (ZMod M)) ^ ys.length * X ^ (xs.length - ys.length) := by
    rw [← pow_add, Nat.add_sub_of_le hle]
  rw [he]; ring

end QS.Cert
