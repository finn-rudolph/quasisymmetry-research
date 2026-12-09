STATUS 13:08 | now: finished; the final check and the last commit | since last: lemmas on the definitions (trdeg 0 is a point), the fit test (TStar4OfParts proved in swarm/M170/fit/, not in QS/), result.md, lean/check.sh PASS | next: the careful referee; nothing open in this lane

# M170 notes

- Started 12:48 (limit 17:48). Worktree `~/Code/mhd_wt/M170`, branch `M170`. Memory: 5 GB has been enough for every
  build so far (the frozen data `QS.Data.TStar4` and X91's witness rows build in the worktree at 5 GB).
- English texts: `lean/statements/{TCore,TCurve,TConstCurv}.md`. The shared notions (D-stable, moving, transcendence
  degree, constant modulo I, primes and subvarieties) are defined once, in `TCore.md`, Objects in the statement.
- Lean:
  - `QS/Defs/TStarPrimes.lean`: `IsDStable k I`, `Moving k I`, `ConstMod I f`, `trdegMod I`.
  - `QS/Statements/{TCore,TCurve,TConstCurv,TStar4OfParts}.lean`, proofs `sorry` in `QS/Proofs/` of the same names.
  - Witnesses, proved: `QS/Statements/TParts_witness_{stationary,moving}.lean`, proofs in `QS/Proofs/`.
  - `QS/Proofs/TStarPrimes.lean`: lemmas on the definitions (`moving_iff`, `D_mem_of_coord`, `isDStable_J`,
    `J_le_iff_rows`, `trdegMod_eq_trdeg_quotient`), all proved.
  - `QS/Proofs/TStarChartDomain.lean`: `isDomain_chartRing`, `algebraicIndependent_coord`, proved.
- Design:
  - `trdegMod I := Algebra.trdeg ℂ (FractionRing (ChartRing ⧸ I))`. `FractionRing` is defined for every commutative
    ring, so no `IsDomain` is needed inside the statements; primality is a plain hypothesis `I.IsPrime`.
  - `Moving` by the seven generators (as the conclusion of `TStar4`); `moving_iff` proves it equals `∃ f, D f ∉ I`.
  - The rows hypothesis is `J k ≤ I` (as the brief says); `J_le_iff_rows` proves it equals "the four rows are in I"
    for a D-stable I.
- Found: no source for a positive-dimensional set of zeros of D inside the rows at fixed constants in the guard
  (the brief's "curves and surfaces of stationary points exist"); M142 REVIEW says "if present". So no witness that
  "moving" cannot be dropped. It stays a hypothesis, as the source has it.
- Fit test: `swarm/M170/fit/TStar4OfParts.lean` proves `TCore → TCurve → TConstCurv → TStar4` (run:
  `SW_MEM_GB=5 swarm/sw lean M170 lake lean ../swarm/M170/fit/TStar4OfParts.lean`; output `fit/check.txt`). In `QS/`
  the proof stays `sorry` (statement lane); K1 can move it.
- Result: `swarm/M170/result.md`. Check: `swarm/M170/check.txt`.
