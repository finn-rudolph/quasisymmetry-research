module

public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous
public import Mathlib.Algebra.MvPolynomial.Derivation
import Mathlib.Algebra.Group.Pointwise.Finset.Basic

/-! A monomial lies below a prescribed degree when the difference belongs to a chosen
additive submonoid. This treats an ordinary bound and a missing layer in the same way. -/

public section
namespace QS

open MvPolynomial Finsupp
open scoped Pointwise

variable {σ R : Type*} [CommRing R]

@[expose] def HasWeightBound (w : σ → ℤ) (S : AddSubmonoid ℤ) (n : ℤ) (p : MvPolynomial σ R) : Prop :=
  ∀ m ∈ p.support, n - weight w m ∈ S

namespace HasWeightBound

variable {w : σ → ℤ} {S : AddSubmonoid ℤ} {n k : ℤ} {p q : MvPolynomial σ R}

theorem mono (hp : HasWeightBound w S n p) (hk : k-n ∈ S) : HasWeightBound w S k p := by
  intro m hm
  simpa only [sub_add_sub_cancel] using S.add_mem hk (hp m hm)

theorem zero (w : σ → ℤ) (S : AddSubmonoid ℤ) (n : ℤ) :
    HasWeightBound w S n (0 : MvPolynomial σ R) := by simp [HasWeightBound]

theorem monomial (m : σ →₀ ℕ) (r : R) (h : n - weight w m ∈ S) :
    HasWeightBound w S n (MvPolynomial.monomial m r) := by
  classical
  intro a ha
  obtain rfl := Finset.mem_singleton.mp (MvPolynomial.support_monomial_subset ha)
  exact h

theorem C (w : σ → ℤ) (S : AddSubmonoid ℤ) (r : R) :
    HasWeightBound w S 0 (MvPolynomial.C r) := monomial _ _ (by simp)

theorem X (w : σ → ℤ) (S : AddSubmonoid ℤ) (i : σ) :
    HasWeightBound w S (w i) (MvPolynomial.X i : MvPolynomial σ R) :=
  monomial _ _ (by simp [weight_single])

theorem add (hp : HasWeightBound w S n p) (hq : HasWeightBound w S n q) :
    HasWeightBound w S n (p+q) := by
  classical
  intro m hm
  exact (Finset.mem_union.mp (MvPolynomial.support_add hm)).elim (hp m) (hq m)

theorem neg (hp : HasWeightBound w S n p) : HasWeightBound w S n (-p) := by
  intro m hm
  apply hp m
  simpa [MvPolynomial.mem_support_iff] using hm

theorem mul (hp : HasWeightBound w S n p) (hq : HasWeightBound w S k q) :
    HasWeightBound w S (n+k) (p*q) := by
  classical
  intro m hm
  obtain ⟨a, ha, b, hb, rfl⟩ := Finset.mem_add.mp (MvPolynomial.support_mul p q hm)
  rw [map_add, add_sub_add_comm]
  exact S.add_mem (hp a ha) (hq b hb)

theorem pow (hp : HasWeightBound w S n p) (a : ℕ) :
    HasWeightBound w S (a • n) (p^a) := by
  induction a with
  | zero => simpa using C w S (1 : R)
  | succ a ih => simpa only [succ_nsmul, pow_succ] using ih.mul hp

theorem sum {ι : Type*} (t : Finset ι) (f : ι → MvPolynomial σ R)
    (hf : ∀ i ∈ t, HasWeightBound w S n (f i)) : HasWeightBound w S n (∑ i ∈ t, f i) := by
  classical
  induction t using Finset.induction_on with
  | empty => simpa using zero w S n
  | insert a t ha ih =>
    rw [Finset.sum_insert ha]
    exact (hf _ (Finset.mem_insert_self ..)).add (ih (fun i hi => hf i (Finset.mem_insert_of_mem hi)))

theorem list_sum {ι : Type*} (l : List ι) (f : ι → MvPolynomial σ R)
    (hf : ∀ i ∈ l, HasWeightBound w S n (f i)) : HasWeightBound w S n (l.map f).sum := by
  induction l with
  | nil => exact zero w S n
  | cons a l ih =>
    exact (hf _ (List.mem_cons_self ..)).add (ih (fun i hi => hf i (List.mem_cons_of_mem _ hi)))

theorem list_prod {ι : Type*} (l : List ι) (v : ι → MvPolynomial σ R) (g : ι → ℤ)
    (hv : ∀ i, HasWeightBound w S (g i) (v i)) :
    HasWeightBound w S (l.map g).sum (l.map v).prod := by
  induction l with
  | nil => simpa using C w S (1 : R)
  | cons i l ih => exact (hv i).mul ih

theorem prod {ι : Type*} (t : Finset ι) (v : ι → MvPolynomial σ R) (g : ι → ℤ)
    (hv : ∀ i ∈ t, HasWeightBound w S (g i) (v i)) :
    HasWeightBound w S (∑ i ∈ t, g i) (∏ i ∈ t, v i) := by
  classical
  induction t using Finset.induction_on with
  | empty => simpa using C w S (1 : R)
  | insert a t ha ih =>
    rw [Finset.sum_insert ha, Finset.prod_insert ha]
    exact (hv _ (Finset.mem_insert_self ..)).mul (ih (fun i hi => hv i (Finset.mem_insert_of_mem hi)))

/-- Substituting expressions with the corresponding bounds preserves the bound on the input. -/
theorem aeval {τ : Type*} {w' : τ → ℤ} {f : MvPolynomial τ R} (hf : HasWeightBound w' S n f)
    (v : τ → MvPolynomial σ R) (hv : ∀ j, HasWeightBound w S (w' j) (v j)) :
    HasWeightBound w S n (MvPolynomial.aeval v f) := by
  classical
  rw [f.as_sum, map_sum]
  apply sum
  intro m hm
  rw [aeval_monomial, MvPolynomial.algebraMap_eq]
  have h := (C w S (f.coeff m)).mul
    (prod m.support (fun i => v i ^ m i) (fun i => m i • w' i) (fun i _ => (hv i).pow _))
  rw [zero_add] at h
  exact h.mono (hf m hm)

theorem mkDerivation (F : σ → MvPolynomial σ R) (hF : ∀ i, HasWeightBound w S (w i+k) (F i))
    (hp : HasWeightBound w S n p) :
    HasWeightBound w S (n+k) (MvPolynomial.mkDerivation R F p) := by
  classical
  rw [p.as_sum, map_sum]
  apply sum
  intro m hm
  rw [mkDerivation_monomial, ← MvPolynomial.C_mul', Finsupp.sum]
  rw [← zero_add (n+k)]
  apply (C w S (p.coeff m)).mul
  apply sum
  intro i hi
  rw [smul_eq_mul]
  apply (monomial _ _ (n := weight w (m - single i 1)) (by simp)).mul (hF i) |>.mono
  have he := weight_sub_single_add (w := w) (Finsupp.mem_support_iff.mp hi)
  convert hp m hm using 1
  omega

end HasWeightBound
end QS
