module

public import QS.Proofs.BoundedConstantSum
public import QS.Proofs.BoundedVaryingSum

public section
namespace QS.TStar.Bounded

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

theorem leading_profile (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hc : 0 ≤ ν p.c) (he : 0 ≤ ν p.d) (hx : ResidueIndep ν ![p.x]) :
    0 < ν (p.c+p.d) ∧ Profile k := by
  obtain ⟨D,hD⟩ := exists_residue_derivation δ p.regular
  let a := reducedState p hc he (resMap ν) D
  have e : a.Equations k := reduced_equations p hc he _ D ((resMap_eq_zero_iff _).mpr p.positive) hD
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  have ht := ResidueIndep.transcendental_residue p.place (xO p hc he) hx
  have hi : a.Independent := transcendental_iff_injective.mp ht
  obtain ⟨hs,ho,hf,hg⟩ | ⟨hs,ho,hf,hh⟩ := e.affine_cases hi
  · exact ⟨(resMap_eq_zero_iff (sO p hc he)).mp hs,e.constant_profile hi hd hs ho hf hg⟩
  · exact (e.varying_false hi hd hs ho hf hh).elim

end QS.TStar.Bounded
