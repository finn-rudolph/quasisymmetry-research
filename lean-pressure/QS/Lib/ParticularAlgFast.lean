module

public import QS.Lib.ParticularAlgFourier
public import Mathlib.RingTheory.DedekindDomain.AdicValuation.Valuation
public import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The obstruction at the fast point, X158 §4. For rational phases,
if the residual has denominator q, multiplying each phase by q gives
a polynomial. Two opposite phases then give a factorization of q².
This replaces counting zeros and poles of a primitive clock. -/

@[expose] public section

namespace QS.ParticularAlg

open Polynomial IsDedekindDomain

noncomputable section

variable {K : Type*} [Field K] [Algebra ℂ K] [Algebra ℂ[X] K]
  [IsScalarTower ℂ ℂ[X] K] [IsFractionRing ℂ[X] K]

omit [IsFractionRing ℂ[X] K] in
private theorem lift_C (c : ℂ) : algebraMap ℂ[X] K (C c) = algebraMap ℂ K c := by
  rw [← Polynomial.algebraMap_eq]
  exact (IsScalarTower.algebraMap_apply ℂ ℂ[X] K c).symm

theorem Spectrum.degree_bound (a : Spectrum K) {P q : ℂ[X]} (hq : q ≠ 0)
    (he : algebraMap ℂ[X] K q * a.value = algebraMap ℂ[X] K P) :
    P.natDegree ≤ q.natDegree + q.natDegree := by
  have hr : ∀ i ∈ a.support, ∃ p : ℂ[X],
      algebraMap ℂ[X] K p = algebraMap ℂ[X] K q * a.phase i := by
    intro i hi
    apply HeightOneSpectrum.mem_integers_of_valuation_le_one K (R := ℂ[X])
    intro v
    refine a.val_scaled (v.valuation K) ?_ (v.valuation_le_one q) ?_ hi
    · intro c
      rw [← lift_C]
      exact v.valuation_le_one _
    · rw [he]
      exact v.valuation_le_one _
  choose! f hf using hr
  have hd : ∀ i ∈ a.support, (f i).natDegree ≤ q.natDegree + q.natDegree := by
    intro i hi
    have e : f i * f (-i) = q * q := by
      apply IsFractionRing.injective ℂ[X] K
      rw [map_mul, hf i hi, hf _ (a.opposite i hi), map_mul, mul_mul_mul_comm, a.unit i hi, mul_one]
    have hn : f i * f (-i) ≠ 0 := e.symm ▸ mul_ne_zero hq hq
    obtain ⟨hn₁, hn₂⟩ := mul_ne_zero_iff.mp hn
    have h := congrArg natDegree e
    rw [natDegree_mul hn₁ hn₂, natDegree_mul hq hq] at h
    omega
  have hp : P = q * C a.c + ∑ i ∈ a.support, C (a.amplitude i) * f i := by
    apply IsFractionRing.injective ℂ[X] K
    rw [← he, value, map_add, map_mul, lift_C, map_sum, mul_add, Finset.mul_sum]
    refine congrArg (_ + ·) (Finset.sum_congr rfl ?_)
    intro i hi
    rw [map_mul, lift_C, hf i hi, term, mul_left_comm]
  rw [hp]
  exact natDegree_add_le_of_degree_le ((natDegree_mul_C_le _ _).trans (Nat.le_add_right _ _))
    (natDegree_sum_le_of_forall_le _ _ fun i hi => (natDegree_C_mul_le _ _).trans (hd i hi))

private def cubic (l c₂ c₁ c₀ : ℂ) : ℂ[X] :=
  C l * X^3 + C c₂ * X^2 + C c₁ * X + C c₀

private theorem cubic_high (l c₂ c₁ c₀ : ℂ) (hl : l ≠ 0) :
    2 < (cubic l c₂ c₁ c₀).natDegree := by
  by_contra h
  have h0 := coeff_eq_zero_of_natDegree_lt (show (cubic l c₂ c₁ c₀).natDegree < 3 by omega)
  simp [cubic, coeff_C_mul, coeff_X_pow] at h0
  exact hl h0

private def denom (b : ℂ) : ℂ[X] := C 60 * X - C (5 * b)

private theorem denom_linear (b : ℂ) :
    denom b ≠ 0 ∧ (denom b).natDegree ≤ 1 := by
  constructor
  · intro h
    have he := congrArg (fun p : ℂ[X] => p.coeff 1) h
    norm_num [denom, coeff_C_mul, coeff_X, coeff_C] at he
  · unfold denom
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · exact (natDegree_C_mul_le _ _).trans natDegree_X.le
    · rw [natDegree_C]
      decide

/-- Constants of the affine parts are arbitrary. The factor e is Sn
in the notation of X158. Multiplying the second equation by five exposes
the integral coefficients supplied by the comparison. -/
structure FastEquations (R H N : K) (e a b d A B D : ℂ) : Prop where
  nonzero : e ≠ 0
  m8 : 36 * algebraMap ℂ K e * R^2 - 12 * R * H +
    algebraMap ℂ K a * R + algebraMap ℂ K b * H + algebraMap ℂ K d = 0
  n7 : 5 * N = 544 * algebraMap ℂ K e * R^2 - 192 * R * H +
    5 * (algebraMap ℂ K A * R + algebraMap ℂ K B * H + algebraMap ℂ K D)

omit [IsFractionRing ℂ[X] K] in
private theorem fast_eliminate {H N : K} {e a b d A B D : ℂ}
    (h : FastEquations (algebraMap ℂ[X] K X) H N e a b d A B D) :
    algebraMap ℂ[X] K (denom b) * N = algebraMap ℂ[X] K
      (cubic (-384 * e) (60 * A - 544 * b * e - 192 * a + 180 * B * e)
        (60 * D - 5 * b * A + 5 * a * B - 192 * d) (5 * d * B - 5 * b * D)) := by
  simp only [denom, cubic, map_sub, map_add, map_mul, map_pow, lift_C, map_neg, map_ofNat]
  linear_combination (12 * algebraMap ℂ[X] K X - algebraMap ℂ K b) * h.n7 +
    (192 * algebraMap ℂ[X] K X - 5 * algebraMap ℂ K B) * h.m8

/-- The two fast comparisons with a transcendental R are incompatible
with *any* finite real Fourier residual specialized to ℂ(R). -/
theorem Spectrum.not_fast (s : Spectrum K) {H : K} {e a b d A B D : ℂ}
    (h : FastEquations (algebraMap ℂ[X] K X) H s.value e a b d A B D) : False := by
  obtain ⟨hq, hd⟩ := denom_linear b
  have hi := s.degree_bound hq (fast_eliminate h)
  have hl : -384 * e ≠ 0 := mul_ne_zero (by norm_num) h.nonzero
  exact (not_lt_of_ge (hi.trans (Nat.add_le_add hd hd))) (cubic_high _ _ _ _ hl)

end

end QS.ParticularAlg
