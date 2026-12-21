module

public import QS.Statements.FiniteOrderFrontier
import QS.Proofs.FiniteOrderFrontier_of
import QS.Proofs.FiniteOrderCommonLine
import QS.Proofs.IsodynamicZeroPairingJoin
import QS.Proofs.IsodynamicNonzeroPairingJoin

/-! B4.4 (`statements/FiniteOrderFrontier.md`), lane M318: `FiniteOrderFrontier_of` (M316) applied to
the proofs of B4.4a (`FiniteOrderCommonLine`), B4.4b (`IsodynamicZeroPairingJoin`) and B4.4c
(`IsodynamicNonzeroPairingJoin`). -/

public theorem QS.FiniteOrderFrontier.proof : QS.FiniteOrderFrontier :=
  QS.FiniteOrderFrontier_of.proof
    ⟨QS.FiniteOrderCommonLine.proof, QS.IsodynamicZeroPairingJoin.proof,
      QS.IsodynamicNonzeroPairingJoin.proof⟩
