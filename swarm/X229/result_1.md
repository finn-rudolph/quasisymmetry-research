# X229 · Statement 21, pole classes and mixtures

**PAUSED at ORCH's request pending cluster checks.** Proof sources at `ea5c99e` on branch `X229`. No new `sorry`. No mathematical gap found and no change proposed to a frozen statement. All local runs have ended.

## Status per theorem

All four names are in `QS.PressurePlace.Orbit` in [ParticularPlacePole](../../lean-pressure/QS/Proofs/ParticularPlacePole.lean).

| Theorem | Status | What remains |
|---|---|---|
| `spin_lift` | Proved and checked. Only `propext`, `Classical.choice`, `Quot.sound`. | Nothing for this proof. Both fractional cases passed in job 33289951 at `aa240cb`. |
| `spin_test` | Proof written. Checked with explicit finite-place and polynomial premises. | `PlaceMixtureJCheck` at `237de8c`. The three Q tests passed separately. The two C,M determinant tests await kernel results. Also inherits `Orbit.finite_data` through the existing `Orbit.zero_slow` and `Orbit.zero_one_sided` in `ParticularPlaceZero`. |
| `half_residual` | Proof written. Checked with three explicit polynomial premises. | `PlaceMixtureHalfCheck` at `b8fffbf`, ORCH job 33302530, for the fast partner and the two linear squares. |
| `finite_mixture` | Proof written. Checked with two explicit polynomial premises. | `PlaceMixtureLineCheck` at `ea5c99e`, ORCH job 33305111, for the two linear squares. |

Each pending polynomial test has a direct `decide +kernel` proof in the source. Its acceptance is still to be verified. No substitute for an unresolved equation is used in the committed proofs.

## Verification and restart

The earlier `lake build QS.Proofs.ParticularPlacePole` and root audit at `f33360d` verified `spin_lift` with the other three proofs still incomplete. On the final proof sources, cached dependencies up to all three calculation modules built successfully, including all eight scalar Bézout contradictions. [Targeted audit output](checks.txt) records 26 new declarations with only standard axioms, and the inherited `sorryAx` on `Orbit.finite_data`. A separate scratch check passed the combined proofs with exactly the calculation results as explicit premises and `FiniteData` explicit in `spin_test`. This is a conditional check. A scratch `#eval` diagnostic could not evaluate the noncomputable definitions. The kernel checks do not use `#eval`.

On `ea5c99e`, `swarm/sw lean-pressure X229 lake build --no-build QS.Proofs.ParticularPlacePole` returned exit 3 listing exactly the three pending modules above. ORCH owns their runs and cache installation. The J and P checks differ from the requested revisions only by required inline heartbeat comments. ORCH permits temporarily using the exact older J and P files with their verified caches, then restoring the committed comments. Leave the final sources commented.

When the three matching caches are available, build and check the affected root with the usual 5 GB allocation. The audit input already exists locally under `lean-pressure/scratch/Audit.lean`. Its essential commands are reproduced below for a fresh worktree.

```sh
swarm/sw lean-pressure X229 lake build QS.Proofs.ParticularPlacePole
swarm/sw lean-pressure X229 lake lean scratch/Audit.lean
```

```lean
import QS.Proofs.ParticularPlacePole
import QS.Proofs.PlaceMixtureJEnd
open QS.PressurePlace
#print axioms Orbit.spin_lift
#print axioms Orbit.spin_test
#print axioms Orbit.half_residual
#print axioms Orbit.finite_mixture
#print axioms LiftJet.Spin.at_end
#print axioms LiftJet.Spin.Pull.final_test
#print axioms Orbit.finite_data
```

The combined package audit stays with ORCH. For orchestrator handoff, follow [the restart instructions](../ORCH/WORKING_MEM.md), reread the rules, both Lean guides and the user's current decisions after compaction.

I ran `swarm/sw sync X229` after named commits. The sandbox prevented the wrapper from writing the Git index lock and automatic approval of the wrapper failed. Direct named Git commits succeeded.

## Proof map

All module suffixes below refer to `lean-pressure/QS/Proofs/PlaceMixture*.lean`. The only changes to `ParticularPlacePole.lean` are imports and the four assigned proof bodies. X220's spin projections and X221's Taylor machinery were supplied by ORCH at `52f3205` and `bb97375`. There is no change to a frozen statement, a witness, another lane's proof or an existing generator.

### J through the two resonances

Write z = 1/k and E for z times differentiation in z. The scale of a fractional variation is an actual field element w. At order λ, work modulo the image of E − λ plus errors of strictly higher order. `Cut`, `Scales` and `Transfer` extend the first projection of X220 to that quotient. This avoids a Puiseux expansion or any assumption of an unramified pole.

`Rank` and `Variation` restrict the first nonintegral error to two cases. At g = −1 and order 3/5, project onto w² at order 6/5. At g = −1/4 and order 3/2, project onto zw at order 5/2, keeping z in the input. Terms strictly between w and the projected order need no coefficients. `CrossFit` gives the actual row evaluations. `CrossElim` rejects both variations, including the second by the two remaining compatibility equations together. Then `Advance`, `Two`, `Polar` and `Lift` give the common principal parts in J1. The local signs have stayed independent.

In J2, `Laws.unique` in `Compare` and `Uniform` compare the second coefficients using both J1 identities. The extra tilt estimate in `Third` suffices to make the quadratic residual bounded. In J3, `Endpoint` keeps the independent terms of the bilinear boundary calculation until using j² = −1. `Derivative` gives regularity of the derivative of the parameter. In `Parity`, a nonzero constant in the slope relation forces the same sign j at every pole. Compactness makes k²x − jn(k² − f/2) constant. Conjugating this identity and adding makes k²x constant, contradicting the pole estimates. This avoids choosing a real place.

`Double`, `Sinusoid`, `SpinM` and `SpinEnd` give a moving pair t,z with z² = t(1−t)+M and the remaining profile equations. In this paragraph z denotes the second sinusoid coordinate. `Pull` and `Samples` specialize the actual rows at every t off the curvature denominator. `Reduce`, `Substitute`, `SubstFit`, `Coeff` and `Sum` clear the reciprocals and compare coefficients. For r = −1 use three Q coefficients and the augmented determinant from C and M. Separate g = −1/2 from the generic speed relation. For r = −2/3 four Q coefficients suffice. `JRows` and `JEnd` use the three checked Bézout contradictions, with the two extra generic guards deduced from the speed relation and g ≠ 0.

### P and K

`FastUse` gives the fast fourth relation after decreasing the weight of the bounded spin. `LineUse` gives three linear equations at the *linear* pole from the original equations through order two. Only the profiles are shared. In `finite_cases` uniqueness compares two limits at the same linear pole. The bounded spin at a half-speed pole remains a further independent variable.

* In P, `BoundSeries` and `BoundUse` supply Riccati, Q, C and M at all Taylor slots through degree ten in 1/k, including the odd slots. `HalfChart`, `Partner`, `HalfLower` and `HalfSchedule` use the fast or linear partner constraints. Keep the two resonant equations at degrees four and six, using M at the corresponding degrees for the free slots. The three fast residuals or four linear residuals give `HalfSeries.fast_end` and `linear_end`.
* In K, `K.select` leaves y = −1/9 or 5/583. `LineLift` and `LineSeries` rule out fractional errors at all orders by the rational indicial test and give a jet through degree eight. `LineChart`, `LineSelect` and `LineLower` reduce the equations. Use M₂ for the profile n I₄, and the size equation for n⁴. Use M₄, M₆, M₈ in both cases. At −1/9 leave the fifth spin coefficient free and retain C₅. At 5/583 the extra common factor is 194965423488 W + 362101695761. Its vanishing would force n⁴ = 0 by the size equation. `KEnd` thus avoids the auxiliary fourth-order Q residual and A₄₂ in the original route.

The reusable `Pivot` and `Sequence` lemmas substitute a linear equation U X = V by multiplying each polynomial by a sufficient power of U. Only the implication from zero to zero is needed, including when U = 0. Primitive normalization cancels checked integer content and powers of n⁴, whose nonvanishing is proved. All monomial encodings, substitutions and Bézout steps are checked in Lean.

## Generated material

The eight files in `lean-pressure/QS/Data/PlaceMixture*` are distinct scalar problems. The generator commands are run at the repository root with `swarm/sw run X229 lean-pressure/gen/place_mixture_end.py` for J, `swarm/sw run X229 lean-pressure/gen/place_mixture_half.py` for P and `swarm/sw run X229 lean-pressure/gen/place_mixture_linear.py` for K. The register rows and SHA-256 values are in [NOTES](NOTES.md) for ORCH. Each generator exports the starting polynomials and the combinations actually used. The direct checks in `JCheck`, `HalfCheck` and `LineCheck` connect those polynomials to the lifts. No assertion from Python is used as a proof.
