module

public import QS.Statements.OneSlopeSurface
import QS.Proofs.AlgebraicCentreReduction
import QS.Proofs.SurfaceParameters
import QS.Proofs.PlaceInduced
import QS.Proofs.StationarySlopeCoordinates
import QS.Proofs.StationarySpecialization
import QS.Lib.ResultantSpecialization
import Mathlib.Analysis.Complex.Polynomial.Basic

namespace QS

open TStar
open scoped IntermediateField

/-- The two cleared chart rows for a stationary slope. The coefficient variables are
t and Dt. The specialization takes the leading scaling with c=d. -/
theorem stationarySlope_chart_rows (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I) (hD : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t))
    (side : Bool) (h : StationaryCoordinates k I side) :
    let A := MvPolynomial (Fin 2) ℂ
    let ev := MvPolynomial.aeval ![toFF I (coord .t), toFF I (D k (coord .t))]
    ∃ (p q : Polynomial A) (z : FunctionField I) (σ : A →+* ℂ) (a b : ℂ),
      p.eval₂ ev.toRingHom z = 0 ∧ q.eval₂ ev.toRingHom z = 0 ∧ p.natDegree ≤ 2 ∧
      a ≠ 0 ∧ b ≠ 0 ∧
      p.map σ = Polynomial.C a * ((Polynomial.X - Polynomial.C 12) * (Polynomial.X - Polynomial.C 8)) ∧
      q.map σ = Polynomial.C b * (Polynomial.X - Polynomial.C 4) *
        (Polynomial.X ^ 2 + Polynomial.C 2 * Polynomial.X - Polynomial.C 64) :=
  StationaryRows.chart_rows k I hJ hD side h

private theorem stationarySlope_speed_relation (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I) (hD : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t))
    (h : ConstMod I (coord .a) ∨ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * coord .t)) :
    ∃ P : MvPolynomial (Fin 2) ℂ, P ≠ 0 ∧ MvPolynomial.aeval ![coord .t, D k (coord .t)] P ∈ I := by
  have hs : ∃ side, StationaryCoordinates k I side := by
    rcases h with h | h
    · exact ⟨false, stationaryCoordinates_of_const k hdl I hD false h⟩
    · exact ⟨true, stationaryCoordinates_of_const k hdl I hD true h⟩
  obtain ⟨side, hside⟩ := hs
  obtain ⟨p, q, z, σ, a, b, hp, hq, hdeg, ha, hb, hf, hg⟩ :=
    stationarySlope_chart_rows k hdl I hJ hD ht side hside
  have hd : (p.map σ).natDegree = 2 := by
    rw [hf, Polynomial.natDegree_C_mul ha, Polynomial.natDegree_mul
      (Polynomial.X_sub_C_ne_zero 12) (Polynomial.X_sub_C_ne_zero 8)]
    simp
  have hle : (p.map σ).natDegree ≤ p.natDegree := Polynomial.natDegree_map_le
  have hd' : p.natDegree = 2 := le_antisymm hdeg (hd.symm.trans_le hle)
  have hc : IsCoprime (p.map σ) (q.map σ) := by
    apply (Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℂ ℂ (p.map σ) (q.map σ)).mpr
    rw [hf, hg]
    intro x
    simp only [map_mul, map_sub, map_add, map_pow, Polynomial.aeval_C, Algebra.algebraMap_self,
      RingHom.id_apply, Polynomial.aeval_X, mul_ne_zero_iff]
    by_cases h12 : x = 12
    · subst x; right; norm_num [hb]
    by_cases h8 : x = 8
    · subst x; right; norm_num [hb]
    exact Or.inl ⟨ha, sub_ne_zero.mpr h12, sub_ne_zero.mpr h8⟩
  obtain ⟨P, hn, hP⟩ := exists_relation_of_coprime_specialization p q _ z hp hq σ
    (hd.trans hd'.symm) (by omega) hc
  refine ⟨P, hn, (toExt_eq_zero_iff I (FunctionField I) _).mp ?_⟩
  let φ := IsScalarTower.toAlgHom ℂ ChartRing (FunctionField I)
  change φ (MvPolynomial.aeval ![coord .t, D k (coord .t)] P) = 0
  rw [MvPolynomial.comp_aeval_apply]
  change MvPolynomial.aeval _ P = 0 at hP
  convert hP using 2
  congr 1
  funext i
  fin_cases i <;> rfl

public theorem OneSlopeSurface.proof : OneSlopeSurface := by
  intro k hdl I hI hJ hD h
  let F := FunctionField I
  let B := ℂ⟮toFF I (coord .t)⟯
  have constval (f : ChartRing) (hf : ConstMod I f) : ∃ b : ℂ, toFF I f = algebraMap ℂ F b := by
    obtain ⟨b, hb⟩ := hf
    have hv := (toExt_eq_zero_iff I F _).mpr hb
    rw [map_sub, toExt_const, sub_eq_zero] at hv
    exact ⟨b, hv⟩
  have hmem (f : ChartRing) (hf : ConstMod I f) : toFF I f ∈ B := by
    obtain ⟨b, hb⟩ := constval f hf
    exact hb.symm ▸ B.algebraMap_mem b
  have ha : toFF I (coord .a) ∈ B := by
    rcases h with h | h
    · exact hmem _ h
    have hb := hmem _ h
    rw [map_add, map_mul] at hb
    have hl : toFF I (algebraMap ℂ ChartRing k.dl) ∈ B := B.algebraMap_mem _
    have ht := IntermediateField.mem_adjoin_simple_self ℂ (toFF I (coord .t))
    simpa using B.sub_mem hb (B.mul_mem hl ht)
  apply trdeg_le_one_of_algebraic_t_speed k hdl I hD (isAlgebraic_algebraMap (⟨_, ha⟩ : B))
  by_cases ht : ConstMod I (coord .t)
  · obtain ⟨b, hb⟩ := constval _ ht
    obtain ⟨δ, he, _⟩ := PlaceInduced.proof k I hI hD F
    have hv : δ (toFF I (coord .t)) = toFF I (D k (coord .t)) := he _
    rw [hb, Derivation.map_algebraMap] at hv
    rw [← hv]
    exact isAlgebraic_zero
  exact algebraic_of_relation_mod I _ _ ht (stationarySlope_speed_relation k hdl I hJ hD ht h)

end QS
