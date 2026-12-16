# X225 proof review · 16 December 2026

**ACCEPTED for all three original half-speed checks. Statement 23 remains open.**
I reviewed `fab1a3b7a39c52b0ad2ee9d2a501570a69df6fac`. The split version at
`54830432b243ebbfb0060cfe10508890216a7c57` is a verified baseline for simplification.
I found no new admission, mathematical GAP or proposed frozen change.

## What Lean checked

I read the committed log with
`git show 372bf0c:rounds/R24/cluster_out/ORCH_targetsX225/targetsX225_33144386.txt`.
It matches the supplied copy byte for byte and has SHA-256
`d471040004f56a36cc54f613b5e531242d968f466bbe5734a2e203625107a7d5`.
Lines 5–20 identify restart 2, driver checkout `6c34fa986`, source `5483043`,
Lean 4.36.0 and successful cached builds of `QS.Proofs.QuarticRigidityHalfSplitOUTULData0`
and `QS.Proofs.QuarticRigidity`. Lines 10977–10981 give the three results below,
the target pass and exit 0. The namespace is `QS.Quartic.Ellipse.Half`.

| Closed theorem | Original test | Reported axioms |
|---|---|---|
| [pu23_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPU23.lean#L5752) | `eqvO` for Pu at (2,3) against `pu23` | `propext`, `Classical.choice`, `Quot.sound` |
| [pv32_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPV32.lean#L5684) | `eqvO` for Pv at (3,2) against `pv32` | `propext`, `Classical.choice`, `Quot.sound` |
| [transferRemainder](../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean#L17) | Empty Laurent reduction of the original ordered transfer sum | `propext` |

I inspected `swarm/ORCH/cluster/{pressure_merged,pressure_targets}.sh` at the
driver checkout. The retry checked the archive commit, compared toolchain, Lake
files and key inputs, copied the earlier cache privately and let Lake validate it.
The X225 case set one Lean thread, checked the manifest, built both targets and
explicitly imported the three proof modules for `#print axioms`. I checked the
printed lists themselves. The earlier failed write in 33138882 and the workstation
memory stop provide no proof evidence. The successful attempt took 4 h 03 min 44 s
with batch MaxRSS 21,725,644 KiB. These are cached job costs.

The pressure tree at `5483043` and `fab1a3b` is `7fa1198328959cf5f6132f0733c4bd7f9a6dbb59`.
The manifest is identical. I verified the working hashes in [generated.txt](generated.txt)
and [verification.txt](verification.txt#L71), and the frozen 23 and witness hashes
against the register. Relative to launch `1ace35f`, the only other pressure changes
besides the three endpoints are 74 new HalfSplit modules and their Python generator.
Removing each new private import and restoring the single old `sorry` **in memory**
gave byte-identical files to X209 at `ef3a260`, including all three propositions,
literal tables, representations and consumers. No test imports the changed proofs.

## Why the decomposition suffices

* [HalfSplit](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplit.lean) checks
  presence and exact ordered code and signed coefficient equality at every occurrence
  of a selected key. Patching keeps the scale, other rows and order. The packed
  integers are proposals. Their decoding is checked against the computation.
  [block_eq](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitFold.lean#L25)
  folds consecutive ranges onto the actual normalized suffix, preserving all keys.
  [The guard lemmas](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitGuards.lean)
  preserve the original product and derivative tests through per-row bitwise OR,
  even for products discarded by truncation.
* I traced `long5rOp`, the corrected normal, degree-four minors and Jacobian,
  binormal correction and wind back to [HalfDirect](../../lean-pressure/QS/Proofs/QuarticRigidityHalfDirect.lean).
  Both pressure entries use `fifth 2` ($n=2\omega$) and the full `rawBf5` before the free quintic.
  The generated proofs apply [lift_of_summary](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitScale.lean#L338)
  after checking divisibility of scales and coefficients by 2³² for `bf.L`, `windN`
  and `windL`. The N, L and T product lifts are 2³², 2⁶⁴ and 1. The checked LCM and
  multiplier identities through addition and density subtraction give a final
  lift of 2⁵⁴. [Nonzero scaling](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitScale.lean#L286)
  preserves zero cancellations, reciprocal reduction and the nonzero-scale test.
  Thus [outU_compare](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitOUTU.lean#L1575)
  and [outV_compare](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitOUTV.lean#L1580)
  give equality of Booleans for **any** target. Each endpoint finishes with
  `decide +kernel` against its old table at scale 2,764,800.
* [residue_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitTransfer.lean#L20)
  uses exactly `face * quotC52 + (48 * recode RawHalf.pC52 − k²⁰ * jetC52)`.
  The quotient accounts for the conic $k^2+k^{-2}+z^2-2A=0$, leaving only
  the two reciprocal pairs for `redP`. Recoding breaks sorted order.
  The actual merge has 12,618 terms versus 9,144
  after sparse collection. Each of the five consecutive blocks reduces to empty.
  Since `redP` inserts from the right, an empty suffix leaves the prefix with
  precisely its initial accumulator. `empty_split` covers the entire tail without a
  sorting hypothesis. `transferC52` still requires [valid recoding and both carry checks](../../lean-pressure/QS/Proofs/QuarticRigidityHalfQuotC52.lean#L3394).

For the forced application put $d'=d.\mathrm{without}\ 4$. The curl is
$3((P_v)_{32}-(P_u)_{23})=6C_{52}(d')=24b_{44}(d)$ by
[curl_eq](../../lean-pressure/QS/Proofs/QuarticRigidityColumns.lean#L26) and
[Forcing.c52](../../lean-pressure/QS/Proofs/QuarticRigidityTransport.lean#L43).
The jet scale gives $17280\cdot6=48\cdot2160$.
[Half.last](../../lean-pressure/QS/Proofs/QuarticRigidityHalfLast.lean#L19)
uses both representations, the jet and transfer in `c5` with $i=j=2,L=8$.
The condition $j\ge2$ permits [before5_eq](../../lean-pressure/QS/Proofs/QuarticRigidityQuintic.lean#L22).
Under `ConicInput` at half speed this supplies the full $2160K^{10}C_{52}$ formula
with $K=k^2$ for [exclude_conic](../../lean-pressure/QS/Proofs/QuarticRigidityMoving.lean#L85).
No projection hypothesis enters.

## Replay and preservation

I ran these lightweight checks from the reviewed checkout on cores 6–7.

```sh
bash swarm/X225/replay_split.sh X225                        # 11.0 s
swarm/sw run X225 swarm/X209/review/verify_half.py          # 7.0 s
swarm/sw run X225 lean-pressure/gen/quartic_verify_half.py  # 7.5 s
swarm/sw run X225 swarm/X225/cuts.py                        # 0.4 s
```

The fresh scratch replay matched all 69 files (79,065,340 bytes) and the emitted
manifest. Both arithmetic replays had zero residuals. As an additional check I
decoded the two final packed rows independently of the generator and compared
them with the unscaled calculation using X209's referee arithmetic. All 32,755
and 32,903 codes and coefficients matched after restoring 2⁵⁴, before reciprocal
reduction. I also checked the jet against the signed curl and replayed the ordered
merge with the recoded list left in place. The five lengths 1,533, 1,885, 2,318,
4,338 and 2,544 each gave zero remainder.

**Keep the full pin.** [replay_split.sh](replay_split.sh) extracts the inputs
and scripts from `5483043` into fresh scratch and regenerates only the 69 emitted modules.
Keep the five handwritten Split files and three proof applications with them.
I confirmed the [older producer](../../lean-pressure/gen/quartic_last.py#L148)
would restore both admissions with `0 --endpoints`. Exactly those two of X209's
322 hashes differ at this pin. Mode `2` writes different statements at the same paths.
Run either historical mode only in an isolated copy, including the generator scripts.
[reproduce.sh](reproduce.sh) ends in that candidate state in scratch. I did not
rerun either old producer or copy back its outputs. X254 owns that repair.
For a replacement compare all three original types, guards and axiom lists,
then check the parent on the combined revision.

## What remains open

[23](../../lean-pressure/QS/Proofs/QuarticRigidity.lean#L36) applies
`QuarticRigidity_of` to [22](../../lean-pressure/QS/Proofs/ParticularConics.lean#L96)
and `PressureRows.proof.2`. I repeated the [cached axiom query](verification.txt#L31)
with `swarm/sw lean-pressure X225 lake lean scratch/X225Inherited.lean` (8.9 s).
The proof of 19 uses only standard axioms. The proofs of 20, 21 and 22 each
report `sorryAx`.

In a second probe via `swarm/sw lean-pressure X225 lake env lean --stdin` (3.8 s),
I checked that `ParticularConics.of_dependencies` uses only standard axioms.
With `import all` for the non-witness Particular proof modules I followed
`ConstantInfo.getUsedConstantsAsSet` from `QS.ParticularConics.proof` through
cached project declarations and recorded direct uses of `sorryAx`.
All [17 warning sites](verification.txt#L51) are reachable through 22 at this pin.

* 20, `QS.ParticularAlg` — `signed_limits`, `fast_branch`, `fast_early`, `fast_pair`.
* 21, `QS.PressurePlace.Orbit` — `zero_slow`, `zero_one_sided`, `n_projection`,
  `spin_fine`, `fast_coeff`, `tilt_both`, `linear_coeff`, `double_test`, `linear_test`,
  `spin_lift`, `spin_test`, `half_residual`, `finite_mixture`.

The separate [witness](../../lean-pressure/QS/Proofs/QuarticRigidity_witness.lean#L5)
still has its pre-existing admission. Job 33144386 did not print the parent axiom
closure. I did no local heavy build, package audit or comparator. ORCH owns the
combined check. The following evidence applies only to the three listed roots.

```text
Lean: QS.Quartic.Ellipse.Half.pu23_check, commit 54830432b243ebbfb0060cfe10508890216a7c57, check passed
Lean: QS.Quartic.Ellipse.Half.pv32_check, commit 54830432b243ebbfb0060cfe10508890216a7c57, check passed
Lean: QS.Quartic.Ellipse.Half.transferRemainder, commit 54830432b243ebbfb0060cfe10508890216a7c57, check passed
```
