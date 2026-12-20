module

public import QS.Statements.IsodynamicZeroPairingJoin_witness
import QS.Proofs.IsodynamicJoinInputs_witness

namespace QS

public theorem IsodynamicZeroPairingJoin_witness.proof : IsodynamicZeroPairingJoin_witness := by
  obtain ⟨d, _, h, _⟩ := IsoJoin.circularVacuum 0 (Or.inl rfl)
  exact ⟨d, h, h.interval, h.valid.mem⟩

end QS
