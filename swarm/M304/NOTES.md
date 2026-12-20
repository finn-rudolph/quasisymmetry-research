STATUS 12:10 | now: review of my own proofs, result.md | since last: B4.2 proved (std axioms); B4.3 implication varyingFrontier_of proved (std axioms), .proof inherits sorry only from B4.1c; B4 := B4.2 applied, builds | next: tidy, check.sh forbidden-construct scan, result.md

# M304 notes (B4.2 assembly, B4.3 varying frontier)

## Plan (my route)

- Helper module `QS/Proofs/FrontierBand.lean` (imports definitions and cheap helpers only):
  restriction of a regular band, quasisymmetry, joint families to `{x ∈ V | s x ∈ E}`;
  leafwise rotation symmetry `LeafSym`, with `IsRotationSymmetry V_E ∅ B s E o e ↔ ∀ t ∈ E, LeafSym t`.
- B4.3 `varyingFrontier_of (01) (02) (35) (B4.1c) : VaryingFrontier`, as in M280 proofs/B4.3, with a
  core lemma that takes any band sub-interval `D` of the varying interval `E₀` as the known side
  (handles both alternatives of `known` without label reversal).
- B4.2: real induction (`propagate_interval`) on the leafwise symmetry in place of the supremum
  argument; the union step becomes trivial with `LeafSym`.
- B4 := B4.2.proof applied to the seven companions' `.proof`.
