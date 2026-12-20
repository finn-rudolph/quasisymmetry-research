# Lean proof lane M279 · prototype of X313's shorter definite ending: the evaluator and the regular L test, measured

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:** none frozen. This is the one-day prototype that X313 and its referee recommend before any port. Write
new, non-frozen modules beside the existing proof, change no existing module, and answer with measurements.
- Formalize X313's evaluator (19π) for the regular full-speed $L$ test, including the bridge from 19's rows and the
  pivots, and its integer certificate.
- Measure elaboration and kernel time and peak memory against the modules of 23 and 25 it would replace.
- Say what a full port would need and cost: $H$, $B$, the clock and cubic changes, and the retyping of 25.

**Sources:**
- [X313 result](../X313/result.md), [route](../X313/route.md), [evaluation](../X313/evaluation.md) with
  [projection.py](../X313/projection.py), [certificates](../X313/certificates.md), the draft statements in
  [swarm/X313/statements/](../X313/statements/), and [its review](../X313/REVIEW.md). From the review: "Benchmark
  regular $L$ including the bridge and pivots first"; keep both full-speed tests; the linkage that `reduce` loses.
- [19 PressureRows](../../lean-pressure/statements/PressureRows.md) and its Lean files.
- [The planner's plan](../../rounds/R25/rigidity_formalization/plan.md), §2: why the ending matters for
  `QS.Rigidity` (41 imports 1–40).
- Baselines: [M273's tables](../M273/modules.tsv) and [cost map](../M273/cost_map.md) for 23 and 25.

**Decisions already taken:**
- R25 aims at a conceptually simpler proof and a faster, lighter build. Calculations go in `QS/Data/`, applications
  in `QS/Proofs/` ([aim](../../rounds/R25/aim.md)). `native_decide` stays forbidden.
- Frozen files stay unchanged. The old proof stays until a replacement covers every leaf.
- Lane X315 works on 13 and 20, so leave those alone. No local clean build. Heavy builds and timings go to the
  cluster from the verified cache `run-33707756-0`, as X315 and M273 do; write requests per `rules/LANE.md`.

**Small proofs:** as needed for the prototype.

**Setup:** cores 0-1, memory 3 GB, worktree `~/Code/mhd_wt/M279`, time limit 4 h from the start in
`rounds/R25/LANES.md`; a pause for the cluster does not count.
