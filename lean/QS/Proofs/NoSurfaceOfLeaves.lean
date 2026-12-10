module

public import QS.Statements.NoSurfaceOfLeaves
import QS.Proofs.SurfaceCoordinates
import QS.Proofs.PlaceInduced
import QS.Proofs.PlaceShift
import QS.Lib.ValuationTaylor
import QS.Lib.GenericParameterPlace
import Mathlib.RingTheory.FiniteType
import Mathlib.RingTheory.EssentialFiniteness

namespace QS

open TStar

private theorem no_surface_at_generic_place
    (sh : PlaceShiftTX) (rs : RegularSlope) (bc : RegularBoundedCentre)
    (sub : RegularSubwall) (wall : RegularWallMoving) (tr : NoTransversalTX) (log : NoLogPoleTX)
    (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0) (I : Ideal ChartRing) [hI : I.IsPrime]
    (hJ : J k ≤ I) (hD : IsDStable k I) (hm : Moving k I) (hdim : trdegMod I = 2)
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 < ν (toFF I (coord .t))) (hx : ResidueIndep ν ![toFF I (xMean k)]) : False := by
  let F := FunctionField I
  let π := toExt I F
  let v := fun f => ν (π f)
  have ht' : 0 < v (coord .t) := ht
  have hx' : ResidueIndep ν ![π (xMean k)] := hx
  have hdl := left_ne_zero_of_mul hk
  obtain ⟨δ, hi, _⟩ := PlaceInduced.proof k I hI hD F
  obtain ⟨s, hs, hex, _, _⟩ := sh k I hI hJ hD hm hdim F δ hi ν hν ht' hx'
  change (s : WithTop ℤ) = min (v (ell k)) (v (D k (xMean k))) at hs
  by_cases hs0 : 0 ≤ s
  · have reg := (PlaceShift.proof k I hI hD F δ hi ν hν).2.2.mpr (hex.1.mono hs0)
    obtain ⟨hxb, _, hwall⟩ := rs k hdl I hI hJ hD hm F δ hi ν hν ht' reg
    have hwall' := hwall hx'
    rcases eq_or_lt_of_le hwall' with eq | pos
    · exact wall k hk I hI hJ hD hm F δ hi ν hν ht' reg hx' eq.symm
    by_cases hz : v (spin k) < 0
    · apply sub k hdl I hI hJ hD hm F δ hi ν hν ht' reg hx' hz
      simpa only [map_mul, map_pow, AddValuation.map_mul, AddValuation.map_pow] using pos
    let A := (valRing ν).toSubring.comap π
    have mem (f : ChartRing) : f ∈ A ↔ 0 ≤ v f := mem_valRing ν _
    have hc (c : ℂ) : algebraMap ℂ ChartRing c ∈ A := by
      apply (mem _).mpr
      change 0 ≤ ν (toExt I F (algebraMap ℂ ChartRing c))
      rw [toExt_const]
      exact (mem_valRing ν _).mp ((valuationRingConstants ν hν.trivial_on_const) c).property
    have hl : 0 ≤ min (v (ell k)) (v (D k (xMean k))) := hs ▸ WithTop.coe_nonneg.mpr hs0
    obtain ⟨hcb, hdb⟩ := coords_mem_of_ell_spin hc k ((mem _).mpr ht'.le) ((mem _).mpr hxb)
      ((mem _).mpr (le_min_iff.mp hl).1) ((mem _).mpr (le_of_not_gt hz))
    obtain ⟨b, hb⟩ := bc k hdl I hI hJ hD hm F δ hi ν hν ht' reg ((mem _).mp hcb) ((mem _).mp hdb)
    let P : MvPolynomial (Fin 1) ℂ := MvPolynomial.X 0 - MvPolynomial.C b
    have hP : P ≠ 0 := by
      intro hz
      have h := congrArg (MvPolynomial.aeval (fun _ : Fin 1 => b + 1)) hz
      simp [P] at h
    apply (ne_of_gt hb)
    simpa only [map_sub, toExt_const, P, MvPolynomial.aeval_X, MvPolynomial.aeval_C,
      Matrix.cons_val_zero, π] using hx'.2 P hP
  · have hmin : min (v (ell k)) (v (D k (xMean k))) < 0 := hs ▸ WithTop.coe_lt_zero.mpr (lt_of_not_ge hs0)
    rcases lt_or_ge (v (ell k)) (v (D k (xMean k))) with h | h
    · exact tr k hk I hI hJ hD hm hdim F δ hi ν hν ht' hx' (by simpa only [min_eq_left h.le] using hmin) h
    · exact log k hdl I hI hJ hD hm hdim F δ hi ν hν ht' hx' (by simpa only [min_eq_right h] using hmin) h

set_option backward.isDefEq.respectTransparency false in
private theorem functionField_essFiniteType (I : Ideal ChartRing) [I.IsPrime] :
    Algebra.EssFiniteType ℂ (FunctionField I) := by
  let cs : Fin 7 → Coord := ![.t, .c, .d, .a, .u, .v, .eta]
  let : Finite Coord := Finite.of_surjective cs (by
    intro i
    cases i
    all_goals first | exact ⟨0, rfl⟩ | exact ⟨1, rfl⟩ | exact ⟨2, rfl⟩ | exact ⟨3, rfl⟩ |
      exact ⟨4, rfl⟩ | exact ⟨5, rfl⟩ | exact ⟨6, rfl⟩)
  let : Algebra.EssFiniteType (ChartRing ⧸ I) (FunctionField I) :=
    Algebra.EssFiniteType.of_isLocalization (FunctionField I) (nonZeroDivisors (ChartRing ⧸ I))
  exact Algebra.EssFiniteType.comp ℂ (ChartRing ⧸ I) (FunctionField I)

public theorem NoSurfaceOfLeaves.proof : NoSurfaceOfLeaves := by
  intro ct alg sh rs bc sub wall tr log k hk I hI hJ hD hm hdim
  have ht : ¬ ConstMod I (coord .t) := fun hc => ct k (left_ne_zero_of_mul hk) I hI hJ hD hc hm
  by_cases dep : ∃ P : MvPolynomial (Fin 2) ℂ, P ≠ 0 ∧ MvPolynomial.aeval ![coord .t, xMean k] P ∈ I
  · exact alg k hk I hI hJ hD hm hdim ht dep
  let F := FunctionField I
  let : Algebra.EssFiniteType ℂ F := functionField_essFiniteType I
  have hi : AlgebraicIndependent ℂ ![toFF I (coord .t), toFF I (xMean k)] := by
    apply algebraicIndependent_iff.mpr
    intro P hv
    by_contra hP
    apply dep
    refine ⟨P, hP, (toExt_eq_zero_iff I F _).mp ?_⟩
    let φ := IsScalarTower.toAlgHom ℂ ChartRing F
    change φ (MvPolynomial.aeval ![coord .t, xMean k] P) = 0
    rw [MvPolynomial.comp_aeval_apply]
    convert hv using 2
    congr 1
    funext i
    fin_cases i <;> rfl
  obtain ⟨ν, hν, htv, hxv⟩ := exists_generic_parameter_place _ _ hi hdim
  exact no_surface_at_generic_place sh rs bc sub wall tr log k hk I hJ hD hm hdim ν hν htv hxv

end QS
