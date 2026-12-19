# X304 · Prepared charts at 1188c4f

PAUSED pending ORCH job 33408596 for the corrected companion 20 check. All local runs finished. No mathematical GAP or frozen change is indicated. Both theorem statements match the X293 inputs at cbf4ace. No named admissions were added. The [first report](result_1.md) details the common proof and the normalizations.

## Target status

- **13 proved.** The cached build of [TransverseLargeTiltRows](../../lean-pressure/QS/Proofs/TransverseLargeTiltRows.lean) passed again after the fix. Its root `QS.RankTransverse.V.Path.largeTiltReady`, its `TiltRows.verified` and the shared `QS.LargeTilt.Rows.Data.prepared` each print just `propext`, `Classical.choice`, `Quot.sound`. This includes the vanishing-profile laws with coefficients `I², j, 0`. The `[CharZero LField]` binder from the Path interface gives a linter warning.
- **20 pending kernel verification.** The [application](../../lean-pressure/QS/Proofs/AlgLargeTiltRows.lean) of `QS.ParticularAlg.Fast.Branch.largeTiltReady` compiled again in scratch with exactly `TiltRows.input.test = true` as a hypothesis. The conditional result prints the same three axioms. The outstanding verification is [TiltRows.verified](../../lean-pressure/QS/Proofs/AlgLargeTiltRowsCheck.lean), a single direct kernel test. Job 33408596 at 1188c4f builds this and the unconditional root. The scratch check does not discharge the hypothesis.

## Diagnosis of 33405668

At the original check pin, scratch Lean accepted the profile check and both radial and spin comparisons separately by kernel reduction. Pressure failed. The four modes in slots 19–22 vanish by particularity through order two. Substituting `const 0` produced singleton monomials with coefficient zero. `Cert.shiftP` retains them and `Cert.addP` drops a zero sum only when equal codes meet. The support predicate examines every stored exponent vector, regardless of coefficient.

[diagnose.py](diagnose.py) reconstructs the corrected Cartesian rows from the Lean integer coefficients over ℚ and reproduces the effect of this representation. It finds **14 unsupported zero terms**, all in pressure. Their monomials have the common factor `y/n` times one of

```text
u v, v y, u v y, v b20 y, v b02 y, v pp y, u v a y,
v a², u b, u² b, v² b y, u a b, v b², u s.
```

[clearSlots](../../lean-pressure/QS/Lib/LargeTiltRowsCheck.lean) now substitutes `raw []` in the four positions. [Match.clear](../../lean-pressure/QS/Lib/LargeTiltRowsEvaluate.lean) proves its value from the same mode hypotheses. This removes the zero terms before support checking. The diagnostic asserts equality of all nonzero coefficients and checks support of the remaining 25 radial, 175 spin and 998 pressure terms. The profile, input polynomials, guard reductions, support requirements and applications are unchanged.

## Comparison with X153 H

Run `swarm/sw run X304 swarm/X304/diagnose.py` from the root. The complete scaled rows for the two accelerations and pressure agree with `8 F[a]`, `32 F[s]`, `16 Q` in [Horizon.extend](../X153/horizon.py) modulo `c² = ℓ y (u²+v²)` after the unit cancellations. Its `combo` agrees with `h16/16`, and the pole multiplier is `Π/n`. I also reran X293's frame comparison from cbf4ace against the actual frame. It gave zero differences for all 8, 26 and 101 terms. These computations are internal diagnostics. No generated table enters the proof.

The shared argument uses `Flow.prepared` for coordinate rates and `Ambient.prepared` to recover the pole from its coefficient −12 and restrict the derivation. It never divides by a profile. Including `d y (4 t + 12 k)` in the general pressure correction lets a single support lemma handle all d. The term drops out of `Laws.zero`.

## Resume

After ORCH supplies the matching cache, run both targeted commands. The scratch file imports the two roots and prints their axiom dependencies, the two checks and the shared theorem. The main JOBS register and package audit remain with ORCH.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake build QS.Proofs.AlgLargeTiltRows QS.Proofs.TransverseLargeTiltRows
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X304 lake lean scratch/X304.lean
```

The sync wrapper sees a read-only Git index. I committed the named paths directly before sync.
