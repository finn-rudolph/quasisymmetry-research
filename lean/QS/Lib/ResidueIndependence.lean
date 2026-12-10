module

public import QS.Lib.ValuationTaylor
public import Mathlib.RingTheory.AlgebraicIndependent.Defs

namespace QS.TStar

/-- Relate the polynomial valuation test to algebraic independence in the residue field. -/
public theorem residueIndep_iff_residues {F : Type} [Field F] [Algebra ℂ F]
    {ν : AddValuation F (WithTop ℤ)} (hc : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0)
    [Algebra ℂ (ResField ν)]
    (hmap : (resMap ν).comp (valuationRingConstants ν hc) = algebraMap ℂ (ResField ν))
    {ι : Type} (g : ι → valRing ν) :
    ResidueIndep ν (fun i => (g i : F)) ↔ AlgebraicIndependent ℂ (fun i => resMap ν (g i)) := by
  let e := MvPolynomial.eval₂Hom (valuationRingConstants ν hc) g
  have hF (P) : (e P : F) = MvPolynomial.aeval (fun i => (g i : F)) P :=
    MvPolynomial.map_eval₂Hom _ _ (valRing ν).subtype P
  have hres (P) : resMap ν (e P) = MvPolynomial.aeval (fun i => resMap ν (g i)) P := by
    rw [show resMap ν (e P) = _ from MvPolynomial.map_eval₂Hom _ _ _ _, hmap]
    rfl
  rw [algebraicIndependent_iff]
  constructor
  · intro h P hzero
    by_contra hne
    have pos := (residue_zero_iff_pos ν _).mp ((hres P).trans hzero)
    rw [hF, h.2 P hne] at pos
    exact lt_irrefl _ pos
  · intro h
    refine ⟨fun i => (mem_valRing ν _).mp (g i).property, fun P hP => ?_⟩
    rw [← hF]
    apply le_antisymm _ ((mem_valRing ν _).mp (e P).property)
    by_contra! pos
    exact hP (h P ((hres P).symm.trans ((residue_zero_iff_pos ν _).mpr pos)))

end QS.TStar
