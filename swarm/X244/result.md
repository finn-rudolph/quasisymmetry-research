# X244 · Statement 25, order two and slow variations

**Both assigned lemmas proved in Lean. No GAP found.** The proofs are internally checked. No frozen changes proposed. The larger statement is still open on this worktree. See [the two applications](../../lean-pressure/QS/Proofs/ClockCurveExclusionSpin.lean) and [X211 review, items 19–20](../X211/REVIEW.md). The last proof commit is `9b2307f`.

## NoEarly.order_two

[SpinJet.common](../../lean-pressure/QS/Lib/ClockSpinCommon.lean) proves the conclusion for every end and every compatible $r$. The hypotheses supply both real affine identities, common $L$ and integral principal parts with a possibly different $r$ at each end. [IntegralTop.root](../../lean-pressure/QS/Lib/ClockSpinIntegral.lean) factors the difference of curvature squares, choosing a local sign for $t^2=g$. The scaled $A$ identity then gives the tilt bound directly. This avoids dependence on the local classification in `FullAt.expand`.

[Q and C](../../lean-pressure/QS/Lib/ClockSpinFull.lean) and [both affine identities](../../lean-pressure/QS/Lib/ClockSpinAffine.lean) give a real system in the normalized second coefficients. With $P=2-L$ as in [X151 J1](../X151/spin.md#global-pole-comparison-fixes-even-the-resonant-jet), unequal second tilts would force both $4P-9=0$ and $54Pg+5P-88g-7=0$. This gives $L=-1/4$ and $g=-17/134$, contradicting the two absent amplitudes. Compare with the conjugate system to obtain reality algebraically. The common constant in `errF` is $2g(L-1)-X_2$. Local uniqueness of the full coefficients transfers the conclusion to any compatible $r$.

## Slow.estimates

[SpinJet.estimates](../../lean-pressure/QS/Lib/ClockSpinEstimates.lean) uses the supplied curvature poles. Neither the speed nor the spin growth estimate is assumed.

* [NoEarly.spin_bound](../../lean-pressure/QS/Lib/ClockSpinHighEnd.lean) proves regularity of $Y/k$ at any such end from Riccati and the leading terms of Q, C and M. In the pole case for $x$, normalize by $x$ and use the residue of $Y/(k^2x^2)$. In the regular case use the residue of $Y/k^2$. This step works before imposing the slow signature.
* [The signed leading equations](../../lean-pressure/QS/Lib/ClockSpinLeading.lean) leave speed $2/3$ and $t^2=-1$. Both signs were allowed. This square is distinct from the profile's `u.g`. This specializes the analysis of [X152](../X152/poles.md) directly to the slow signature.
* [Fractional comparison](../../lean-pressure/QS/Lib/ClockSpinVariation.lean) works twice, below one and between one and two in powers of $1/k$. In units of the phase the candidate order satisfies $0<S<4/3$. The Q,C factors are $S-3$ and $15S^2-7S-14$. The discriminant 889 is not a rational square. [Base.recover](../../lean-pressure/QS/Lib/ClockSpinRecover.lean) thus obtains second coefficients from the curve.
* [The first lift](../../lean-pressure/QS/Lib/ClockSpinFirst.lean) fixes $V,U$ and the requested $b_{20}$ equation. [Riccati](../../lean-pressure/QS/Lib/ClockSpinTilt.lean) gives $X_2=9V/4-3U$ and bounds the third tilt error directly by scalar nonresonance at rate zero. This replaces the extra minor test up to order three in X151. [Order-two Q,C](../../lean-pressure/QS/Lib/ClockSpinReality.lean) force the normalized second coefficient of $p$ to be real.
* [J2](../../lean-pressure/QS/Lib/ClockSpinDefect.lean) uses the regularity of $k(f-B+3tk/n)$ for $f=2F$, $B=(9/4-2X_2)/n^2$. [J3](../../lean-pressure/QS/Lib/ClockSpinDifference.lean) differentiates the regular remainder, cancels the pole using $v=V-1/2$ and obtains a purely imaginary constant. Each end chooses its own $t$.

Both arguments use the original packed rows through `Curve.four_rows`. [SpinJet.modes and mask_row](../../lean-pressure/QS/Lib/ClockSpinInput.lean) use the absences of (1,1) and (2,2) and check that cubic slots 23 and 24 are outside the support of these rows. The (3,3) absence in `NoEarly` and the additional (3,1) absence in `Slow` stay in the hypotheses. These comparisons need no separate vanishing argument for either cubic pair. All comparison identities were kernel checked against existing data. All witnesses and generators are unchanged.

## Cached verification

The 13:16 INBOX instruction superseded the original end check. The cached build passed (12,799 jobs including cached dependencies). The existing warnings in other modules include unfinished proofs. No package-wide check or comparator was run.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X244 lake build \
  QS.Proofs.ClockCurveExclusionSpin QS.Proofs.ClockCurveExclusion QS.Proofs.PressureRigidity \
  QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces QS.Tests.PressureP6Interfaces \
  QS.Tests.DefiniteCircleInterfaces QS.Tests.AngularInterfaces QS.Tests.PressureInterfaces
```

`#print axioms` via `swarm/sw lean-pressure X244 lake lean scratch/X244.lean` on both targets, `SpinJet.common`, `SpinJet.estimates`, `IntegralTop.root`, `NoEarly.spin_bound`, `SpinJet.start`, `SpinJet.Base.recover`, `SpinJet.SlowJet.J2` and `J3` gave only `propext`, `Classical.choice` and `Quot.sound`. The same holds for `EndPlace.k_pole`, `SpinTop.crossLinear`, `SpinTop.rates`, `SpinTop.orbit`, `Low.Model.excluded`, `PressureRows.proof` and `ActiveClockField.proof`.

I also ran the checker's `collectAxioms` and `qsCheckSorries` for the new modules and selected roots via `swarm/sw lean-pressure X244 lake env lean --stdin` with `QS.Proofs.ClockCurveExclusion` imported. All **796 declarations** in `QS.Lib.ClockSpin*` use only the standard axiom set. The two targets reach zero unfinished lemmas. An initial scratch namespace typo and an audit expression syntax error were corrected before these successful runs.

### Remaining dependencies in this worktree

| Root | Transitive open lemmas |
|---|---|
| `NoEarly.refine_all` | `EndPlace.bounded_parameters`, `EndPlace.divergent_rates`, `EndPlace.three_fifths`, all via `FullAt.expand` |
| `Slow.filter` | `finite_unit`, `finite_zero` via `finite_ord` |
| `Full.filter` | All five above, plus `Expansion.half_rows` and `QS.ClockCurve.Rational.real_elimination` |
| `QS.ClockCurveExclusion.proof` | The preceding seven and the fifteen below, 22 in total |

The other fifteen are `ordinary_table`, `first_unit`, `first_zero`, `Common.residue`, `Common.rational_A`, `Common.multiple`, `fast_mixed`, `linear_mixed`, `ordinary_partner`, `linear_first`, `fast_first`, `QS.ClockCurve.Rational.complex_elimination`, `Full.resonant_poly`, `Half.filter` and `Matched.filter` (unqualified names are in `QS.ClockCurve.Curve`). The downstream `.proof` roots for `CubicFirstExclusion`, `PressureP6Rigidity`, `DefiniteCircle`, `AngularRigidity`, `ForceFreeProfile` and `PressureRigidity` likewise still report `sorryAx`.

A possible later simplification in `NoEarly.refine_all` is to use `ht.root hc` at the call to `hc.expand`, since that proof already has `ht : IntegralTop p r L`. I preserved the existing proofs as requested. The new lemma does not need the three local classification dependencies.

All named files were committed with Git before `swarm/sw sync X244`. The sandbox makes the worktree index read-only to the wrapper's redundant staging step, so the final Git status is the check for uncommitted work.
