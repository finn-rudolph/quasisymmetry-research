# X291 · Ordinary curvature poles in statement 25

Both assigned theorems in [ClockCurveExclusionLocal](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean) are proved at `1b6575d7d7570ab0f2ddd3140982515ca86a40c3`. Both actual application roots passed their axiom checks. No open obligation in either dependency closure. No GAP found in the cited sources and no frozen change proposed.

| Theorem in `QS.ClockCurve.Curve` | Result | Axioms from Lean |
|---|---|---|
| `ordinary_table` | Proved, including the fast and all three linear rows | `propext`, `Classical.choice`, `Quot.sound` |
| `ordinary_partner` | Proved, including cancellation of both polar terms in each surviving case | `propext`, `Classical.choice`, `Quot.sound` |

The local module on this branch retains the four inherited admissions `finite_zero`, `finite_unit`, `first_zero` and `first_unit`. They concern different places and neither root uses them. There are no new admissions. The linter warns that `ha` is unused in `ordinary_partner`. Indeed [`OrdinaryPole.partner`](../../lean-pressure/QS/Lib/ClockOrdinaryPoleComparison.lean) only needs `Full` and the ordinary pole. The requested signature is unchanged.

## Argument and departures from X151 and X152

* The common order calculation uses P = Dk/k and δ = D/P. Two scales for speed and spin permit the same leading estimates across the cases. For the steep case the signed substitution from X290 and the combination N − 4(b−2)M exclude it using just the original rows. At slope one the leading comparison gives the three linear entries. The absent first pair is used for the divergent entry of the table.
* For the partner, a real quadratic from the logarithmic profile rules out the negative bounded-spin root. At the positive root the combination N₁ + 8rM₁ − 4X₁M₀ removes both occurrences of the first oscillator. This bypasses the reduced B equation. The fast case uses the second and third coefficient comparisons. The [cancellation proof](../../lean-pressure/QS/Lib/ClockOrdinaryPoleCancel.lean) gives regularity of n²(G − aK − bF) for (a,b) = (−1/2,1) and (20/583,0), respectively for fast and positive linear tilt. It uses the factor 1/2 in Lean's F. In the fast case the correction 2rn²/k to the tilt matters for the coefficient of k.
* The simultaneous lift in [Variation](../../lean-pressure/QS/Lib/ClockOrdinaryPoleVariation.lean) is reusable for nonzero initial spin and arbitrary finite depth. In q = 1/k the first fractional variation of δ acts by multiplication by the negative exponent. For divergent spin, Riccati and the Q₂ and C equations force this variation to vanish. The [indicial determinant](../../lean-pressure/QS/Lib/ClockOrdinaryPoleDivergentRoots.lean) uses the cubic correction below.

### Correction to result_2.md

My provisional projective test modulo 29 was false. I tested the affine line and missed (1,0). Since 143492 = 29 · 4948, every (a,0) vanishes modulo 29. [`Series.cubic`](../../lean-pressure/QS/Lib/ClockOrdinaryPoleCubic.lean) instead checks all 961 pairs modulo **31**. Only (0,0) vanishes, impossible for a reduced numerator and denominator. The five earlier reports remain as history.

### Joint calculation for fresh review

The [calculation index](../../lean-pressure/CALCULATIONS.md#25-ordinary-curvature-poles) links the four existing inputs, their generator, the two checks and the application. No new generated data are needed. Compared with X152 M part 3, the proof uses two further coefficients of M in place of extra A₄₂ and reduced B rows.

At r² = −3711/57904 and s² = 119795/57904, the initial values of x/k, P/k and Y/k are r, r and s. The [schedule](../../lean-pressure/QS/Lib/ClockOrdinaryPoleDivergentPlan.lean) solves the speed, tilt, spin and oscillator equations successively. The [support checks](../../lean-pressure/QS/Lib/ClockOrdinaryPoleProjection.lean) justify taking components with respect to the imaginary residue r without assuming real oscillator residues. The real part of N₁ + 8rM₁ forces B = 0. Multiplication by r in rN₂ clears the odd factor r⁵ in this chart. This equation expresses W²/n⁴ through Δ. The imaginary component of N₃ then gives a linear relation in W.

Cross multiplication with M₄ removes the first sine from M₅ and M₆. Multiplication by W² at order six clears the remaining bare 1/n⁴ after substitution. Eliminating W leaves polynomials in Δ of degrees 8 and 11. The pseudo-remainder descent reaches a nonzero constant. The [soundness proof](../../lean-pressure/QS/Lib/ClockOrdinaryPoleDivergentSound.lean) only needs preservation of vanishing. In particular there is no division by W or a polynomial pivot. A fresh referee will review this route.

## Targeted checks

The previous linear and steep checks from cluster jobs 33370357 and 33392397 are reused. For the joint calculation ORCH job 33423701 at the proof pin used cache 33403263. The cached build command in `lean-pressure/` was `LEAN_NUM_THREADS=1 lake build QS.Lib.ClockOrdinaryPoleDivergentCheck`. Both `QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified` and `QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified` passed with only the three permitted axioms. The build took 9,120.16 s elapsed, 8,889.31 s user and 85.34 s system CPU. Largest process RSS was 163,299,540 KiB, about 155.7 GiB. See [memory.md](memory.md) for the batch measurements and previous attempt.

ORCH installed the matching artifact. The following two commands passed from the worktree root at `94cbe7f176d31f56d7a9b545bc9195923c163cac`, with exactly the same Lean sources as the proof pin. Lake built Corrections, Comparison and ClockCurveExclusionLocal. The partner proof applies both divergent checks. The table proof needs neither.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake build QS.Proofs.ClockCurveExclusionLocal
printf '%s\n' 'import QS.Proofs.ClockCurveExclusionLocal' '#print axioms QS.ClockCurve.Curve.ordinary_table' '#print axioms QS.ClockCurve.Curve.ordinary_partner' | LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake env lean -j1 --stdin
```

No package check, clean build or comparator. Frozen files, shared signed inputs, (N) and integration JOBS are preserved. The sync helper reported a read-only index lock after the named Git commits. Git recorded the changes directly. No runs remain active.

For the orchestrator at restart or after compaction, follow AGENTS.md and swarm/ORCH/WORKING_MEM.md. Reread the repository rules, full lean/README.md including memory and generated data, full pressure guide via `git show swarm:lean-pressure/README.md` and current user decisions. Retain the targeted workflow, shared local lock, 5 GB local scheduling share and 10 GB aggregate cap. Use the cluster first for large direct checks. Roughly 256 GB triggers a quick assessment only. Keep the simplest verified proof. No file size limit or splitting for workstation limits.
