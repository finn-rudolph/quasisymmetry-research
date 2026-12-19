# X261 · Statement 13 · PAUSED for cached Lean checks

[TransverseKernelRigidity](../../lean-pressure/statements/TransverseKernelRigidity.md)
has the same target and five inherited open steps. This lane changes the
presentation and verification of its calculations. No GAP found, no new
`sorry`, no proposed change to frozen statements. The replacement tree still
needs the cluster results before integration.

## Verification and restart

* Direct trial at `2e3e3c460bf64946da04a22e27e5ca90ca0a64dc`, job
  `33301253`, checks `QS.Data.TransverseInvN` including the whole fourth
  row. The [request](cluster/README.md#direct) specifies both axiom queries.
  Locally the scratch [mixed pilot](pilot.py) on the original layers passed
  with just the three standard axioms. The direct low and degree-three
  modules built. The local attempt at `TransverseInvCorrections` reached the
  5 GB memory limit in `TransverseInvMid` after 1,418 s (exit 137, cgroup
  OOM). Automatic approval failed for an early stop by PID. The local run
  has ended. It yielded no Lean error about the identities. No split for that cap.
  Both interface tests passed locally. `Flow.val_R20`, `On.rep_R30` and
  `On.rep_R32` reported only the three standard axioms.
* Full migration pin `47b25b0aa6fc3284fccbee391d707a5358a69bf7` retains the
  fourteen core modules byte for byte. ORCH has the [target request](cluster/README.md#targets),
  archive and [driver](cluster/targets.sh) ready after direct succeeds.
  Check `TransverseEndFastGlobal`, `TransverseEndForceElimination`,
  `TransverseInvTests`, `TransverseKernelRigidity`, `RankOneInterfaces`,
  `RankSliceInterfaces`, and `OneCircleWitness`. The script checks
  `Path.zero_bounds`, `bounded_decay`, `fast_test`, `linear_test`, `lift_test`,
  `polar_rows` and the top proof, including the exact five names via
  the repository checker's traversal restricted to this root.
* Preserve the old sources while testing. The originals are at `995d776`.
  The worktree still contains 290 unchanged superseded modules outside the
  target graph. **After the replacements pass**, run the following in X261.
  The first command checks their bytes and writes the explicit path list.
  Commit the removals and sync. The combined check belongs to ORCH.

```sh
swarm/sw run X261 swarm/X261/verify.py --obsolete
git rm --pathspec-from-file=swarm/X261/scratch/obsolete
swarm/sw run X261 lean-pressure/gen/transverse.py --check
swarm/sw run X261 swarm/X261/verify.py
```

## Internal comparisons

The [verification record](checks.txt) gives the commands and digests.
The [migration check](compare.py) re-ran all three historical writers
against the archived tree, matching 141, 21 and 142 outputs respectively.
Ten comparisons matched over the exact rational polynomial rings. They
cover the triangular solves and unit cofactors, corrected rows and
derivatives, pole jets, signed and ordinary weights, all three slow
substitutions, bounded slice cutoffs and fast projections. The twenty
fast-point coefficients and solved values match. The script also checked
3,075 common endpoint signatures, including the guards. The 147 removed
endpoint bounds on numbered pieces correspond to bounds on whole tails.
The [static check](verify.py) checked imports, namespaces, links, register
rows and the forbidden list for 162 affected files. No generated Data
module reaches an unfinished proof. These tests leave the Lean kernel
checks of the new large modules pending.

## Calculation changes

The [index](../../lean-pressure/CALCULATIONS.md#13-transverse-kernel) and
[generator notes](../../lean-pressure/gen/transverse/README.md) connect the
checks to their arguments. The [driver](../../lean-pressure/gen/transverse.py)
writes 93 Data modules and 23 small Proofs modules. ORCH registered all
[draft hashes](REGISTER.md) in `52ede33`. The disk, chart and differential
inputs are in the package. Generation from an isolated copy needs no old
modules, private files, caches or Git.

* X204. Compute from the centered gauge V disk and small differential
  multipliers. Give one cofactor of $Kr-1$ per solve. Retain the full
  $R_{43}$, $H_{40}$, and the original $R_{40},R_{42}$ for the bounded
  case. Check $Q,DQ,D^2Q,D^3Q,C,DC,M,DM,N$ directly. Remove constant
  blocks, profile grades, chunks, the fifth-jet partitions and unused
  derivatives. Keep [`Flow.correct`](../../lean-pressure/QS/Proofs/TransverseInvCorrect.lean)
  and the system in Proofs.
* X226. Build the fast coefficients by triangular inversion of the shifted
  derivative on polynomials. Keep the resonant coefficient free. Separate
  the solved values, signed forms, chart matrices and monomial checks
  from `Sample.laws`, `Rows.moments`, the conic argument and the hypotheses.
  Signed jet pairings still matter because the leading terms cancel.
* X227. Remove the file-size guard and all reads of Lean text. Check the
  ordinary decompositions once and reuse them for both signed changes.
  The slow and fast substitutions now use whole rows. Bound each full
  discarded tail. Preserve backward cutoffs and forward bounds in the
  bounded projection, and retain two losses before fast differentiation.
  The large slice modules follow the disk degrees. The leading forms
  require a bound per weight since the valuation varies.
* Small generated helpers kept with their applications include
  `InvShape` (pivots and representation), `InvFlow`, `InvParams`, the
  `AlgJets` input and three variation polynomials, `AlgNormal` (four
  differentiated normal equations) and `EndThirdAlg`. The layer
  applications, second speed bound and final residue implication are
  short Proofs modules. The X256 path boundary is unchanged. The only
  adjustment to its polar identities unfolds `Jet.C` and `Jet.M` directly.

## Inherited obligations

The only reachable source files with open steps remain
[`TransverseAlgFamilies`](../../lean-pressure/QS/Proofs/TransverseAlgFamilies.lean)
and [`TransverseInvPath`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
The outstanding work in the norm-algebraicity argument is unchanged.

* `Fast.Projective.curves` needs the classification of principal curves.
* `Path.no_other` needs exclusion of the smaller directions in the $p$ chart.
* `Path.iso_limit` needs the isotropic limit when $p$ dominates.
* `Path.fast_center` needs the invariant section and passage to the fast point.
* `Path.fast_grading` needs a positively graded branch retaining an angular coordinate.
