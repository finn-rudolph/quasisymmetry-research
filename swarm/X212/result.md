# X212 · Companion 26, excluding a first cubic

[QS.CubicFirstExclusion.proof](../../lean-pressure/QS/Proofs/CubicFirstExclusion.lean) is **proved modulo the unfinished dependencies of 20 and 25** on this checkout. No new `sorry` lemmas. The reduction `QS.CubicFirstExclusion.of_companions` takes exactly the increments of 19 and the frozen statements 20 and 25. Its axiom check gives only `propext`, `Classical.choice` and `Quot.sound`. The frozen target, hypotheses, other companion proofs and witness files are unchanged.

## Argument

* [Arc](../../lean-pressure/QS/Proofs/CubicFirstExclusionArc.lean) works on the actual smooth interval. Companion 19 gives the increment $(3a_{33}-a_{31})/5$. The full row vanishes, so deleting just degree three gives $(a_{31}-3a_{33})/5$. Resolve each oscillator using `Quartic.Spin.phases` in the real frame of angle $mnl$. This gives a fixed trigonometric sum with unit $n$, slots 1 and 3, and both phases. The same frame proves constancy of the squared amplitude on the connected open interval.
* For moving curvature, apply the smooth clause of [20](../../lean-pressure/QS/Statements/ParticularAlgebraicity.lean) to P4 and that residual. Take a center in its nonempty subarc. No analyticity hypothesis has been added, and both alternatives for $G_c$ are covered.
* [Taylor](../../lean-pressure/QS/Proofs/CubicFirstExclusionTaylor.lean) passes Riccati and all ten original P6 identities to a single real Taylor center, following [the interface test for 29](../../lean-pressure/QS/Tests/PressureP6Interfaces.lean). The quartic pairs remain in the reconstruction. At the chosen center the tilt and $p_d$ entries of 20 make $Dk=k(p_d+nσ)$ algebraic over $ℂ(k)$. Thus [the relative algebraic closure is stable under differentiation](../../lean-pressure/QS/Lib/ParticularAlgDeriv.lean). If any tested pair is active, [ActiveClock.clock_of_state](../../lean-pressure/QS/Lib/ActiveClockFieldRecovery.lean) makes the clock algebraic over $ℂ(k)$. The clock is transcendental over $ℂ$, so exchange makes $k$ algebraic over the clock. This contradicts [25](../../lean-pressure/QS/Statements/ClockCurveExclusion.lean). For constant curvature the Taylor series is already constant, and 25 applies directly at any center.
* Inactivity at one center gives absence throughout the interval. `CubicFirstExclusion.through_four` gives the stronger conclusion `d.ParticularThrough J 4`. Restricting to degree three gives 26.

The route follows [X152 V §5](../X152/cubic.md#5-from-the-cubic-equation-to-the-actual-angular-problem) with the derivative alternative of [X179 §26](../X179/result.md#26-smooth-arc-and-application-at-29). Using the proved recovery lemma from 24 directly over $ℂ(k)$ avoids both a separate argument for nonconstancy of the residual and the general projection theorem of 24. This also handles a first quartic, since 20 allows the zero sum. No GAP or proposed change to a frozen statement.

## Open dependencies at this revision

The four lemmas of 20 below are needed for its moving positive chart. See [X199](../X199/result.md#what-is-open) for the outstanding calculations, which belong to that companion.

* [QS.ParticularAlg.signed_limits](../../lean-pressure/QS/Proofs/ParticularAlgRadial.lean) needs the signed boundary calculation for the conic branch at infinity.
* [QS.ParticularAlg.fast_branch](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean) needs the graded branch with the angular condition when the norm is transcendental.
* In that file, `QS.ParticularAlg.fast_early` needs the coefficient comparisons through order three on this branch.
* In that file, `QS.ParticularAlg.fast_pair` needs the two quadratic comparisons from the order-eight calculation.
* [QS.ClockCurveExclusion.proof](../../lean-pressure/QS/Proofs/ClockCurveExclusion.lean) is the open proof of 25 here. It needs the forced curve exclusion of [X152 R](../X152/theorem.md) for an active P6 Taylor center. It supplies the contradiction in both curvature cases.

## Internal verification

Proof commit `9cca24b9777a12ce24de27c19bf3e6caa0d63206`. The targeted build passed with the default heartbeat limit. In a scratch module importing the three X212 files, `#print axioms` on `QS.CubicFirstExclusion.through_four` and `QS.CubicFirstExclusion.of_companions` gave only the three standard axioms. The instantiated `QS.CubicFirstExclusion.proof` still uses `sorryAx` through the dependencies above.

The full pressure check passed with exit 0. It verified 136 frozen hashes, scanned 2,250 project files with zero forbidden hits, completed 11,910 build jobs and audited 68,440 declarations. Its dependency list for 26 is exactly the five declarations above. It records 19 as proved. The check ran at `93ab76e` with the same Lean sources as the proof commit.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X212 lake build QS.Proofs.CubicFirstExclusion
SW_TIMEOUT=3600 SW_MEM_GB=5 swarm/sw lean-pressure X212 check.sh
```

The sandbox mounted the worktree index read-only. I committed the named files with preapproved Git and ran `swarm/sw sync X212` against a copy of the clean index.
