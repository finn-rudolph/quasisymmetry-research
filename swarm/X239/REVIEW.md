# X239 proof review · Moving directions in companion 27

**ACCEPTED for the geometric reduction at `ba93b2ded2a99ba26017587501428a346524a7cd`.**
[Direction.classify](../../lean-pressure/QS/Lib/ShellDirectionClassify.lean#L116)
proves the original [ten-jet conclusion](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean#L23)
under exactly one finite hypothesis. **Companion 27 remains open in Lean.**
X251 owns the rational spanning calculation. The inherited H1 section
calculation is separate. I found no mathematical GAP or proposed change
to a frozen statement.

## Checks at the requested revision

I compared the diff from launch `ed6c84d` and the writer's [checks](checks.txt).
The entire pressure source tree matches `0080f243321271abb33eb3d3a8ba46172806547c`.
The only existing Lean file changed by X239 is the curves module. The eleven
new library files leave the statement, witness, data and generators untouched.
The finite interface still matches the handoff at `e507cf0`.

I ran the following cached checks on cores 0–1 in the 5120 MiB scope.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X239 lake build QS.Lib.ShellDirectionClassify QS.Lib.IndependentClockDimensionCurves QS.Proofs.IndependentClockDimension QS.Tests.IndependentClockInterfaces
SW_MEM_GB=5 swarm/sw lean-pressure X239 lake lean scratch/X239Review.lean
```

Both passed, with 7,551 build jobs. The build replayed two `sorry`
warnings and two unrelated unused-variable warnings in `PressureInputPilot`.
For the scratch probe I added imports of `QS.Lib.IndependentClockDimensionVertical`,
`QS.Lib.ShellDirectionLast` and the `QS.Proofs.IndependentClockDimension`
modules ending in `Assembly`, `Conic` and `ThirdBound` to [axioms.lean](axioms.lean).
I ran `#print axioms` on the 29 names below, printed
[`CutSpans`](../../lean-pressure/QS/Lib/ShellDirectionLift.lean#L112)
and checked the types of `classify` and `ten_jets`. All 16 results in the
writer's probe reproduced. I traced the names behind
`sorryAx` through the callers and the two admitted declarations.
ORCH retains the combined audit. I ran no package audit or comparator.

* **Standard axioms only.** In `QS.IndependentClock.Shell.Direction` I checked
  `jets_vanish`, `independent`, `lift`, `component`, `Vanishes.cancel`, `divide`,
  `algebraic`, `separate`, `Pass.proportional`, `all_coords`, `point_jets`,
  `scale_jet` and `classify`. This includes the conditional implications
  with `CutSpans` explicit. The same axiom bound holds for
  `Vertical.exclude`, `Slice.Angular.exclude`, `Horizon.h1_velocities`,
  `Horizon.h1_chart`, `conic_bound`, `third_bound` and
  `QS.IndependentClockDimension.of_comparisons`.
* **New admission.** [Direction.cut_span](../../lean-pressure/QS/Lib/ShellDirectionCut.lean#L45)
  replaces the old `Shell.ten_jets` admission. It is the only open input to
  `Shell.ten_jets`, `Shell.quartic_curves` and `Slice.families`.
* **Inherited admission.** [Horizon.h1_section](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L42)
  supplies four linear and two quadratic memberships at $u=1$ to
  `Horizon.exclude` and `isotropic_excluded`. It is unchanged.
  [norm_bound](../../lean-pressure/QS/Proofs/IndependentClockDimensionNorm.lean#L29)
  and [QS.IndependentClockDimension.proof](../../lean-pressure/QS/Proofs/IndependentClockDimension.lean#L10)
  depend on both admissions. The separate witness placeholder is outside this chain.

## The finite certificate

**I accept the statement of `cut_span` as exact, plausible and strictly
smaller than the projective classification.** It quantifies only over
weight-15 monomials in five variables over $\mathbb Q$, with no geometric
guards. The caller supplies the weight by homogeneous restriction.

I compared [the cut](../../lean-pressure/QS/Lib/ShellDirectionCut.lean#L19)
with [the integer recurrence](../../lean-pressure/QS/Lib/IndependentClockDimensionLie.lean#L24),
[X153](../X153/directions.md#which-projective-directions-occur) and X250's notes
at `0b1aac0`. I read `swarm/X251/pilot.py` and `pilot.txt` at `e3333d9`.
The pilot uses twice Q3 and the doubled principal field. Its variables
$(x,u,v,a,b,s)$ match Lean slots $(4,5,12,40,41,42)$. It takes orders 0 through 9 before
setting $b=x+v$, keeps $s$ of weight two and deletes precisely the eight
`rest` columns. Order matters. At $(1,0,0,0,1,0)$ the first derivative
correction $(D b-D x-D v)\partial_b Q$ for the doubled field and quartic
is $(-2)(-28)=56$.

I get $m(d)=\sum_{k=0}^{\lfloor d/2\rfloor}\binom{d-2k+3}{3}$ monomials,
$m(15)=2160$ columns and $\sum_{d=2}^{11}m(d)=2571$ rows. At weight six,
the $m(2)=11$ multiples of the quartic give a triangular block with
diagonal 8 in descending $s$ exponent. Full rank in the remaining 2152
columns at weight 15 modulo one prime gives a nonzero integer minor.
Over $\mathbb Q$ the multiples then span after projection, so subtracting
a linear combination leaves only the eight allowed monomials. This proves
the required implication without lifting any modular ideal membership.

The pilot reports rank 2152 modulo 31 and 65521. I checked its setup and
transcript, without rerunning the large ranks. X239 introduces no new
checker. X251 still needs a Lean proof linking the rank or equivalent
identities to these actual `cutJet` polynomials. The older degree 16 on
the square cover supplies no certificate for this weighted section.

## Why one weight suffices

* The [flows](../../lean-pressure/QS/Lib/ShellDirectionFlow.lean#L63)
  include the Euler correction, so `Lie.zero` kills every jet on the
  polynomial parametrizations. On $H=b-x-v=0$, the vertical signs and
  the angular pair $7v^2=2u^2$ separate two coefficients each. For I,
  $t=u/x$ gives $a/x=-j-3t$ and $12t^2+(2+4j)t+j=0$. Its discriminant
  $-12-32j$ is nonzero for either sign. Reducing the last four entries
  $1,t,-j-3t,t^2$ by this quadratic and comparing the two signs forces
  first the coefficient of $t^2$, then the other three, to vanish.
* Restriction has kernel $(H)$. [Division](../../lean-pressure/QS/Lib/ShellDirectionDivision.lean#L63)
  removes the remainder by that independence and extracts weight 15
  even with ungraded ideal witnesses. Cancellation of $H$ takes place in
  $\mathbb C[T]$ on each parametrization. Its values at parameters
  $1,0,0$ on V, A, I are respectively $1,-1,-1$.
* If one rational test fails for each family, the product of the three
  tests has weight at most 12. Padding with the coordinate equal to one gives a nonzero
  value in the weight-14 space $W$. Division gives $zW\subseteq HW$ for
  each weight-one coordinate. Taking the normalized coordinate proves
  $H\ne0$ before division. Each $z/H$ preserves a nonzero finite-dimensional
  rational space, hence is algebraic. This includes $1/H$. The original
  quartic with leading coefficient 8 in $s$ gives the sixth coordinate.

**Qualification to [NOTES](NOTES.md#L42).** “Off the cones” needs care
over the original field. Over $\mathbb Q$, $(1,0,0,0,0,0)$ is on neither
V nor A and admits no rational $j^2=-1$. Yet it equals `iso(j,0)` over
$\mathbb C$, so the jets vanish and $W=0$. [The proof](../../lean-pressure/QS/Lib/ShellDirectionClassify.lean#L30)
and [final report](result.md#L78) handle this correctly. Passing the I
tests recovers $j=-v/u$ or $b/a$ when defined, and the $u=a=0$ case
uses the algebraic alternative. The separation step only requires three
failed tests. No proof change is needed.

The conclusion allows algebraic exceptions. For 13 and 20, `scale_jet`
supports normalization of a formal motion before specializing. Stationarity
and exceptional faces remain separate as in X226's review §2 at `344b293`
and [X223](../X223/REVIEW.md#eleven-tests-at-a-pole).

The following targeted evidence for [c85d154f](../../knowledge/graph/c85d154f.md)
covers only the implication with `CutSpans` as a hypothesis.

Lean: QS.IndependentClock.Shell.Direction.classify, commit ba93b2ded2a99ba26017587501428a346524a7cd, check passed
