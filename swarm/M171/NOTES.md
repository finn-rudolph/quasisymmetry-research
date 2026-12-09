STATUS 13:26 | now: the profile of the witness field in Lean (inverse function theorem on (s, z) -> (F, G)), toward Bridge_witness and Level2_witness; stop by 17:00 | since last: result.md drafted (all sections, proof sketch of NOfInputs); Bridge_witness_axis, QZero_witness_axis, chart point lemmas proved | next: reread of the statements with the sources hidden; final result.md

# Notes of M171 (for a fresh agent)

- Start 12:48, limit 18:48 (9 Dec). Worktree `~/Code/mhd_wt/M171`, cores 4-7, `SW_MEM_GB=5`.
- Design decisions so far (details will be in `result.md`):
  - An arc is a parameter set `I` (in the statements `Set.Ioo a b`) of a curve `σ : ℝ → E3` with `σ' = B ∘ σ` and
    `|B ∘ σ| = 1` on `I` (arclength, oriented by B), with values in the pair's curve.
  - A Bishop frame is a pair `e₁ e₂ : ℝ → E3` quantified with its defining properties (`IsBishopFrameOn`).
  - `Q = ¼(M₁₁ − M₂₂) + (i/4)(M₁₂ + M₂₁)`, `M_jk = ⟨DB(σ s) e_j, e_k⟩`: the `c₂` of `q₂ = ½(Q ζ̄² + Q̄ ζ²)`,
    `ζ = y₁ + i y₂` (M126 Lemma 4.1, M145 §2 dictionary).
  - The profile is `IsProfile B U h w` with `h w : ℝ × ℝ → ℝ`; constants `profileConstants h w : TStar.Constants ℂ`.
  - "R_j(P) = 0" and "P' = D(P)" through a quantified algebra map `φ : ChartRing →ₐ[ℂ] ℂ` with `φ (coord i) = P s i`.
