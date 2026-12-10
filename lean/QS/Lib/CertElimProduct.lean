module

public import QS.Defs.CertElim
import QS.Lib.CertModTools
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic.Ring

public section
namespace QS.Cert
open ModArith Polynomial

@[simp] theorem upoly_nil : upoly [] = 0 := rfl
@[simp] theorem upoly_cons (a : ℤ) (t : List ℤ) : upoly (a :: t) = C a + X * upoly t := rfl

private theorem upoly_add (xs ys : List ℤ) : upoly (addZL xs ys) = upoly xs + upoly ys := by
  induction xs generalizing ys with
  | nil => simp [addZL]
  | cons x xs ih =>
    cases ys with
    | nil => change upoly (x :: addZL xs []) = _; simp [ih]
    | cons y ys =>
      change upoly (forceI (x+y) (fun v => v :: addZL xs ys)) = _
      simp [ih, mul_add, add_assoc, add_left_comm]

private theorem upoly_scale (a : ℤ) (xs : List ℤ) : upoly (scaleZL a xs) = C a * upoly xs := by
  induction xs with
  | nil => simp [scaleZL]
  | cons x xs ih =>
    change upoly (forceI (a*x) (fun v => v :: scaleZL a xs)) = _
    simp [ih]; ring

theorem upoly_mulZL (xs ys : List ℤ) : upoly (mulZL xs ys) = upoly xs * upoly ys := by
  induction xs with
  | nil => simp [mulZL]
  | cons x xs ih =>
    change upoly (addZL (scaleZL x ys) (0 :: mulZL xs ys)) = _
    rw [upoly_add, upoly_scale, upoly_cons, ih, upoly_cons, map_zero, zero_add]; ring

private theorem upoly_pad (n : ℕ) (xs : List ℤ) : upoly (padZ n xs) = X ^ n * upoly xs := by
  induction n with
  | zero => simp [padZ]
  | succ n ih =>
    change upoly (0 :: padZ n xs) = _
    simp [ih, pow_succ']; ring

private theorem emono_oneExp {e : List ℕ} {k : ℕ} (h : oneExp e = some k) :
    emono (fun _ => (X : Polynomial ℤ)) e = X ^ k := by
  cases e with
  | nil => simp [oneExp] at h; simp [emono, ← h]
  | cons i is => cases is <;> simp_all [oneExp, isNilL, emono]

private noncomputable def denseFrom (R : Elim) : ℕ → Option (List ℤ) :=
  List.rec (fun _ => some []) (fun t _ rec lo => Option.rec none
    (fun k => bif Nat.ble lo k then Option.rec none (fun l => some (padZ (k-lo) (t.1 :: l)))
        (rec (k+1)) else none) (oneExp t.2)) R

private theorem denseFrom_sound (R : Elim) (lo : ℕ) {l : List ℤ} (h : denseFrom R lo = some l) :
    X ^ lo * upoly l = elimEval (fun _ => (X : Polynomial ℤ)) R := by
  induction R generalizing lo l with
  | nil => simp [denseFrom] at h; simp [h, elimEval]
  | cons t R ih =>
    change (Option.rec none _ (oneExp t.2)) = some l at h
    cases he : oneExp t.2 with
    | none => simp [he] at h
    | some k =>
      rw [he] at h
      change (bif Nat.ble lo k then Option.rec none (fun l => some (padZ (k-lo) (t.1 :: l))) (denseFrom R (k+1)) else none) = some l at h
      cases hb : Nat.ble lo k with
      | false => simp [hb] at h
      | true =>
        simp only [hb, Bool.cond_true] at h
        have hle : lo ≤ k := Nat.ble_eq.mp hb
        cases ht : denseFrom R (k+1) with
        | none => simp [ht] at h
        | some tail =>
          simp [ht] at h
          subst l
          have hi := ih (k+1) ht
          change _ = (t.1 : Polynomial ℤ) * emono _ t.2 + elimEval _ R
          rw [upoly_pad, ← mul_assoc, ← pow_add, Nat.add_sub_of_le hle, upoly_cons,
            emono_oneExp he, ← hi, pow_succ]
          simp only [show C t.1 = (t.1 : Polynomial ℤ) by simp]; ring


theorem elimEqList_sound {P : Elim} {l : List ℤ} (h : elimEqList P l = true) :
    elimEval (fun _ => (X : Polynomial ℤ)) P = upoly l := by
  change Option.rec false (fun d => eqListZ d l) (denseFrom P 0) = true at h
  cases hd : denseFrom P 0 with
  | none => simp [hd] at h
  | some d =>
    simp [hd] at h
    subst d
    simpa using (denseFrom_sound P 0 hd).symm

end QS.Cert
