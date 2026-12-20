STATUS 13:32 | now: E1b algebra (Steps 2-4) or Lemma G in FlatFrontierRows | since last: R.6 (F1, F2, L_d, L_u, c_s, null), layer K (concrete Frame, K1-K8) proved; result.md drafted | next: more rows algebra, final build, result.md

# M310 notes (B4.5 `QS.FlatFrontier`)

Plan (Lean, in `lean-pressure/`):
- `QS/Proofs/FlatFrontierReverse.lean`: label reversal s ↦ -s, I ↦ -I, X ↦ X ∘ neg, t₀ ↦ -t₀ (known side above → below).
- `QS/Proofs/FlatFrontierSum.lean`: Σ. Mode bounds (high modes E1∘E2a, fixed modes E2b, zero mode from C.5) and C.1
  give `∃ τ ∈ Ioc 0 d.ε, d.F τ = 0`.
- `QS/Proofs/FlatFrontierReduce.lean`: B4.5.0, `d.F τ = 0` → `Continues`.
- `QS/Proofs/FlatFrontier.lean`: the named open lemmas (collar existence = §1 / choice 1; E1∘E2a; E2b) and the
  assembly.
