module

public import Mathlib.RingTheory.AlgebraicIndependent.Defs
public import Mathlib.RingTheory.Valuation.ValuationSubring
public import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.RingTheory.Valuation.LocalSubring
import Mathlib.Data.Finset.Max
import Mathlib.RingTheory.LocalRing.RingHom.Basic
import Mathlib.RingTheory.Localization.AtPrime.Basic

namespace QS

/-- Independent coordinates admit simultaneous specialization in some valuation subring
of the ambient field, with the coefficient field embedded in the residue field. -/
public theorem independent_valuation_specialization {k F ι : Type*} [Field k] [Field F]
    [Algebra k F] {x : ι → F} (hi : AlgebraicIndependent k x) (b : ι → k) :
    ∃ (V : ValuationSubring F) (C : k →+* V) (X : ι → V),
      (∀ c, (C c : F) = algebraMap k F c) ∧ (∀ i, (X i : F) = x i) ∧
      ∀ i, IsLocalRing.residue V (X i) = IsLocalRing.residue V (C (b i)) := by
  let P := MvPolynomial ι k
  let ev := (MvPolynomial.aeval (R := k) x).toRingHom
  let φ := MvPolynomial.eval b
  let m := RingHom.ker φ
  let : m.IsPrime := RingHom.ker_isPrime φ
  let A := Localization.AtPrime m
  let f : A →+* F := IsLocalization.lift (M := m.primeCompl) (g := ev) (fun y =>
    isUnit_iff_ne_zero.mpr (fun hy => y.2 (by
      have h : (y : P) = 0 := hi (hy.trans ev.map_zero.symm)
      simp [h])))
  obtain ⟨V, hV, hl⟩ := IsLocalRing.exists_factor_valuationRing f
  let j : A →+* V := f.codRestrict V.toSubring hV
  let ρ := j.comp (algebraMap P A)
  refine ⟨V, ρ.comp MvPolynomial.C, fun i => ρ (MvPolynomial.X i), ?_, ?_, ?_⟩
  · intro c
    change f (algebraMap P A (MvPolynomial.C c)) = _
    rw [IsLocalization.lift_eq]
    exact MvPolynomial.aeval_C _ _
  · intro i
    change f (algebraMap P A (MvPolynomial.X i)) = _
    rw [IsLocalization.lift_eq]
    exact MvPolynomial.aeval_X _ _
  · intro i
    apply sub_eq_zero.mp
    rw [← map_sub]
    change IsLocalRing.residue V (ρ (MvPolynomial.X i) - ρ (MvPolynomial.C (b i))) = 0
    rw [← map_sub, IsLocalRing.residue_eq_zero_iff]
    apply map_nonunit j
    rw [← Localization.AtPrime.map_eq_maximalIdeal]
    apply Ideal.mem_map_of_mem
    change φ (_ - _) = 0
    simp [φ]

/-- Scale projective coordinates into a valuation ring with a coordinate equal to one. -/
public theorem normalize_valuation_coordinates {F ι : Type*} [Field F] [Fintype ι]
    (V : ValuationSubring F) (v : ι → F) (i₀ : ι) (hi₀ : v i₀ = 1) :
    ∃ (g : V) (y : ι → V), (g : F) ≠ 0 ∧ (∀ i, (y i : F) = v i * g) ∧ ∃ j, y j = 1 := by
  classical
  obtain ⟨j,_,hj⟩ := Finset.univ.exists_max_image (fun i => V.valuation (v i)) ⟨i₀, Finset.mem_univ _⟩
  have hn : v j ≠ 0 := by
    intro h
    have h' := hj i₀ (Finset.mem_univ _)
    simp [hi₀,h] at h'
  have hm (i : ι) : v i / v j ∈ V := (V.valuation_le_one_iff _).mp (by
    rw [V.valuation.map_div, div_le_one₀ (V.valuation.pos_iff.mpr hn)]
    exact hj i (Finset.mem_univ _))
  refine ⟨⟨(v j)⁻¹, by simpa [hi₀] using hm i₀⟩, fun i => ⟨v i / v j, hm i⟩,
    inv_ne_zero hn, fun i => div_eq_mul_inv .., j, Subtype.ext (div_self hn)⟩

end QS
