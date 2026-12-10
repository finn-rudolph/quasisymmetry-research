module

public import QS.Defs.CertMinor
public import QS.Lib.CertModTools
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Packed

/-- Slot radix and the power of two used in Barrett reduction. -/
abbrev radix : ℕ := 2 ^ 72
abbrev scale : ℕ := 2 ^ 49
abbrev quotRadix : ℕ := 2 ^ 23

@[expose] def little : List ℕ → ℕ
  | [] => 0
  | x::xs => x + radix * little xs

@[expose] def word (xs : List ℕ) : ℕ := little xs.reverse

private theorem little_append (xs ys : List ℕ) :
    little (xs ++ ys) = little xs + radix^xs.length * little ys := by
  induction xs with
  | nil => simp [little]
  | cons x xs ih => simp [little, ih, pow_succ]; ring

@[simp] theorem word_nil : word [] = 0 := rfl

theorem word_cons (x : ℕ) (xs : List ℕ) : word (x::xs) = x * radix^xs.length + word xs := by
  simp [word, List.reverse_cons, little_append, little, add_comm, mul_comm]

theorem word_lt (xs : List ℕ) (h : ∀ v ∈ xs, v < radix) : word xs < radix^xs.length := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have ht := ih (fun v hv => h v (by simp [hv]))
    have hx := h x (by simp)
    rw [word_cons, List.length_cons, pow_succ]
    calc
      _ < (x+1) * radix^xs.length := by rw [Nat.add_mul, Nat.one_mul]; omega
      _ ≤ _ := by rw [Nat.mul_comm (radix^xs.length)]; exact Nat.mul_le_mul_right _ hx

theorem word_head (x : ℕ) (xs : List ℕ) (h : ∀ v ∈ xs, v < radix) :
    Nat.shiftRight (word (x::xs)) (xs.length*slotW) = x := by
  change word (x::xs) >>> (xs.length*72) = _
  rw [Nat.shiftRight_eq_div_pow, Nat.mul_comm xs.length, pow_mul, word_cons, Nat.add_comm,
    Nat.add_mul_div_right _ _ (Nat.pow_pos (by decide : 0 < radix)), Nat.div_eq_of_lt (word_lt xs h), Nat.zero_add]

theorem word_tail (x : ℕ) (xs : List ℕ) (h : ∀ v ∈ xs, v < radix) :
    Nat.land (word (x::xs)) (Nat.sub (Nat.shiftLeft 1 (xs.length*slotW)) 1) = word xs := by
  change word (x::xs) &&& ((1 <<< (xs.length*72))-1) = _
  rw [Nat.one_shiftLeft, Nat.and_two_pow_sub_one_eq_mod, Nat.mul_comm xs.length, pow_mul,
    word_cons, Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (word_lt xs h)]

private theorem mask_eq (n : ℕ) :
    slotMask slotW slotS n = (quotRadix-1) * ∑ i ∈ Finset.range n, radix^i := by
  change ((1 <<< (72-49))-1) * (((1 <<< (n*72))-1)/((1 <<< 72)-1)) = _
  simp only [Nat.one_shiftLeft, Nat.mul_comm n 72, pow_mul]
  rw [Nat.geomSum_eq (by decide : 2 ≤ radix)]

private theorem mask_succ (n : ℕ) :
    slotMask slotW slotS (n+1) = (quotRadix-1) + radix * slotMask slotW slotS n := by
  rw [mask_eq, mask_eq, Finset.sum_range_succ']
  simp only [pow_succ', ← Finset.mul_sum, pow_zero]; ring

private theorem masked_digit (z t mask : ℕ) (hz : z < radix) :
    (((z + radix*t) / scale) &&& ((quotRadix-1) + radix*mask)) =
    z/scale + radix * ((t/scale) &&& mask) := by
  let X := (z+radix*t)/scale
  let Y := (quotRadix-1)+radix*mask
  have hX : X / radix = t / scale := by
    dsimp [X]; rw [Nat.div_div_eq_div_mul, Nat.mul_comm scale, ← Nat.div_div_eq_div_mul,
      Nat.add_mul_div_left _ _ (by decide), Nat.div_eq_of_lt hz, Nat.zero_add]
  have hY : Y / radix = mask := by
    dsimp [Y]; rw [Nat.add_mul_div_left _ _ (by decide), Nat.div_eq_of_lt (by decide), Nat.zero_add]
  have hlow : X % quotRadix = z/scale := by
    have hx : X = z/scale + quotRadix*t := by
      dsimp [X]; rw [show radix*t = scale*(quotRadix*t) by rw [← Nat.mul_assoc]; rfl,
        Nat.add_mul_div_left _ _ (by decide)]
    rw [hx, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (show z/scale < quotRadix from (Nat.div_lt_iff_lt_mul (by decide)).mpr hz)]
  have h1 : (X &&& Y) % radix = z/scale := by
    rw [Nat.and_mod_two_pow]
    have hy : Y % radix = quotRadix-1 := by dsimp [Y]; rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by decide)]
    rw [hy, Nat.and_two_pow_sub_one_eq_mod, Nat.mod_mod_of_dvd _ (by decide : quotRadix ∣ radix), hlow]
  have h2 : (X &&& Y) / radix = (t/scale) &&& mask := by
    rw [← Nat.shiftRight_eq_div_pow, Nat.shiftRight_and_distrib, Nat.shiftRight_eq_div_pow,
      Nat.shiftRight_eq_div_pow, hX, hY]
  change X &&& Y = _
  rw [← h1, ← h2, Nat.mod_add_div]

theorem little_mask (zs : List ℕ) (n : ℕ) (hlen : zs.length ≤ n) (hz : ∀ z ∈ zs, z < radix) :
    (little zs / scale) &&& slotMask slotW slotS n = little (zs.map (· / scale)) := by
  induction zs generalizing n with
  | nil => simp [little]
  | cons z zs ih =>
    cases n with
    | zero => simp at hlen
    | succ n =>
      rw [little, mask_succ, masked_digit _ _ _ (hz _ (by simp)), ih n (by simpa using hlen) (fun z h => hz z (by simp [h]))]
      rfl

theorem little_scale (zs : List ℕ) (a : ℕ) : little (zs.map (· * a)) = little zs * a := by
  induction zs with
  | nil => simp [little]
  | cons z zs ih => simp [little, ih]; ring

theorem little_linear (xs ys : List ℕ) (hl : xs.length = ys.length) (a b : ℕ) :
    little (List.zipWith (fun x y => a*x+b*y) xs ys) = a*little xs + b*little ys := by
  induction xs generalizing ys with
  | nil => have : ys = [] := by simpa using hl.symm
           subst ys; simp [little]
  | cons x xs ih =>
    cases ys with
    | nil => simp at hl
    | cons y ys => simp [little, ih _ (by simpa using hl)]; ring

end QS.Cert.Packed
