module

public import QS.Statements.Level2_witness
import QS.Proofs.Bridge_witness

/-! `QS.Level2_witness` from `QS.Bridge_witness`: the hypotheses of the bridge contain those of Level 2. -/

public theorem QS.Level2_witness.proof : QS.Level2_witness := by
  obtain ⟨γ, L, N, B, u, σ, a, b, e₁, e₂, U, h, w, h1, h2, h3, h4, h5, h6, h7, -⟩ := QS.Bridge_witness.proof
  exact ⟨γ, L, N, B, u, σ, a, b, e₁, e₂, U, h, w, h1, h2, h3, h4, h5, h6, h7⟩
