# X242 · Mixed profiles in pressure statement 25

**Proved except for named lemmas.** No GAP in the source identified,
no proposed change to a frozen statement. The four proofs build at
`c372789`. The remaining work is the finite certificate family below
and the earlier ordinary classification. See [the proof and coefficient
dictionary](shortcut.md) for all changes from X152 L and N.

## Status per target

In [ClockCurveExclusionMixed](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean)
the original four signatures are unchanged. Each uses
`Curve.ordinary_partner` in [Local](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean)
for the leading profile comparison at the given ordinary place. That
is a pre-existing named open input. The mixed proofs need only B zero,
C₂₁ zero and the corresponding profile. Each then needs exactly one
new finite lemma in
[ClockMixedPoleProjection](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean).

| Target | Remaining finite lemma in Curve.Mixed | What is missing in Lean |
|---|---|---|
| `fast_mixed` | `certificate_fast_absent` | fast order-six pivots and the two 22-row determinant checks |
| `linear_mixed` | `certificate_linear_absent` | linear order-six pivots and the two 22-row determinant checks |
| `fast_first` | `certificate_fast_present` | fast pivots, exceptional-D minors and resultant degree and gcd checks |
| `linear_first` | `certificate_linear_present` | linear pivots, exceptional-D minors and resultant degree and gcd checks |

The statements of these four lemmas are the handoff for a large
certificate family under the pressure guide. The characteristic-zero
calculation is separate from Lean. No trust in Python or a solver
is introduced in Lean. No new QS/Data tables or register rows.

## What changed

* Use one logarithmic end only. The existing ordinary comparison fixes
  the profile. The global Laurent H identity in the hypotheses supplies
  both tails of one equation. Keep the two phase signs, including the
  returning first component, and both roots of each quadratic. Do not
  use an ordinary expansion, a rationality claim, a choice of branch
  count, the Z auxiliary Laurent relation, or the quartic equations.
  In particular this lane does not identify C42 or Q4.
* Per ORCH's 12:05 instruction, `FullAt.expand` now applies X243's
  `Branch.expand` at `4e5c76f`, supplied unchanged by ORCH in `e992da2`.
  Both derivations use the partner product to recover K and a local
  square root to recover the signed expansion. This avoids the prior
  dependence on the bounded and divergent end classification. It
  does not establish those classifications or `ordinary_partner`.
* The new modules all start with `QS.Lib.ClockMixedPole`. Gap, Variation,
  Rows, Root and Lift extend the X211 fractional row test over an
  arbitrary polynomial background. `Mixed.Root.lift` works to any
  integral order on these profiles. Arithmetic, Packed, Chart, Parameters,
  Harmonic, Slots and LiftEnd prove the finite polynomial relations, using
  the actual 39-slot rows. Order, Profile, Transform, Waves, Clean,
  RescaleH and Reduction remove the phase scale and all conjugations.
  The middle H coefficient needs no special value. The free (3,1) mode
  and unused quartic slots disappear only after kernel checks of their
  exponents. The lift and the rescaling may be reused at other orders.

## Verification

Cached `SW_MEM_GB=5 swarm/sw lean-pressure X242 lake build QS.Proofs.ClockCurveExclusion`
passed, including all affected targets. The [axiom transcript](axioms.txt)
contains the imports and commands used with
`SW_MEM_GB=5 swarm/sw lean-pressure X242 lake lean scratch/X242.lean`.
Only `propext`, `Classical.choice`, `Quot.sound` occur in
`Branch.expand`, `FullAt.expand`, `FullAt.integral`, `FullAt.nonresonant`,
`Mixed.Root.det_ne`, `Mixed.Root.lift`, `Mixed.Root.test`, `Mixed.valid`
and `Mixed.Transform.check`. The finite lemmas, `Common.mixed_test`,
all four targets, `Full.regular` and `QS.ClockCurveExclusion.proof`
also have `sorryAx`. The combined audit is for ORCH.

## Certificate handoff

The four Python tests passed in exact arithmetic, internally checked.
They share the same source rows, so this is not an independent review.
Commands run at the repository root are

```sh
SW_TIMEOUT=300 swarm/sw run X242 swarm/X242/checkrows.py
SW_TIMEOUT=300 swarm/sw run X242 swarm/X242/coefficients.py
SW_TIMEOUT=3500 SW_MEM_GB=5 swarm/sw run X242 swarm/X242/determinants.py
```

* [Check the input map](checkrows.txt) first. Both charts match all
  1,198 packed terms and the symbolic change of variables through six
  with 15 independent higher coefficients. The kernel-facing inputs
  are [Scaled.Check](../../lean-pressure/QS/Lib/ClockMixedPoleOrder.lean),
  the indicated quadratic, d₀ and the zero test on A. The only other
  nonzero guards are n and g, with t² equal to g. All fields are
  complex. Use the exact row signs, scale factors and pivot order in
  [shortcut.md](shortcut.md). X152's `logharm.py` is used with c₁₂
  free on both charts. No changes to that file.
* [Absent](coefficients.txt) gives eight shared residual rows before
  the A split. For A zero solve D,R,F, then use E degree at most two.
  The two determinants in W have degrees 74 and 126 with constant gcd
  over the rationals for each chart.
* [Present](determinants.txt) uses the pivot 2A/3 and a 22 by 20
  homogeneous linear system on monomials. Both exceptional-D systems
  have two coprime minors of degrees 26 and 29. The general systems
  have resultant degrees 1449 and 1211 after reduction. The gcd is
  exactly the predicted monic cubic. Exact characteristic-zero
  divisibility and the preserved degree of the first resultant are
  essential to the proof. To repeat a single chart append
  `--case 3` for fast or `--case 1` for linear.
* The natural split for the certificate work is the common coefficient
  lift, the A zero determinants, and the A nonzero determinants with
  their degree and specialization arguments. The finite obligations
  remain open because these polynomial and matrix computations have
  no checked Lean certificates yet. A first Lean test can compare the
  second coefficients of the Q and C rows with the two pivots in
  `FreeHarm.step(2)` after the coordinate substitution.

Direct rational Gröbner attempts timed out. A first resultant missed
its degree bound by two. It remains useful as the second resultant.
A direct bivariate determinant run was interrupted on the linear
chart. Exact interpolation replaced it and completed both charts.
The row check initially reduced g before taking account of t² = g.
Using the induced quartic for t resolved that normal-form issue.

The sandbox denies `swarm/sw sync X242` access to the shared Git index
lock, and its escalation request failed. I used explicit named Git
commits in the X242 worktree and ran the sync command after committing.
