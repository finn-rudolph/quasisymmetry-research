STATUS 13:48 | now: Lemma G (step) or more chart pieces | since last: join invariant without B4.1c, collar W, slab maxima proved (chart lemma narrowed, SymmetryOfMatch dropped); FlatFrontierRowsDet (null vector, slow factor, E1b Steps 2-4, K5 q) | next: final build, axioms, result.md

# M310 notes (B4.5 `QS.FlatFrontier`)

Plan (Lean, in `lean-pressure/`):
- `QS/Proofs/FlatFrontierReverse.lean`: label reversal s ↦ -s, I ↦ -I, X ↦ X ∘ neg, t₀ ↦ -t₀ (known side above → below).
- `QS/Proofs/FlatFrontierSum.lean`: Σ. Mode bounds (high modes E1∘E2a, fixed modes E2b, zero mode from C.5) and C.1
  give `∃ τ ∈ Ioc 0 d.ε, d.F τ = 0`.
- `QS/Proofs/FlatFrontierReduce.lean`: B4.5.0, `d.F τ = 0` → `Continues`.
- `QS/Proofs/FlatFrontier.lean`: the named open lemmas (collar existence = §1 / choice 1; E1∘E2a; E2b) and the
  assembly.

Log:
- 12:15-13:32: Reverse, Sum (Σ), Reduce (B4.5.0), Collar (normalization (iii), primitive, profile), assembly,
  Rows (layer A, R.6, layer K, K8). Open: `exists_productChart`, `flat_highModes`, `flat_fixedModes`.
- 13:35-13:43: Collar: `IsProductChart` (the chart conditions without `maximum`), `isCompact_slab`,
  `isGreatest_slab` (F = sSup, attained); `join_invariant` (Z = R on S₀ from below by
  `matchesRotationToAllOrders_of_below`, rotation invariance by ZeroJoinTorus `rotatePoint_mem_leaf`);
  `exists_collar` (thickening of S₀ inside V ∩ {R ≠ 0}). The chart lemma now takes W and these facts as
  hypotheses. B4.1c (SymmetryOfMatch) is no longer used by B4.5's chain.
- 13:44-13:47: FlatFrontierRowsDet: Δ, `null_ker`, `L_null`, `slow` (306-term identity), `det_forms`, `vecMul_Mf`,
  `vecMul_Mf_sq`, `det_N2`, `q_eq`, `det_orbitRows` (4×4, by `det_succ_row_zero`), `q_concrete` (K5).
  Module-system note: defs of FlatFrontierRows are not exposed; K5_q lives there.
