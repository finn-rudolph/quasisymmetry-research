module

public import QS.Proofs.UnitShell

/-! Lane M315 (analytic existence, part (i) of the pair M314/M315). Fact [0eb11dc3]: M186's
unit-strength rotational shells in regular flux, with flux coordinates. The definition
`QS.UnitShell.Valid` is owned by lane M314 (`QS/Proofs/UnitShell.lean`). -/

namespace QS

/-- An analytic unit-strength rotational shell exists (M186, Nishida's theorem). -/
public theorem UnitShell.exists_valid : ∃ S : UnitShell, S.Valid := sorry

end QS
