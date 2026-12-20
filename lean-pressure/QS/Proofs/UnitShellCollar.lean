module

public import QS.Proofs.UnitShell
public import QS.Defs.FlatCollar

/-! Lane M314 (geometric part (ii) of the pair M314/M315). From a valid `UnitShell`, build the
rotational collar of `unitStrengthCollar` (`QS/Proofs/FlatFrontierEstimates_witness.lean`):
the band, the flux label, the rotation action, the joint family and the reference chart. -/

namespace QS

open scoped ContDiff

/-- The geometric part: a valid analytic shell gives the unit-strength collar. -/
public theorem UnitShell.Valid.collar {S : UnitShell} (hS : S.Valid) :
    ∃ d : FlatCollar, d.Valid ∧ d.t₀ = 0 ∧ Set.EqOn d.s d.Ψ d.V ∧
      Set.EqOn d.Z (rotationField d.o d.e) d.V ∧
      ∀ x ∈ d.V, strengthSq d.B x = 1 ∧ angularPairing d.B d.Z x ≠ 0 := sorry

end QS
