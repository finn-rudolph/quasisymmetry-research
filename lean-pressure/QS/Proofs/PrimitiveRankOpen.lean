module

public import QS.Defs.RankEstimates

/-! Open parts of companion 06 (lane M211): the uniform estimates, the rank-zero data and the
signed label. Each is a named lemma whose whole proof is `sorry`; see `swarm/M211/result.md` for
what each needs and how it is used. -/

public section

namespace QS

namespace PrimitiveRank

/-- The two differential bounds of Q5 §2c on a closed small tube, and the secant bound of the
action mean of λ against 1/F on each small leaf of nonzero speed (S6 Appendix C, eq:squeeze). -/
theorem coreEstimates :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
            HasCoreEstimates U Γ B p s I Φ K Ψ a := sorry

/-- Rank zero (X162 §3, X164 §2): vanishing cubic, the six cubic estimates and identity linear
transverse return. -/
theorem zeroRankData :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
            ∀ σ : ℝ, HasPrimitiveSignature Γ K Ψ 0 σ → HasZeroRankData U Γ B p K Ψ := sorry

/-- Ranks one and two (X162 §3): the signed primitive is a regular increasing label off the core,
with one-sided smooth profiles of A and p. -/
theorem signedLabel :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
            ∀ (d : ℕ) (σ : ℝ), HasPrimitiveSignature Γ K Ψ d σ → d ≠ 0 →
              HasSignedLabel U Γ B p s I K Ψ a Ψ₀ σ := sorry

end PrimitiveRank

end QS
