module

public import QS.Defs.TStarGradings
public import QS.Defs.Places
import QS.Lib.AdjoinTrdeg
import QS.Lib.CertChart
import Mathlib.Tactic.Ring

/-! Independence of the position coordinates and dominance of the position torus. -/

public section
namespace QS.TStar

open MvPolynomial

noncomputable section

@[expose] def positionImage (I : Ideal ChartRing) (j : Fin 3) : FunctionField I :=
  toFF I (coord (position j))

theorem positionField_eq_adjoin (I : Ideal ChartRing) [I.IsPrime] :
    positionField I = IntermediateField.adjoin ℂ (Set.range (positionImage I)) := rfl

theorem toFF_eq_zero_iff_mem (I : Ideal ChartRing) [I.IsPrime] (f : ChartRing) :
    toFF I f = 0 ↔ f ∈ I := by
  rw [← Ideal.Quotient.eq_zero_iff_mem]
  exact map_eq_zero_iff _ (IsFractionRing.injective (ChartRing ⧸ I) (FunctionField I))

theorem positionImage_mem (I : Ideal ChartRing) [I.IsPrime] (j : Fin 3) :
    positionImage I j ∈ positionField I :=
  IntermediateField.subset_adjoin ℂ _ ⟨j, rfl⟩

theorem positionImage_ne_zero (I : Ideal ChartRing) [I.IsPrime] (j : Fin 3) :
    positionImage I j ≠ 0 :=
  ((IsUnit.of_mul_eq_one _ (Cert.coord_mul_inv j)).map (toFF I)).ne_zero

theorem toFF_xi (I : Ideal ChartRing) [I.IsPrime] (j : Fin 3) :
    toFF I (proj (xi j)) = (positionImage I j)⁻¹ := by
  apply (mul_right_inj' (positionImage_ne_zero I j)).mp
  rw [mul_inv_cancel₀ (positionImage_ne_zero I j)]
  simpa only [positionImage, map_mul, map_one] using congrArg (toFF I) (Cert.coord_mul_inv j)

theorem toFF_complex (I : Ideal ChartRing) (z : ℂ) :
    toFF I (algebraMap ℂ ChartRing z) = algebraMap ℂ (FunctionField I) z :=
  (IsScalarTower.algebraMap_apply ℂ ChartRing (FunctionField I) z).symm

/-- The seven coordinates generate the whole function field. -/
theorem field_eq_top_of_coords_mem (I : Ideal ChartRing) [I.IsPrime]
    (M : IntermediateField ℂ (FunctionField I)) (h : ∀ i, toFF I (coord i) ∈ M) : M = ⊤ := by
  have hpoly (p : Poly) : toFF I (proj p) ∈ M := by
    induction p using MvPolynomial.induction_on with
    | C r => exact M.algebraMap_mem r
    | add p q hp hq => simpa only [map_add] using M.add_mem hp hq
    | mul_X p j hp =>
      rw [map_mul, map_mul]
      apply M.mul_mem hp
      cases j with
      | inl i => exact h i
      | inr i => exact toFF_xi I i ▸ M.inv_mem (h (position i))
  apply top_unique
  intro v _
  obtain ⟨r, s, _, rfl⟩ := IsFractionRing.div_surjective (ChartRing ⧸ I) v
  obtain ⟨r, rfl⟩ := Ideal.Quotient.mk_surjective r
  obtain ⟨s, rfl⟩ := Ideal.Quotient.mk_surjective s
  obtain ⟨r, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations r
  obtain ⟨s, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations s
  exact M.div_mem (hpoly r) (hpoly s)

/-- Clear a Laurent position expression by a unit which itself is a position polynomial. -/
theorem exists_clear_position_denominator (f : ChartRing) (hf : f ∈ positions) :
    ∃ n d : MvPolynomial (Fin 3) ℂ, let ev := aeval (R := ℂ) (coord ∘ position)
      IsUnit (ev d) ∧ ev d * f = ev n := by
  let ev := aeval (R := ℂ) (coord ∘ position)
  change ∃ n d, IsUnit (ev d) ∧ ev d * f = ev n
  induction hf using Algebra.adjoin_induction with
  | mem x hx =>
    rcases hx with ⟨j, rfl⟩ | ⟨j, rfl⟩
    · exact ⟨X j, 1, by simp, by simp [ev]⟩
    · refine ⟨1, X j, ?_, ?_⟩
      · simpa [ev] using IsUnit.of_mul_eq_one _ (Cert.coord_mul_inv j)
      · simpa [ev] using Cert.coord_mul_inv j
  | algebraMap c => exact ⟨C c, 1, by simp, by simp [ev]⟩
  | add p q _ _ hp hq =>
    obtain ⟨a, b, hb, h⟩ := hp
    obtain ⟨c, d, hd, h'⟩ := hq
    refine ⟨d * a + b * c, b * d, by simpa using hb.mul hd, ?_⟩
    simp only [map_add, map_mul, ← h, ← h']
    ring
  | mul p q _ _ hp hq =>
    obtain ⟨a, b, hb, h⟩ := hp
    obtain ⟨c, d, hd, h'⟩ := hq
    refine ⟨a * c, b * d, by simpa using hb.mul hd, ?_⟩
    simp only [map_mul, ← h, ← h']
    ring

theorem dominatesPositions_of_independent (I : Ideal ChartRing) [I.IsPrime]
    (hI : AlgebraicIndependent ℂ (positionImage I)) : DominatesPositions I := by
  intro f hf hmem
  obtain ⟨n, d, hd, hn⟩ := exists_clear_position_denominator f hf
  let φ := IsScalarTower.toAlgHom ℂ ChartRing (FunctionField I)
  have he := congrArg φ hn
  have hz : φ f = 0 := (toFF_eq_zero_iff_mem I f).2 hmem
  rw [map_mul, hz, mul_zero, MvPolynomial.comp_aeval_apply] at he
  have hn0 : n = 0 := hI (he.symm.trans (map_zero _).symm)
  rw [hn0, map_zero] at hn
  exact hd.mul_right_eq_zero.mp hn

theorem trdeg_positionField_le_two_of_not_dominant (I : Ideal ChartRing) [I.IsPrime]
    (h : ¬ DominatesPositions I) : Algebra.trdeg ℂ (positionField I) ≤ 2 := by
  apply (Cardinal.lt_natCast_add_one_iff (n := 2)).mp
  apply lt_of_not_ge
  intro hle
  apply h
  apply dominatesPositions_of_independent
  apply algebraicIndependent_of_card_le_trdeg_adjoin
  rw [positionField_eq_adjoin] at hle
  rw [← Nat.cast_succ] at hle
  simpa using hle

end
end QS.TStar
