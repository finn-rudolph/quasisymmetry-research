module

public import QS.Defs.Places

public section
namespace QS.TStar

theorem Moving.exists_induced_ne_zero {k : Constants ℂ} {I : Ideal ChartRing} [I.IsPrime]
    {L : Type} [Field L] [Algebra ℂ L] [Algebra (FunctionField I) L]
    {D' : Derivation ℂ L L} (h : Moving k I) (hD : IsInduced k I D') : ∃ x, D' x ≠ 0 := by
  obtain ⟨i,hi⟩ := h
  refine ⟨toExt I L (coord i), ?_⟩
  rw [hD]
  intro he
  have h0 := (algebraMap (FunctionField I) L).injective (he.trans (map_zero _).symm)
  let incl := @algebraMap (ChartRing ⧸ I) (FunctionField I) inferInstance inferInstance inferInstance
  have he' : incl (Ideal.Quotient.mk I (D k (coord i))) = incl 0 := h0.trans (map_zero incl).symm
  exact hi (Ideal.Quotient.eq_zero_iff_mem.mp (IsFractionRing.injective _ _ he'))

end QS.TStar
