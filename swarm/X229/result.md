# X229 · Statement 21, pole classes and mixtures

**All four assigned theorems are proved.** Job `33342476` checked revision
`fbab67f0b09f209febab9626330c4298228cda67` with Lean 4.36.0. Each of the
eight audited declarations uses only `propext`, `Classical.choice` and
`Quot.sound`. No new or inherited proof obligations remain for these roots.
No mathematical gap or proposed change to a frozen statement.

## Results

The four theorems are in `QS.PressurePlace.Orbit` in
[ParticularPlacePole.lean](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean).

| Theorem | Status | Main proof step |
|---|---|---|
| `spin_lift` | Proved | `spin_lift_of_tests` uses `Cross.fifth_zero` and `Cross.half_zero` to obtain common principal parts. |
| `spin_test` | Proved | `Spin.at_end` applies `Spin.Pull.final_test` to the sinusoid. Both determinant checks passed. |
| `half_residual` | Proved | `half_cases` excludes a half-speed pole paired with a fast pole or either linear square. |
| `finite_mixture` | Proved | `finite_cases` excludes both linear squares in the presence of a fast pole. |

The other four roots were `QS.PressurePlace.Orbit.finite_data`,
`QS.PressurePlace.LiftJet.Spin.at_end`,
`QS.PressurePlace.LiftJet.Spin.Pull.final_test` and
`QS.ParticularPlaces.proof`. In particular, the merged finite-place proof
closes the dependency previously recorded for `spin_test`. This final
audit supersedes the conditional checks in [the provisional report](result_1.md).

## Verification and integration

The committed job log is `rounds/R24/cluster_out/X229_det/det_33342476.txt`
on `swarm` at `c56c422`. Lines 13–18 record the revision and successful
build. Lines 10912–10921 record the eight axiom lists and exit status.
I matched the lane copy to the committed log by Git blob ID.

The joint build `33315515` completed the half-speed and linear calculations.
The two remaining C and M determinants exceeded six million heartbeats.
Revision `fbab67f` raised the allowance for those proofs to one billion
and kept the same direct identities. Job `33342476` reused the joint cache
and exited successfully. I confirmed the installed cache with

```sh
SW_CORES=0-1 SW_MEM_GB=5 swarm/sw lean-pressure X229 lake build --no-build \
  QS.Proofs.ParticularPlacePole QS.Proofs.PlaceMixtureJEnd QS.Proofs.ParticularPlaces
```

Lake returned `All targets up-to-date (8085 jobs).` No calculation was
repeated. The pressure tree matches the tested revision. Keep both
`Coeff.fitAt` and its `R = 1` specialization `Coeff.fit` in
[PlaceSpinLiftSpinFit](../../lean-pressure/QS/Proofs/PlaceSpinLiftSpinFit.lean)
as merged at `5c68d40`. Keep the main `rounds/R24/JOBS.md` from `swarm`
at integration. The frozen files, checked sources and registers are
unchanged in this handoff. The package check and comparator remain with ORCH.

## Departures from X151 and reusable lemmas

* **J.** With z = 1/k and E = z d/dz, `Cut` and `Scales` project modulo
  the image of E − λ and terms of order greater than λ. For the first
  fractional error w, project onto w² at order 6/5 or zw at order 5/2.
  `CrossFit` transfers this to the actual equations without assuming an
  unramified pole or expanding every intermediate term. Later, conjugating
  a compactness identity in `Parity` excludes a common sign at all poles.
* **P.** The bounded lift retains the odd Taylor slots. At degrees four
  and six, use M to solve for the free coefficients and retain the
  resonant Riccati and Q equations. The bounded spin and the partner's
  spin stay independent.
* **K.** After the lower profile tests, use M₄, M₆ and M₈ in both cases.
  At y = −1/9 retain C₅ and leave the fifth spin coefficient free.
  At y = 5/583 the extra common factor cannot vanish because the size
  equation would force n⁴ = 0. This avoids the auxiliary Q₄ residual
  and A₄₂. The fast and linear poles share only profile constraints.
* **Substitution.** `Pivot` and `Sequence` propagate zero through U X = V
  by multiplying by the necessary power of U. This also covers U = 0.
  The only subsequent cancellations are checked integer content and
  powers of the nonzero n⁴.

## Generated inputs

I traced each of the eight `QS/Data/PlaceMixture*` files to its own
`reject` application and verified all eight SHA-256 values against
[the pressure register](../../lean-pressure/STATEMENTS.md). Each file
supplies one required Bézout contradiction. The three generators and
their commands are recorded there.

| Files after `PlaceMixture` | Distinct inputs | Direct checks and consumers |
|---|---|---|
| `End0`, `End1`, `End2` | Generic and exceptional r = −1, then r = −2/3 | `JCheck`, `JRows`, `JEnd` |
| `HalfFast`, `HalfLeft`, `HalfRight` | Fast partner and linear partners at −1/9 and 5/583 | `HalfCheck`, `PEnd` |
| `LinearLeft`, `LinearRight` | Higher M tests with and without a free fifth spin | `LineCheck`, `KEnd` |

The calculations use the original rows in Lean. No intermediate jet
tables or divisions for file size or local memory are needed.
