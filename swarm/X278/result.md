# X278 · Moving vertical directions

**Proved** [`Vertical.line`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean)
for 20 at `7f2994e`. **Proved** the companion 13 exclusion as
[`Fast.vertical_line` and `Fast.vertical_sign`](../../lean-pressure/QS/Proofs/TransverseVerticalLine.lean)
at `041f431`. No new open dependencies, mathematical gaps or proposed
changes to frozen statements.

## Shared argument

The [common proof](../../lean-pressure/QS/Lib/AlgVerticalLine.lean) works in
the radial chart. Put $e=1/α$, $Δ=eD$ and
$(x,u,t,b,s)=(eX,ep,eT,eβ,e^2Dβ)$. Assume $x,u,t$ vanish in residue.

1. `Vertical.first_level` picks the least order $r$ of the three
   normal coordinates. Since $u^2+t^2=e^2G$ and $G$ has order $-1$,
   $0<r<\operatorname{ord}(e)$. The exact differential equations
   propagate these bounds to **all** iterates of $Δ$.
   [The differential quotient](../../lean-pressure/QS/Lib/IndependentClockDimensionLevels.lean)
   kills functions whose every iterate has order strictly greater
   than $r$. It therefore keeps a nonzero normal coordinate and kills
   all products of two normal coordinates. No differentiation in the
   original residue field is assumed.
2. `Vertical.gain` applies
   [the existing linearization](../../lean-pressure/QS/Lib/IndependentClockDimensionThin.lean).
   In the quotient, the simultaneous annihilator of $x,u,t$ is a
   differential ideal by the three linear rates. It contains the
   [minor](../../lean-pressure/QS/Lib/IndependentClockDimensionVerticalMatrix.lean)
   by the three differentiated rows and the adjugate identity.
3. `Linear.moving` passes to the quotient by this annihilator.
   There $s^2=-4$, $Δs=0$, $Δb=s+2b$. If $s+2b$ has nonzero
   residue it is a unit already in the controlled ring. A polynomial
   relation in $b$ over the constants differentiates to one of smaller
   degree because $Δb$ is a unit. All nonzero integers are units,
   so this works even with zero divisors. Hence the minor vanishes
   identically in $b$. At $b=0$ it is $14088s$, a unit. This forces
   the annihilator to contain 1, contradicting step 1.

This replaces the sweep to $b=0$ and rank-four Jacobian estimate in
[X153 V](../X153/directions.md#pure-vertical-directions-v). It applies
also when the given centre itself is a zero of the minor. The undifferentiated
quartic controls $s^2+4$, leaving just three normal columns.

## Applications and reuse

* [20](../../lean-pressure/QS/Proofs/AlgVerticalLine.lean) uses
  `Conic20.Patch.prepared` to control every scaled coordinate. In the
  differential quotient $e$ and the products of the norm guard with
  each normal vanish. `Conic20.Project.system` then supplies the actual
  corrected principal equations. `Conic20.moving_vertical` needs only
  the nonzero velocity. In `Vertical.line`, $s=2j$ and $b≠-j$ suffice
  without using $j^2=-1$.
* For 13, [the refined row estimates](../../lean-pressure/QS/Proofs/TransverseVerticalLineRows.lean)
  track the numerator of each full-weight term divided by $G$.
  The original `Lower` estimate alone gives no comparison with $r$.
  Directly collecting Q, differentiated Q, C and M shows those
  numerators have a normal factor at top weight. `normal_level`
  keeps them at order at least $r$ under every derivative. The factor
  $1/G$ has positive order under all derivatives, so `error_above`
  kills the entire error. The resulting `Shell.System` has the same
  Euler correction $De$ as in 20.
* For `Path.no_other`, import `QS.Proofs.TransverseVerticalLine`.
  [Axioms.lean](Axioms.lean) tests the call on the vertical alternative
  of `Chart.exceptional`. At any allowed pivot with nonzero radial
  residue, `Fast.vertical_line` gives $s+2ab=0$ in residue.
  It needs neither the vertical quartic nor a choice of sign.
  With the vertical quartic, `Fast.vertical_sign` gives $s=2ja^2$
  and $b=-ja$ for one $j=±J$. These arguments use `Correct` and
  `Generic`, without a surface bound, the transcendence assumption,
  or an identification of the place derivative with the Euler field.
* For ORCH, the new normal estimates imply both `angularLow` and
  `quarticLow` by `.lower`, tested in [Axioms.lean](Axioms.lean).
  The previous C and M checks use private polynomial definitions at
  `a568dbb`. This lane leaves those modules intact. At integration,
  `TransversePolarC` and `TransversePolarM` could import the stronger
  rows and use these short corollaries to avoid checking the same
  expansions twice. Keep `TransversePolarRadial.radialIdentity`.
  No generated data or additional certificates are needed.

## Internal checks

The [cached targeted build and axiom checks](checks.txt) passed at
`041f431fcba8cdd3795782fbcd5bb625230a6ba0`. All ten declarations in
[Axioms.lean](Axioms.lean) report only `propext`, `Classical.choice`
and `Quot.sound`. The two corollaries and the test in the actual
`Path` context elaborate. The combined audit and comparator belong to
ORCH.

The inherited obligations in the pole tests are `Angle.axis`,
`Isotropic.tilt`, `Isolated.exclude`, `LargeTilt.exclude`, `Vertical.axis`
and `Vertical.beta`. In `TransverseInvPath` they are `Path.no_other`,
`Path.iso_limit`, `Path.fast_center` and `Path.fast_grading`. This lane
provides the moving vertical part of `no_other` separately. The fixed
ratio and pure beta direction remain for separate work. None of the
ten checked declarations depends on any of these obligations.

The sandbox made the worktree Git index read-only for the sync wrapper.
The elevated wrapper request was rejected. I committed the named files
with the approved Git commands, then ran the final sync against a
scratch copy of the clean index.
