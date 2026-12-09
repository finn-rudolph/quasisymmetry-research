STATUS 14:01 | now: final reread of result.md, then hand back | since last: proved in Lean: constancy on the whole curve (QS.constancy_of_inputs) and the endgame (QS.hF_pos_of_inputs); NOfInputs follows from one explicit top-layer hypothesis (QS.N_of_inputs_of_flowBox); result.md §7 rewritten; check.sh passes | next: hand back

# Notes of M171 (for a fresh agent)

- Start 12:48, limit 18:48 (9 Dec). Worktree `~/Code/mhd_wt/M171`, cores 4-7, `SW_MEM_GB=5` (enough for everything).
- The lane's work is complete; `swarm/M171/result.md` is the report. What exists:
  - Definitions (to be frozen): `lean/QS/Defs/FieldFunctions.lean`, `Frames.lean`, `Profile.lean`, `AxisData.lean`.
  - Statements: `lean/QS/Statements/Level2.lean`, `Bridge.lean`, `QZero.lean`, `NOfInputs.lean`, and the witnesses
    `Level2_witness`, `Bridge_witness`, `Bridge_witness_axis`, `QZero_witness`, `QZero_witness_axis`; English texts
    `lean/statements/Level2.md`, `Bridge.md`, `QZero.md`; 13 rows `draft M171` in `lean/STATEMENTS.md`.
  - Proved: the four witnesses other than `QZero_witness` (it needs a helical field: Bessel functions or
    Cauchy-Kovalevskaya, neither in Mathlib). `sorry`: `Level2`, `Bridge`, `QZero`, `NOfInputs`, `QZero_witness`.
  - Convention check by computation: `swarm/M171/check/convention_check.py`, output `convention_check.txt`
    (run `swarm/sw run M171 swarm/M171/check/convention_check.py`); all cases pass, six negative controls fail as
    they must.
  - Lemmas in `lean/QS/Proofs/` that test the statements, used by no statement: `Level2_example.lean`,
    `Bridge_example.lean` (the example of the witnesses satisfies the conclusions), `Bridge_TStar4.lean`,
    `Constancy_of_inputs.lean`, `Endgame_of_inputs.lean` (the composition from the step where (T*_4) enters to
    the end; `QS.N_of_inputs_of_flowBox` reduces `NOfInputs` to one hypothesis on the top layer, written out in
    the lemma).
- Design decisions (details in `result.md` §§3-4):
  - An arc is a parameter set `I` (in the statements `Set.Ioo a b`) of a curve `σ : ℝ → E3` with `σ' = B ∘ σ` and
    `|B ∘ σ| = 1` on `I` (arclength, oriented by B), with values in the pair's curve.
  - A Bishop frame is a pair `e₁ e₂ : ℝ → E3` quantified with its defining properties (`IsBishopFrameOn`).
  - `Q = ¼(M₁₁ − M₂₂) + (i/4)(M₁₂ + M₂₁)`, `M_jk = ⟨DB(σ s) e_j, e_k⟩`: the `c₂` of `q₂ = ½(Q ζ̄² + Q̄ ζ²)`,
    `ζ = y₁ + i y₂` (M126 Lemma 4.1, M145 §2 dictionary).
  - The profile is `IsProfile B U h w` with `h w : ℝ × ℝ → ℝ`; constants `profileConstants h w : TStar.Constants ℂ`.
  - "R_j(P) = 0" and "P' = D(P)" through a quantified algebra map `φ : ChartRing →ₐ[ℂ] ℂ` with `φ (coord i) = P s i`.
- If something remains to do: prove `hTop` of `QS.N_of_inputs_of_flowBox` (top layer, tomorrow's lanes), and
  `QZero_witness`.
