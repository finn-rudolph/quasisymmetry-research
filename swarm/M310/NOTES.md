STATUS 14:11 | now: merged origin/swarm (C, J1 proved); rebuilt and rechecked | since last: result.md final; after merge only J2 inherited | next: commit, sync; idle checks until the deadline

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
- 13:50-14:00: FlatFrontierMean (M250's orbit-mean lemmas without ZeroJoinSetting, on a collar W), `exists_subcollar`
  (dψ̄ ≠ 0), `gradient_mean_equivariant`; all passed to `exists_productChart` as hypotheses.
- 14:00-14:05: final cached build of FlatFrontier, FlatFrontierRowsDet, IsodynamicContinuation,
  IsodynamicContinuation_of_witness: pass. Axioms (30 declarations): sorryAx only via the three open lemmas.
  check.forbidden: no hits. AngularRigidity not in the import closure. result.md written.
- 14:07-14:11: INBOX 14:01 (C, J1 merged). Merged origin/swarm (no overlapping files) as 770fc80. Rebuilt the four
  roots (pass, 7,323 jobs). Axioms: FamilyTranslation, TranslationDefect, IsodynamicJoinGeometry,
  FlatFrontierEstimates .proof standard; IsodynamicJoinShear .proof sorry. result.md updated.
