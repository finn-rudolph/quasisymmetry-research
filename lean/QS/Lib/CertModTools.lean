module

public import QS.Defs.CertModArith
public import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Prime.Basic

public section

namespace QS.Cert.ModArith

theorem raw_beq_false {a b : ℕ} (h : a ≠ b) : Nat.beq a b = false :=
  Bool.eq_false_iff.mpr (fun e => h (Nat.beq_eq.mp e))

@[simp] theorem raw_mod (a m : ℕ) : Nat.mod a m = a % m := rfl
@[simp] theorem raw_add (a b : ℕ) : Nat.add a b = a + b := rfl
@[simp] theorem raw_mul (a b : ℕ) : Nat.mul a b = a * b := rfl
@[simp] theorem raw_sub (a b : ℕ) : Nat.sub a b = a - b := rfl
@[simp] theorem raw_pow (a b : ℕ) : Nat.pow a b = a ^ b := rfl

@[simp] theorem forceN_eq {β : Type} (v : ℕ) (k : ℕ → β) : forceN v k = k v := by cases v <;> rfl
@[simp] theorem forceI_eq {β : Type} (v : ℤ) (k : ℤ → β) : forceI v k = k v := by cases v <;> rfl
@[simp] theorem lenL_eq {α : Type} (l : List α) : lenL l = l.length := by induction l <;> simp_all [lenL]
@[simp] theorem isNilL_true {α : Type} (l : List α) : isNilL l = true ↔ l = [] := by cases l <;> simp [isNilL]
@[simp] theorem absZ_eq (z : ℤ) : absZ z = z.natAbs := by cases z <;> rfl
@[simp] theorem fact_eq (n : ℕ) : fact n = n.factorial := by induction n <;> simp_all [fact, Nat.factorial]
@[simp] theorem maxN_eq (a b : ℕ) : maxN a b = max a b := by
  unfold maxN
  by_cases h : a < b
  · simp [Nat.blt_eq.mpr h, max_eq_right h.le]
  · have hh : Nat.blt a b = false := Bool.eq_false_iff.mpr (fun e => h (Nat.blt_eq.mp e))
    simp [hh, max_eq_left (by omega : b ≤ a)]

theorem modZ_lt {M : ℕ} (h : 0 < M) (z : ℤ) : modZ M z < M := by
  cases z with
  | ofNat n => exact Nat.mod_lt n h
  | negSucc n => change M - 1 - n % M < M; omega

@[simp] theorem cast_modZ {M : ℕ} (h : 0 < M) (z : ℤ) : (modZ M z : ZMod M) = z := by
  cases z with
  | ofNat n => change ((n % M : ℕ) : ZMod M) = ((n : ℤ) : ZMod M)
               rw [Int.cast_natCast, ZMod.natCast_mod]
  | negSucc n =>
    have hn := Nat.mod_lt n h
    change ((M - 1 - n % M : ℕ) : ZMod M) = _
    rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), ZMod.natCast_mod]
    simp [Int.negSucc_eq, sub_eq_add_neg]

@[simp] theorem revAcc_eq {α : Type} (acc l : List α) : revAcc acc l = l.reverse ++ acc := by
  induction l generalizing acc with
  | nil => rfl
  | cons x xs ih =>
    change revAcc (x :: acc) xs = _
    simpa [List.reverse_cons] using ih (x :: acc)

@[simp] theorem modL_eq (M : ℕ) (l : List ℤ) : modL M l = l.map (modZ M) := by
  induction l <;> simp_all [modL]

@[simp] theorem eqZ_true (a b : ℤ) : eqZ a b = true ↔ a = b := by
  rw [← sub_eq_zero (a := a) (b := b)]
  change Int.rec (fun n => Nat.beq n 0) (fun _ => false) (a - b) = true ↔ a - b = 0
  cases a - b <;> simp [Nat.beq_eq]

@[simp] theorem eqListZ_true (a b : List ℤ) : eqListZ a b = true ↔ a = b := by
  induction a generalizing b with
  | nil => change isNilL b = true ↔ [] = b; rw [isNilL_true, eq_comm]
  | cons x xs ih => cases b <;> simp_all [eqListZ]

@[simp] theorem eqListN_true (a b : List ℕ) : eqListN a b = true ↔ a = b := by
  induction a generalizing b with
  | nil => change isNilL b = true ↔ [] = b; rw [isNilL_true, eq_comm]
  | cons x xs ih => cases b <;> simp_all [eqListN]

private def trial (p : ℕ) (fuel : ℕ) : ℕ → Bool :=
  Nat.rec (fun _ => true) (fun _ r d => bif Nat.blt p (d*d) then true
    else (!(Nat.beq (Nat.mod p d) 0)) && r (Nat.succ d)) fuel

private theorem trial_sound {p m : ℕ} (fuel : ℕ) (d : ℕ) (ha : d ≤ m) (hb : m < d + fuel)
    (hc : m * m ≤ p) (h : trial p fuel d = true) : ¬ m ∣ p := by
  induction fuel generalizing d with
  | zero => omega
  | succ k ih =>
    have hd := (Nat.mul_le_mul ha ha).trans hc
    change (bif Nat.blt p (d*d) then true else (!(Nat.beq (p % d) 0)) && trial p k (d+1)) = true at h
    simp [Nat.blt_eq, Nat.not_lt.mpr hd] at h
    rcases eq_or_lt_of_le ha with rfl | h'
    · intro hv; have hh := h.1; simp [Nat.mod_eq_zero_of_dvd hv] at hh
    · exact ih _ h' (by omega) h.2

theorem prime_of_isPrimeTD {p : ℕ} (h : isPrimeTD p = true) : p.Prime := by
  change (Nat.ble 2 p && trial p p 2) = true at h
  simp only [Bool.and_eq_true, Nat.ble_eq] at h
  refine Nat.prime_def_le_sqrt.mpr ⟨h.1, fun m hm hs => ?_⟩
  have := Nat.sqrt_le_self p
  exact trial_sound p 2 hm (by omega) (Nat.le_sqrt.mp hs) h.2

end QS.Cert.ModArith
