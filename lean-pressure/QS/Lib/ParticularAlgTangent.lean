module

public import QS.Lib.ParticularAlgSpecialize
public import Mathlib.Algebra.DualNumber
import Mathlib.Tactic.Ring

/-! A coefficient at positive order modulo the field of known
coefficients obeys the dual number product rule. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open HahnSeries LaurentSeries TrivSqZeroExt

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {K : IntermediateField ℂ F}
  {f g : F⸨X⸩} {r : ℤ} {a b : DualNumber F}

structure Tangent (K : IntermediateField ℂ F) (r : ℤ) (f : F⸨X⸩) (a : DualNumber F) : Prop where
  pos : 0 < r
  reg : Regular f
  known : ∀ i, i < r → f.coeff i ∈ K
  base : f.coeff 0 = a.fst
  linear : f.coeff r - a.snd ∈ K

namespace Tangent

theorem add (h : Tangent K r f a) (k : Tangent K r g b) : Tangent K r (f+g) (a+b) := by
  refine ⟨h.pos, h.reg.add k.reg, ?_, ?_, ?_⟩
  · intro i hi
    rw [coeff_add]
    exact add_mem (h.known i hi) (k.known i hi)
  · rw [coeff_add, fst_add, h.base, k.base]
  · rw [coeff_add, snd_add, add_sub_add_comm]
    exact add_mem h.linear k.linear

theorem neg (h : Tangent K r f a) : Tangent K r (-f) (-a) := by
  refine ⟨h.pos, ?_, ?_, ?_, ?_⟩
  · intro i hi
    rw [coeff_neg, h.reg _ hi, neg_zero]
  · intro i hi
    rw [coeff_neg]
    exact neg_mem (h.known _ hi)
  · rw [coeff_neg, fst_neg, h.base]
  · rw [coeff_neg, snd_neg, ← neg_sub_neg, neg_neg, neg_neg]
    simpa only [neg_sub] using neg_mem h.linear

theorem sub (h : Tangent K r f a) (k : Tangent K r g b) : Tangent K r (f-g) (a-b) := by
  rw [sub_eq_add_neg, sub_eq_add_neg]
  exact h.add k.neg

omit [Algebra ℂ F] in
private theorem convolution (hf : Regular f) (hg : Regular g) (n : ℕ) :
    (f*g).coeff n = ∑ i ∈ Finset.range (n+1), f.coeff i * g.coeff ((n-i:ℕ):ℤ) := by
  obtain ⟨u,rfl⟩ := (val_le_one_iff_eq_coe F f).mp (Regular.regular_iff.mp hf)
  obtain ⟨v,rfl⟩ := (val_le_one_iff_eq_coe F g).mp (Regular.regular_iff.mp hg)
  rw [← map_mul]
  simp only [PowerSeries.coeff_coe, Int.natAbs_natCast, PowerSeries.coeff_mul]
  exact Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun i j =>
    PowerSeries.coeff i u * PowerSeries.coeff j v) n

private theorem middle (h : Tangent K r f a) (k : Tangent K r g b) :
    (f*g).coeff r - (f.coeff 0 * g.coeff r + f.coeff r * g.coeff 0) ∈ K := by
  have hr := h.pos
  obtain ⟨n, rfl⟩ : ∃ n : ℕ, r = ((n+1 : ℕ) : ℤ) := ⟨r.toNat-1, by omega⟩
  rw [convolution h.reg k.reg, Finset.sum_range_succ, Finset.sum_range_succ',
    Nat.sub_self, Nat.sub_zero, Nat.cast_zero, add_assoc, add_sub_cancel_right]
  refine sum_mem ?_
  intro i hi
  rw [Finset.mem_range] at hi
  exact mul_mem (h.known _ (by omega)) (k.known _ (by omega))

theorem mul (h : Tangent K r f a) (k : Tangent K r g b) : Tangent K r (f*g) (a*b) := by
  refine ⟨h.pos, h.reg.mul k.reg, ?_, ?_, ?_⟩
  · intro i hi
    rw [coeff_mul]
    apply sum_mem
    rintro ⟨p,q⟩ hp
    rw [Finset.mem_antidiagonal] at hp
    have he : p + q = i := hp.2.2
    have hp' : 0 ≤ p := le_of_not_gt fun e => hp.1 (h.reg _ e)
    have hq' : 0 ≤ q := le_of_not_gt fun e => hp.2.1 (k.reg _ e)
    exact mul_mem (h.known p (by omega)) (k.known q (by omega))
  · rw [h.reg.product k.reg, fst_mul, h.base, k.base]
  · rw [DualNumber.snd_mul, ← h.base, ← k.base]
    have ht := add_mem (middle h k) (add_mem (mul_mem (h.known _ h.pos) k.linear)
      (mul_mem h.linear (k.known _ k.pos)))
    convert ht using 1
    ring

theorem scalar (hr : 0 < r) (c : ℂ) :
    Tangent K r (algebraMap ℂ F⸨X⸩ c) ⟨algebraMap ℂ F c,0⟩ := by
  refine ⟨hr, Regular.regular_iff.mpr (val_const _), fun i _ => Over.lift (B := K.toSubalgebra) c i,
    ?_, ?_⟩
  · rw [constant_map, coeff_single_same]
    rfl
  · rw [snd_mk, sub_zero]
    exact Over.lift (B := K.toSubalgebra) c r

theorem int (hr : 0 < r) (c : ℤ) : Tangent K r (c : F⸨X⸩) (c : DualNumber F) := by
  have h := scalar (K := K) hr (c:ℂ)
  rw [map_intCast, map_intCast] at h
  simpa only [show (c : DualNumber F) = ⟨(c:F),0⟩ from
    TrivSqZeroExt.ext (fst_intCast _) (snd_intCast _)] using h

theorem zero (hr : 0 < r) : Tangent K r 0 0 := by simpa using int (K := K) hr 0
theorem one (hr : 0 < r) : Tangent K r 1 1 := by simpa using int (K := K) hr 1

theorem pow (h : Tangent K r f a) (n : ℕ) : Tangent K r (f^n) (a^n) := by
  induction n with
  | zero => rw [pow_zero, pow_zero]; exact one h.pos
  | succ n ih => rw [pow_succ, pow_succ]; exact ih.mul h

theorem raise (h : Tangent K r f a) {j : ℤ} (hj : 0 < j) :
    Tangent K r (single j 1 * f) 0 := by
  have he (i : ℤ) : (single j 1 * f).coeff i = f.coeff (i-j) := by
    conv_lhs => rw [← sub_add_cancel i j]
    rw [coeff_single_mul_add, one_mul]
  refine ⟨h.pos, fun i hi => ?_, fun i hi => ?_, ?_, ?_⟩
  · rw [he, h.reg _ (by omega)]
  · rw [he]
    exact h.known _ (by omega)
  · rw [he, h.reg _ (by omega), fst_zero]
  · rw [he, snd_zero, sub_zero]
    exact h.known _ (by omega)

theorem vanishes (h : Tangent K r f a) (he : f = 0) : a.snd ∈ K := by
  have hn := h.linear
  rw [he, coeff_zero, zero_sub] at hn
  exact neg_mem_iff.mp hn

end Tangent

end

end QS.ParticularAlg.Fast
