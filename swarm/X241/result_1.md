# X241 · Logarithmic balances for statement 25

**One of three assigned lemmas is proved. Two are reduced to nine named disk coefficient lemmas.** No mathematical GAP found. No change to a frozen statement is proposed. Statement 25 remains open.

The checked pressure revision is `bff4d6b41b6e7dd86fd264829b4c44f36c1b7e03`. Names below are relative to `QS.ClockCurve.Curve`. The [three original signatures](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean#L67) and their callers are unchanged.

## Results by statement

| Target | Status | What the proof supplies |
|---|---|---|
| `EndPlace.three_fifths` | **Proved** | The putative first term of order 3/5 with nonzero spin variation forces `(224 : ℂ) = 0` at order 6/5, including the oscillator contributions. The profile hypothesis `hc` is unused. |
| `EndPlace.bounded_parameters` | Proved except for A, B and C1–C4 below | `EndPlace.stationary_parameters` gives x → −in and the half-speed or unit-speed alternative with its profile and support. It obtains the signed tilt alternatives from the pole alone, so `hs` is unused. |
| `EndPlace.divergent_rates` | Proved except for A and D1–D3 below | `EndPlace.divergent_table` gives the slow profile, or equal orders of curvature and clock with x → −in and nonzero limiting ratio of spin to curvature. |

### Named dependencies

These are **new** whole-body `sorry` lemmas. A is shared. The nine statements are in [StationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L55), [Bounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean#L68) and [Divergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean#L30). The table uses the namespace `Rates`, h = 1/k² for bounded spin and H = 1/k for divergent spin. All applications are in place. The [certificate handoff](certificates.md) gives inputs, sign conventions, source calculations, guards and first tests.

| ID | Lemma | Why it remains open |
|---|---|---|
| A | `third_projection_raw` | Need the lower-weight cancellation in the adjusted C₄₂ − 3is C₄₃ for the third harmonics at signed speeds ±1/4 and −3/4. The packed N row gives only one linear relation. |
| B | `Stationary.negative_half_raw` | Need the C₄₂ coefficient giving 7a = 36 at signed speed −1/2. The checked reverse combination gives 37a = 36. |
| C1 | `Stationary.half_four_raw` | Need vanishing of the rest of the scaled C₅₄ at order h to isolate the index-four cosine at half speed. |
| C2 | `Stationary.half_two_raw` | Need the degree-five Q pivot and C₅₂ remainder at order h³ to force the nonzero index-two amplitude at half speed. |
| C3 | `Stationary.three_quarters_raw` | Need the part of 2 C₅₂ − 3i C₅₃ at order h³ after elimination, giving 5n³/96 = 0. |
| C4 | `Stationary.full_four_raw` | Need the order h³ Q₅ pivot with the possible second harmonic at unit speed to force the index-four amplitude to zero. |
| D1 | `Fast.third_raw` | Need the H³ term of H⁶ C₄₂ at speed 3/4 with the matching third harmonic and t² = −11/8. |
| D2 | `Fast.second_integer` | Need the H³ term of H⁶ C₄₂ at speed 2/3 with the matching second harmonic, t² = −1/6 and a resonant third Riccati equation. |
| D3 | `Fast.seven_raw` | Need the H³ term of H⁶ C₄₂ at speed 7/16 with t² = 1/32 after the lower pivots. |

The ten raw equations are available through `Curve.rows`. The current checked polynomial identifications supply Q₂, C₃₂, Q₃ and C₄₃. Translating the additional rows and certifying the indicated coefficient eliminations is the remaining work. Per ORCH the new large calculations are separated for certificate lanes. Passing the six existing N reductions does not discharge these obligations.

**Inherited work.** There is no inherited open lemma used in place of these nine tests. None of the three proofs uses the six other open ordinary-place lemmas in the local file, beginning with `finite_zero`. The other X211 targets, the witness, existing generators and frozen modules were left intact.

## Changes from the source and reusable estimates

* **Fractional lift.** [Projection](../../lean-pressure/QS/Lib/ClockEndBalanceProjection.lean) chooses a linear functional normalized on a scale and killing higher orders and the image of D minus its logarithmic rate on the curve field. At the square of the 3/5 scale, products of first variations are determined by residues. This avoids excluding all intervening powers individually. The 1/k term has a different rate and its corrections start too late. [FifthCode](../../lean-pressure/QS/Lib/ClockEndBalanceFifthCode.lean#L64) and [FifthRows](../../lean-pressure/QS/Lib/ClockEndBalanceFifthRows.lean#L78) check Q, C and M with the forced inputs. With first variations −6inH and 5tH and second variations −inV and tU, the fixed-clock equations give 2U − 5V = 375H² and 4U = −705H². The change of first scale e to e − 6He² accounts for the difference from 255 and −585 in [X151](../X151/spin.md#local-restrictions). The scaled M obstruction is −2688n²H², with −2688 = −12 × 224.
* **Growth and orientation.** `EndPlace.Y_over_K`, `signed_pole` and `Y_over_k` give a small Y/K, the two possible tilts and a regular Y/k at every curvature pole above the clock pole. The comparison uses the growing clock on both orientations. `AtValue` and `EndPlace.matched_value` transfer a normalized pair's residue to its actual support.
* **Cancellations.** The scaled N − 12ins M eliminates the cubic profile after separating the polarization errors. For negative tilt this removes the stationary negative unit case and bypasses Q₄ at negative half speed. In the divergent negative unit case both early amplitudes cancel even if present. `Rates.Coupled.Data.opposite` gives the contradiction without a separate integer expansion. Parity and the frequency equation exclude intermediate spin at speed 3/4. The surviving slow case at speed 2/3 and t² = −1 includes absence of both third modes.
* **Precision.** `Calm.Data.precision`, `Rates.Indicial.Branch.precision` and `Rates.Indicial.Matched.precision` supply the axial bounds. `IntegerJet` weights the coefficient projection by P = Dk/k, so D/P acts by −mj on the jth coefficient in k⁻ᵐ. The product, derivative and Riccati rules allow intervening fractional errors strictly above half the requested order.

## Verification and handoff

The [targeted checks](verification.txt) are internal Lean checks. Cluster job **33272051** built `QS.Proofs.ClockCurveExclusionLocal` at `bff4d6b`, exit 0. It reused the cache from successful job **33144357**. I checked the stripped output and all eight axiom lines.

| Axiom set | Roots |
|---|---|
| Only `propext`, `Classical.choice`, `Quot.sound` | `EndPlace.three_fifths`, `EndPlace.Y_over_k`, `Rates.Coupled.Data.opposite`, `Rates.Band.leadingN`, `IntegerJet.Ready.riccati` |
| The same three plus `sorryAx` | `EndPlace.bounded_parameters`, `EndPlace.divergent_rates`, `EndPlace.local_type` |

Earlier targeted jobs passed all six large checks in five modules. The first stationary attempt failed to reduce i² on the target side. Normalizing both sides fixed it in `dd89b11` and job 33142566 passed. The first even attempt hit the cluster file quota. Its retry 33144357 passed. The [request log](cluster/README.md) records the reproducible targets. No outstanding cluster request remains. I followed the pressure guide at `904e7e4` and left the package check and comparator to ORCH.

No pressure source changed after the combined check. Two optional oscillator [drafts](drafts/) are preserved as text outside the package. IntegerPhase built separately before the outage. IntegerWaves has no completed check. Neither is used by the reported proofs. A fresh reviewer should examine the nine new obligations and the projection argument before integration. Keep the main JOBS register at integration.
