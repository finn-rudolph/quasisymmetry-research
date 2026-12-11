module

public import QS.Lib.ThreefoldFibrePlaces
import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Tactic.Ring

/-! A weighted degree bound keeps the rescaled field in the affine chart
ring. Removing its top component improves the bound by one power of h. -/

public section
namespace QS.ThreefoldFibreProof
open MvPolynomial
noncomputable section

private theorem scaled_product {ι F : Type*} [CommRing F] (h : F) (w : ι → ℕ) (x : ι → F)
    (m : ι →₀ ℕ) :
    m.prod (fun j n => (h^w j*x j)^n) =
      h^Finsupp.weight w m * m.prod (fun j n => x j^n) := by
  classical
  change (∏ j ∈ m.support, (h^w j*x j)^m j) =
    h^(∑ j ∈ m.support, m j • w j) * ∏ j ∈ m.support, x j^m j
  simp only [mul_pow,Finset.prod_mul_distrib,Finset.prod_pow_eq_pow_sum,← pow_mul,nsmul_eq_mul,
    Nat.cast_id,Nat.mul_comm]

theorem scaled_eval_mem {ι C B F : Type*} [CommRing C] [CommRing B] [CommRing F] [Algebra B F]
    (S : Subalgebra B F) (c : C →+* F) (hc : ∀ a, c a ∈ S)
    (h : F) (hh : h ∈ S) (w : ι → ℕ) (x : ι → F) (hx : ∀ i, h^w i*x i ∈ S)
    (p : MvPolynomial ι C) (n : ℕ) (hp : weightedTotalDegree w p ≤ n) :
    h^n*eval₂ c x p ∈ S := by
  classical
  rw [eval₂_eq]
  change h^n * ∑ m ∈ p.support, _ ∈ S
  rw [Finset.mul_sum]
  apply S.sum_mem
  intro m hm
  have hn := (Finset.le_sup (f := Finsupp.weight w) hm).trans hp
  have ht : m.prod (fun j k => (h^w j*x j)^k) ∈ S := S.prod_mem (fun i _ => S.pow_mem (hx i) _)
  have H := S.mul_mem (S.pow_mem hh (n-Finsupp.weight w m)) (S.mul_mem (hc (p.coeff m)) ht)
  rw [scaled_product] at H
  convert H using 1
  rw [show n = (n-Finsupp.weight w m)+Finsupp.weight w m from (Nat.sub_add_cancel hn).symm] at ⊢
  simp only [Nat.add_sub_cancel_right,pow_add,Finsupp.prod]
  ring

theorem lower_component_bound {ι R : Type*} [CommRing R] (p : MvPolynomial ι R)
    (w : ι → ℕ) (n : ℕ) (hd : weightedTotalDegree w p ≤ n+1) :
    weightedTotalDegree w (p-weightedHomogeneousComponent w (n+1) p) ≤ n := by
  classical
  apply Finset.sup_le
  intro m hm
  have h := mem_support_iff.mp hm
  rw [coeff_sub,coeff_weightedHomogeneousComponent] at h
  split_ifs at h with he
  · exact (h (sub_self _)).elim
  · rw [sub_zero] at h
    have h' := (Finset.le_sup (f := Finsupp.weight w) (mem_support_iff.mpr h)).trans hd
    omega

end
end QS.ThreefoldFibreProof
