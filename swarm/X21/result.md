# X21 final result — independent second audit of round 4

**Status: finished, 15 November 2026.** The lane's audit question is answered.
All computations have exited. No nonsymmetric field was sought or claimed by
this referee lane.

## Established

1. **ACCEPTED — written proof audit.** X15 and X18 regular near-symmetry
   rigidity, X17 Gaussian division rigidity, X19 resonance rigidity and
   directional blow-up, X20 pressure exceptions and transverse quadratic
   obstructions, and X16 Theorems5/9 survive independent detailed review
   with their source hypotheses. No substantive error was found in these
   theorem proofs. The previously outlined dimensions, analytic extensions,
   exact/exhaustive N families, persistent D families, and formal ideal
   membership steps are rederived in the companion audits.

2. **Exact finite-field certificates plus proved characteristic-zero upper
   bounds.** Own Cartesian equation assembly at NEW p40009 reproduces
   X15 `553/736/954` at all three regular seeds; X18 `673/901/1174` at all
   four regular seeds; X17 Gaussian `735/749/750`. At NEW split p40031,
   X19 resonance gives `953/973/974`, with `11k²=1`. Explicit nonzero minors
   and complete seed/mode checks are saved. These are exact arithmetic,
   not numerical ranks. The audited geometry makes these key ranks exact
   over Q or Q(sqrt(11)).

3. **Additional independent exact checks.** Both X20 pressure exceptions
   give stage9 rank672 and stage10 `900/916/917` at p40009; mixed Hessians
   come from exact polynomial interpolation of the new assembly. Original
   k=1 rotational stage11 gives `951/974/980` (J / union mixed / six pure),
   stacked quotient rank20 and directional increments20/19/19/18. The
   augmented rational upper bounds here retain their reviewed original
   exact-Q elimination inputs; modular vanishing was not used as an upper
   bound. X20's invariant 20x20 prolongation was independently rebuilt over
   Q(h), rank19 and full factorized minor verified. X19's 25 polynomial
   minors were independently recomputed over Q; a NEW p100019 Hilbert
   bound plus exact-Q reductions reproduces the real-direction certificate.
   X15's tail polynomial data were checked with own sparse rational
   arithmetic, including obstruction `-20160*t` and symmetry coefficient-9.

4. **ERROR/GAP — report wording only, fixable by restoring hypotheses.**
   `audit.md` Section5 gives precise locations, counterexamples, and fixes:
   “every first variation” must be “every nonzero transverse first
   variation”; unqualified homothety nonsymmetry is false (the accepted
   degree-zero rotational seed is a counterexample); X19 leaves three
   finite-stage directions and reduces them to two only for the stated
   spatially analytic parameter families. These are not errors in the
   source proofs. X18's symmetry must remain `K=u/a(p)`, not literal
   Killing u. No report file was edited.

## Files and reproduction

- `audit.md`: final statement-by-statement verdicts, new-prime results,
  characteristic-zero justification, and report corrections.
- `vacuum_proofs_audit.md`, `mhs_proofs_audit.md`,
  `rotation_proofs_audit.md`: detailed independent derivations.
- `independent_ranks.py`: new vacuum/MHS Cartesian assembly, seed-only
  reuse, polynomial clearing and exact first derivatives/Hessians.
- `auxiliary_checks.py`: independent original rotational quotient ranks
  and exact row-value interpolation check of the derivative.
- `tail_data_audit.py`, `mhs_invariant_recheck.py`,
  `rotation_pencil_check.py`, `rotation_pencil_verify.sing`: ancillary
  exact audits.
- `runs/primary_ranks.json`, `runs/extended_ranks.json`,
  `runs/resonance_ranks.json`, `runs/original_rotation_ranks.json` and
  accompanying `.txt` files: all large certificates and progress logs.
- `validate_outputs.py`, `runs/final_inventory.json`: final inventory
  verification (27 principal stage/seed cases, 21 regular cases, 37
  principal nonzero minors, additional original-rotation checks).

Run Python only through `swarm/sw run X21`. For example:

```sh
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X21 swarm/X21/independent_ranks.py --prime 40009 --cases vacuum:10:gaussian --out reproduce_gaussian
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X21 swarm/X21/independent_ranks.py --prime 40031 --cases vacuum:11:resonance --out reproduce_resonance
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X21 swarm/X21/auxiliary_checks.py
```

For a long rerun redirect stdout/stderr to a fresh file inside X21/runs and
poll it until completion, as required by the protocol. Other seed/stage
cases are explicit in the CLI and saved JSON records. The initial resonance
attempt at p40009 rejected a nonsplit prime before rank assembly; that
prime-selection failure is retained in `primary_ranks.txt` and resolved
by the completed p40031 run.

## What remains open / handoff

No audit task remains necessary for the mission's requested key proofs and
ranks. The 31 older translation-family instances and eight older deformed
pressure instances were reviewed as finite exact-certificate inputs, not
individually rerun; this boundary is explicit rather than hidden.

The overall nonsymmetric-germ/toroidal-equilibrium question is not settled
by this audit. Uncovered exceptional profiles and data away from the
certified neighborhoods remain outside the accepted theorems. X22 announced
new higher-contact results during this audit; those are outside the X15–X20
snapshot and require their own referee review. The orchestrator should
apply Section5's wording corrections when merging this audit.

**Stop condition met: lane answered, all evidence saved, all runs ended.**
