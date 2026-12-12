module

public import QS.Data.NZeroC1Field
public import QS.Defs.CertTableAtOne
public import QS.Defs.TStarSystem
import Mathlib.Tactic.FinCases

/-! M160 C1 (E1b). The seven packed components used by the derivative checker
are the seven frozen field tables at δ = 1. The bias loses one copy of the
differentiated variable precisely for the three position coordinates. -/

public section
namespace QS.NineRowsGenericFibreProof

open TStar Cert Cert.Data.NZeroC1

/-- Both the coefficient multiplier and the packed polynomial are tied to the
field table. The indexing uses the actual component list of C1. -/
theorem fieldComponentsAtOne (j : Fin 7) :
    let component : Coord := ![Coord.t, .c, .d, .a, .u, .v, .eta] j
    ∃ n : ℤ, (n : ℚ) = fieldDen * (fieldTable component).scale ∧
      components[j.val]?.map Prod.fst = some j.val ∧
      (components[j.val]?.map fun p =>
        checkTableAtOne x91Alph (dropVar bias j.val) n (fieldTable component) 7 p.2) = some true := by
  fin_cases j <;> first
    | exact ⟨512, by decide +kernel⟩
    | exact ⟨16, by decide +kernel⟩
    | exact ⟨1, by decide +kernel⟩

end QS.NineRowsGenericFibreProof
