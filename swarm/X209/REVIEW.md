# X209 proof review · Quartic rigidity at P6

**Check passed. Statement 23 remains open.** I accept the reduction of the frozen target to three finite half-speed calculations and two existing statements. All three local polynomial identities passed a separate exact arithmetic replay. The five Lean dependencies below still prevent a completion claim.

## Check at `ef3a260510a2a9c4907b2f1780e692e20e8262a4`

I verified HEAD on the clean X209 worktree and ran the pressure check on cores 4–5 with the 4 GB cap and the [shared lock](INBOX.md). No comparator was requested or run.

```sh
SW_CORES=4-5 SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 flock -w 7200 swarm/.state/pressure-slot-2.lock swarm/sw lean-pressure X209 check.sh
```

[Check output and full status table](review/check.txt) · **PASS**, exit 0.

- All 136 frozen hashes matched across 174 register rows and 1,318 project files. There were zero forbidden constructs.
- The build completed 10,000 jobs. It reported 46 declarations using `sorry` across the package, three in files changed by X209.
- The audit checked 25,154 declarations. It allowed `propext`, `Quot.sound`, `Classical.choice` and, for development, `sorryAx` in `QS/Proofs/` and `QS/Lib/`. Of 88 frozen proof and witness rows, 45 are proved and 43 depend on admissions.
- Relative to launch `0971488`, the only existing Lean source changed was [the proof of 23](../../lean-pressure/QS/Proofs/QuarticRigidity.lean). The lane added 378 Lean files under the assigned prefixes. The register, frozen statements, definitions and witnesses are unchanged.

## Status table for 23 and its inputs

| Frozen proof | Status | Declarations with `sorry` in its dependency closure |
|---|---|---|
| `QS.QuarticRigidity.proof` (23) | Open | `QS.ParticularConics.proof`, `QS.PressureRows.proof`, `QS.Quartic.Ellipse.Half.pu23_check`, `QS.Quartic.Ellipse.Half.pv32_check`, `QS.Quartic.Ellipse.Half.transferRemainder` |
| `QS.PressureRows.proof` (19) | Open, inherited | `QS.PressureRows.proof` |
| `QS.ParticularConics.proof` (22) | Open, inherited | `QS.ParticularConics.proof` |
| `QS.QuarticRigidity_witness.proof` | Open, unchanged, separate from 23 | `QS.QuarticRigidity_witness.proof` |

[`QS.QuarticRigidity_of`](../../lean-pressure/QS/Proofs/QuarticRigidity.lean#L18) takes 22 and the increment clause of 19 as hypotheses. It still depends on the three local admissions. The final proof supplies `ParticularConics.proof` on the original P5 data and `PressureRows.proof.2` for the increments. Only [the quartic clause](../../lean-pressure/QS/Proofs/QuarticRigidityTransport.lean#L50) is used. Both phases of harmonics 2 and 4 are retained.

The per-declaration audit shows **no `sorryAx`** in `QS.Quartic.lower_P5`, `forcing`, `FixedK.rigidity`, `absent_of_constant`, `full_lower`, `full_last`, `half_lower`, `full_tests` or `half_test` (same namespace). Removing degree four preserves P5. The changed P6 rows are C₅₂, C₅₃, C₅₄ and Q₅. The three local holes enter only through the half-speed C₅₂ formula.

## The three new admissions

All three are in `QS.Quartic.Ellipse.Half`. **Accept all three as exact, plausible, strictly smaller open lemmas.** Each asserts that a specified finite Boolean computation returns `true`. They take no arguments or hypotheses. None assumes a rigidity conclusion, an extra profile constraint or a vanishing pressure row.

| Lemma | What it checks | Where it is needed |
|---|---|---|
| [`pu23_check`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPU23.lean#L5751) | `eqvO` compares the coefficient of u²v³ in Pu with the literal table `pu23`. | `pu23_rep` supplies the negative term in the curl. |
| [`pv32_check`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPV32.lean#L5683) | `eqvO` compares the coefficient of u³v² in Pv with `pv32`. | `pv32_rep` supplies the positive term in the curl. |
| [`transferRemainder`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean#L16) | `redP` must leave the empty list for `face * quotC52 + 48 * recode RawHalf.pC52 − k²⁰ * jetC52`. | `transferC52` combines this with the proved [`transferGuard`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfQuotC52.lean#L3394). |

The first two use `fifth 2` (n = 2ω) and the same [`rawBf5`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfDirect.lean#L43). This represents the shape after the longitudinal and Jacobian corrections, before the free u⁵ displacement. The [invariance lemma](../../lean-pressure/QS/Proofs/QuarticRigidityQuintic.lean#L22) applies at j = 2. [`eqvO`](../../lean-pressure/QS/Lib/PressureInputEqv.lean#L29) rejects a failed table and a zero computed scale. Both target scales are 2,764,800.

The indices and factors agree. Differentiating gives 3 Pv₃₂ − 3 Pu₂₃ = 6 C₅₂. The proved [`jetC52_check`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfJetC52.lean#L3416) compares the two literal tables' curl at scale 17,280 = 2,160 × 8. Hence the transfer uses 6 × 8 = 48. With z = −Dk/ω, the [recoding](../../lean-pressure/QS/Proofs/QuarticRigidityRecode.lean#L21) sends K to k² and η to kz. The factor `face` is k² + k⁻² + z² − 2A. Only the reciprocal pairs for k and ω cancel in `redP`. The quotient accounts for the conic relation.

[`Half.last`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfLast.lean#L19) passes the two representations, jet check and transfer to [`c5`](../../lean-pressure/QS/Proofs/QuarticRigidityLast.lean#L35) with i = j = 2 and L = 8. This gives just the unforced formula for 2,160 K¹⁰ C₅₂. [The half-speed exclusion](../../lean-pressure/QS/Proofs/QuarticRigidityMoving.lean#L85) still needs the transport argument, the lower equations and the profile elimination. This is precisely the row used in [X151, Proposition R](../X151/quartic.md#L85).

### Exact arithmetic replay

I wrote a [separate integer calculation](review/verify_half.py) that reads the literal Lean tables in their declared chunk order. It imports no lane generator. I rebuilt the particular sources and the degree-five corrections from the checked lower tables, including the arclength and W inputs. I formed the two pressure entries and cross-multiplied the scales. For the transfer I recoded `RawHalf.pC52` and used the literal quotient and jet. At the final comparison I took signed differences of the two reciprocal exponent pairs and left every other variable symbolic.

`SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X209 swarm/X209/review/verify_half.py` exited 0. [All three residuals vanished](review/verify_half.txt).

| Check | Terms before comparison | Terms after reciprocal reduction of the difference |
|---|---|---|
| Pu₂₃ | 32,755 computed, 5,679 target | 0 |
| Pv₃₂ | 32,903 computed, 5,613 target | 0 |
| Transfer | 3,125 raw, 3,335 quotient, 3,357 jet | 0 |

This tests the polynomial identities. The Lean reductions remain open. The lane reports that a split longitudinal calculation and the final Laurent reduction exceeded 4 GB. For a future split, grouping the 9,144 terms of the expanded transfer difference by slots 7 and higher gives 346 groups with at most 460 terms each. Reciprocal cancellation preserves those groups.

## GAPs and frozen statements

No mathematical GAP was reported or found. The earlier D⁶T truncation in the constant-curvature calculation was a real implementation error, corrected here. [`Deep`](../../lean-pressure/QS/Proofs/QuarticRigidityDeep.lean#L16) supplies D⁷T and D⁸T in slots 62 and 63. [`DeepInput`](../../lean-pressure/QS/Proofs/QuarticRigidityDeepInput.lean#L88) verifies the extended inputs and [`bounded_rows`](../../lean-pressure/QS/Proofs/QuarticRigidityBounded.lean#L127) includes both contributions. The earlier scoped characteristic-zero declaration was also corrected in `9092506`.

No frozen changes are proposed. The observation about an empty interval does not change the nonempty hypothesis in [23](../../lean-pressure/QS/Statements/QuarticRigidity.lean).

## Graph evidence

The evidence line records the development check. Keep 23 open until all five dependencies are discharged.

Lean: QS.QuarticRigidity, commit ef3a260510a2a9c4907b2f1780e692e20e8262a4, check passed
