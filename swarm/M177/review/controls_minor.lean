module

import QS.Data.CertMinorC3

/-! M177 referee: which sub-check makes each control of form 8a fail (not a certificate). -/

open QS.Cert

-- singular control: the head passes and the packing succeeds, so segment 0 fails in the elimination.
example : minorHead Data.C3.minor161_singular = true := by decide +kernel
example : (packMinor Data.C3.minor161_singular).isSome = true := by decide +kernel
-- bad checkpoint: the head passes, and the packed rows equal the accepted certificate's (same rows, same
-- selection), whose 80 steps give cp80 (segment 0 of the accepted certificate); so the comparison fails.
example : minorHead Data.C3.minor161_badcp = true := by decide +kernel
example : (Data.C3.minor161_badcp.cps.map Prod.fst) = [80] := by decide +kernel
example : (Data.C3.minor161_badcp.rows = Data.C3.minor161.rows ∧
    Data.C3.minor161_badcp.rowSel = Data.C3.minor161.rowSel ∧
    Data.C3.minor161_badcp.omitCols = Data.C3.minor161.omitCols) := ⟨rfl, rfl, rfl⟩
