module

public import QS.Defs.Places
import QS.Proofs.Places
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace QS.TStar

public theorem toExt_const (I : Ideal ChartRing) [I.IsPrime] (F : Type)
    [Field F] [Algebra ℂ F] [Algebra (FunctionField I) F] [IsScalarTower ℂ (FunctionField I) F]
    (c : ℂ) : toExt I F (algebraMap ℂ ChartRing c) = algebraMap ℂ F c := by
  simp [toExt, toFF, ← IsScalarTower.algebraMap_apply]

set_option backward.isDefEq.respectTransparency false in
public theorem toExt_eq_zero_iff (I : Ideal ChartRing) [I.IsPrime] (F : Type)
    [Field F] [Algebra (FunctionField I) F] (a : ChartRing) : toExt I F a = 0 ↔ a ∈ I := by
  rw [toExt, RingHom.comp_apply, map_eq_zero, toFF,
    IsScalarTower.algebraMap_apply ChartRing (ChartRing ⧸ I) (FunctionField I),
    map_eq_zero_iff _ (IsFractionRing.injective (ChartRing ⧸ I) (FunctionField I))]
  exact Ideal.Quotient.eq_zero_iff_mem

private theorem mem_of_double {A : Subring ChartRing} (hc : ∀ c : ℂ, algebraMap ℂ ChartRing c ∈ A)
    {y : ChartRing} (h : 2 * y ∈ A) : y ∈ A := by
  have hinv : algebraMap ℂ ChartRing (1 / 2) * 2 = 1 := by
    rw [← map_ofNat (algebraMap ℂ ChartRing) 2, ← map_mul]
    norm_num
  simpa only [← mul_assoc, hinv, one_mul] using A.mul_mem (hc (1 / 2)) h

public theorem coord_diff_mem_of_spin {A : Subring ChartRing} (hc : ∀ c : ℂ, algebraMap ℂ ChartRing c ∈ A)
    (k : Constants ℂ) (ht : coord .t ∈ A) (hz : spin k ∈ A) : coord .c - coord .d ∈ A := by
  apply mem_of_double hc
  simpa [spin] using A.sub_mem hz (A.mul_mem (hc (k.dl / 2)) ht)

public theorem coords_mem_of_ell_spin {A : Subring ChartRing} (hc : ∀ c : ℂ, algebraMap ℂ ChartRing c ∈ A)
    (k : Constants ℂ) (ht : coord .t ∈ A) (hx : xMean k ∈ A) (hl : ell k ∈ A) (hz : spin k ∈ A) :
    coord .c ∈ A ∧ coord .d ∈ A := by
  have hd := coord_diff_mem_of_spin hc k ht hz
  have he : 2 * xMean k - ell k = 2 * (coord .c + coord .d) := by
    rw [xMean_eq, ell_eq]
    ring
  have hs := mem_of_double hc (he ▸ A.sub_mem (A.mul_mem (natCast_mem A 2) hx) hl)
  constructor
  · apply mem_of_double hc
    convert A.add_mem hs hd using 1
    ring
  · apply mem_of_double hc
    convert A.sub_mem hs hd using 1
    ring

end QS.TStar
