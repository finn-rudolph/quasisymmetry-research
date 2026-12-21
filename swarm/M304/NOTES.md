STATUS 12:25 | now: done, result.md written | since last: forbidden scan clean, no AngularRigidity in import closures, final cached build at 745e4b3 passes | next: none (B4 waits only on B4.1a-c, B4.4, B4.5 proofs)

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

## State for a fresh agent

Done; see `result.md`. All Lean work is committed (B4.2 de6ccd4, B4.3 c118064, B4 4ac8225). Nothing is open
in this lane: `VaryingFrontier.proof` waits only on `SymmetryOfMatch.proof` (M303), and
`IsodynamicContinuation.proof` waits on B4.1a–c (M303), B4.4 (M308) and B4.5.
