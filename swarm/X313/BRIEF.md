# X313: the definite branch from 19 to 30 with level six only on the surviving conics

**Rules:** `rules/LANE.md` (in the repository; write only in `swarm/X313/`). This lane edits no Lean source.

## The problem

The definite branch of the pressure proof (fact `9bf982ee`, frozen as `QS.PressureRigidity`) runs
[19](../../lean-pressure/statements/PressureRows.md) → 20–28 → [29](../../lean-pressure/statements/PressureP6Rigidity.md)
→ [30](../../lean-pressure/statements/DefiniteCircle.md) ([register](../../rounds/R24/formalization/companions.md#the-definite-disk),
[diagram](../../lean-pressure/DEPENDENCIES.md)). Today 29 assumes Riccati and all ten rows through level six (P6) on a
connected interval and splits by first transported degree: degrees one or two go to 25 or 28, a cubic to 26, the
rest to 23. Every branch uses general P6 comparisons.

Write a revised dependency route from 19 to 30 in which P6 is used only after the P5 classification, and only on the
moving conics that survive it. This is step 2 of the [X312 referee's next steps](../X312/REVIEW.md#next-steps):

- use the two local full-speed tests and the one half-speed test of [conics.md](../X312/conics.md#reduction-and-precise-replacement);
- compare that ending with the physical one (the pole of the previous shape and the spatial return test,
  [scalar.md](../X312/scalar.md), [jacobi.md](../X312/jacobi.md)), counting the cost of certifying its boxes;
- price [X158 L](../X158/places.md) against reusing the present cubic passage (26 through 24–25);
- keep the existing P5 and particular proofs until the replacement covers every branch.

The route has to be complete: every case that 29 now handles must reach a leaf whose proof is accepted, or be named
as the gap.

## What is known

**The two endings, both ACCEPTED** ([X312 review, the definite ending](../X312/REVIEW.md#the-definite-ending-and-spatial-return)):
- **Local.** On a connected interval, keep Riccati, the transport rule and P5. Then constant $k,\tau,\sigma$ follow from:
  - $H=L=0$ on moving full-speed conics;
  - $B=0$ on moving half-speed conics.

  [conics.md lines 33–51](../X312/conics.md#L33) give the formulas and the coefficient notation. Both tests allow
  either phase, the lower quadratic (full speed) or the low cubic (half speed) and arbitrary quartics.
  - The final checks are rational polynomial identities: resultant degrees 72 and 85, determinant sizes up to 18,
    then degrees 40 and 44.
  - Reality enters only through $A>1$ and real $\omega$: the positive residual at $I_2=0$ and the factor
    $36A^2+25$.
  - [conic.py](../X312/conic.py) computes the full rows and then checks the projections. It does not show that a
    small evaluation of the six or two coefficients exists.
- **Physical.** On a closed Frenet axis:
  - at full speed, add only the polar part of $Q_5$ at $K=0$. The proof then uses Sturm sequences, 512-bit boxes
    and the Fourier-recurrence nonclosure test at indices 6, 14 and 2;
  - at half speed, add nothing beyond P5. The recurrence at index 10 excludes the reviewed half-speed geometries.
  - The "six old boxes" are enclosed by the inputs of [jacobi.py](../X312/jacobi.py) (X31, X158, X164).
  - This proves no local P5 rigidity, and it merges 29 into 30.

**The P5 reductions to four conic families**, [conics.md lines 23–31](../X312/conics.md#L23), accepted in that review
"in their existing scope":
- **Degree one or two active.**
  - Independent clock: [27](../../lean-pressure/statements/IndependentClockDimension.md) and
    [28](../../lean-pressure/statements/IndependentClockExclusion.md) use four rows, all at P5 or below.
  - Dependent clock: [X152 D](../X152/algebraic.md) at P4, then `cba99382`. That P5 proof is laid out item by
    item in [X164's review](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests). Items 3, 4 and 6 there
    replace steps where X152 and X151 used P6. They leave the full-speed conic with the quadratic wave.
- **Cubic first.**
  - Option one: the finite Fourier residual of [20](../../lean-pressure/statements/ParticularAlgebraicity.md),
    then X158 L leaves $(n/\omega,m)=(4/3,3),(2,1)$. [X158 C](../X158/conics.md) rejects $4/3$ at P5, and
    [X158 T](../X158/theorem.md) covers constant $k$ (`ad58b373`, necessity part only).
  - Option two: the present [26](../../lean-pressure/statements/CubicFirstExclusion.md), which goes through 24 and
    25's no-first-pair branch.
- **Particular.** [22](../../lean-pressure/statements/ParticularConics.md) (`3a5e47e5`) gives the two particular
  conics. X85 (`121e6f10`) handles constant curvature at P5.
- **Quantifiers.** The reductions are used on smooth identities on an interval, at real Taylor centers or on moving
  subarcs, without analytic continuation: [conics.md line 31](../X312/conics.md#L31).
- **Conclusion needed.** 30 needs constant $k,\tau$ only (then [08](../../lean-pressure/statements/ClosedFrenetCircle.md)).
  Constancy of $\sigma$ and vanishing quartic transport are extras. [31](../../lean-pressure/statements/MagneticTimeAnalytic.md)
  gives analyticity in arclength on the physical axis ([X312 review, errors](../X312/REVIEW.md#errors-and-overstatements)).

**What P5 cannot do.**
- [29's second witness](../../lean-pressure/statements/PressureP6Rigidity.md#witnesses) is a nonconstant P5 solution
  on the line. Its quartic pairs first enter P6. So some P6 input is necessary on the full-speed quadratic conic.
- In [conics.md](../X312/conics.md#elimination-with-exceptional-values-kept), $Q_5[-2]$ and $C_{52}[-2]$ reduce to zero
  modulo the first three equations, so they cannot replace $L$.
- At zero pressure slope, P5 and closure already give a circle (`4211353a`). At nonzero slope, closure with P5
  alone is open (`b99627ae`).

**Build measurements.** M273 records time per Lean module: [modules.tsv](../M273/modules.tsv),
[companions.tsv](../M273/companions.tsv), [cost map §§4, 6](../M273/cost_map.md). Timed-out modules are lower
bounds. M273 has ended: its cost map now rests on a uniform per-module measurement (under review). The brief writer's [first test](brief/level_split.txt) used a
text proxy: does a module's source name a P6 row, the fifth shape or a quintic correction?
- About 40,000 of the 223,000 recorded seconds in the home modules of 20–30 touch P6 rows.
- 31,000 of those are in 25: `ClockDiskInputFiveShape`, `ClockBoundedCheck`, `ClockHarmonicMatchedLast`,
  `ClockProfileSteps` and `FiveCompare`. Four of these timed out, so their times are lower bounds.
- The proxy undercounts 23. By role, 9,660 of its 11,481 seconds are the conic tests with their lower jets; the
  rest is X85's constant-curvature tables.
- The costliest P5 machinery stays on any P5-first route: 13 and 20's corrected rows, 21's mixtures, 25's ordinary
  and mixed poles, 27 and 28.

**The user's remark on $\mathbb R^{2,1}$** (20 Dec): "the flatness of euclidean space also makes sense considering that
there are counterexamples in $\mathbb R^{2,1}$". The user gave no source.
- The one recorded example is [M126 Theorem 2](../M126/lane/result.md#3-theorem-2-the-signature-must-be-used), also
  in [geometric.tex](../../reports/geometric.tex), "Why positivity is necessary". It is a vacuum field on
  $\mathbb R^{2,1}$ with a closed axis and a definite flux Hessian. It is invariant under a Lorentz rotation, so it
  satisfies the analogue of 44's conclusion. What it refutes is the Euclidean step "Killing ⇒ no closed elliptic
  axis". Every identity obtained by differentiation, algebra and integration by parts holds for it after $z\mapsto iz$.
- The brief writer's [second test](brief/lorentz_frame.txt) put X312's first disk metric
  ([frame.md](../X312/frame.md)) on a spacelike axis with timelike binormal. The results:
  - $G=p^2+Y^2$ becomes $Y_L^2-p^2$, with $Y_L=\tau+I-b/K$;
  - $\operatorname{tr}M\ge2$, the source of $A>1$, has no analogue;
  - Riccati's $k^{-2}$ term changes sign. A current-free circle then needs $k=1$ instead of $n=0$, exactly the
    M126 example.
- So in this branch definiteness enters through steps such as "$G=0\Rightarrow p_d=Y=0$" and "$A>1$". A step proved
  by ring identities alone holds verbatim in $\mathbb R^{2,1}$.

**Beside you.** Lane M276 attempts a fresh proof of 30 on the closed-line plateau, which could remove the early-pair
exclusions (24–28). Keep "early pairs excluded" a separate box with its own interface, so that either proof can fill
it.

## What is wanted

`swarm/X313/route.md`:
1. **The route.** List every box from 19 to 30 as kept, changed, new or dropped. For each box give:
   - a statement precise enough to become a companion statement, with its quantifiers (interval, Taylor center or
     moving subarc);
   - its accepted sources (fact, file, lines) and its consumers;
   - a diagram.

   Draft statements for the changed and new boxes go in `swarm/X313/statements/`.
2. **Coverage.** A table that takes every case of today's 29 to a leaf. Cases are split by:
   - first degree;
   - dependent or independent clock;
   - moving or constant curvature;
   - speed and phase;
   - pressure slope zero or not.

   Flag any leaf whose P5 proof uses a P6 consequence anywhere in its sources. That is where the plan stops.
3. **The interface 19 → 29′.** Say what 19 must deliver: all ten rows, or P5 plus projected P6 coefficients on the
   conics. Say which theorem identifies those coefficients from 19's recursion, and how small that evaluation can be.
   Is it the lower shapes with waves plus the unsolved fifth curl, or less?
4. **Ending, local against physical.** For each, give:
   - its inputs;
   - its certificates, with kind and size (resultant degrees and determinant sizes, coefficients needed, boxes and
     their precision, Sturm sequences, Fourier tail bounds);
   - what it needs from closure and 08;
   - what it would cost to certify in Lean.
5. **Cubic first: X158 L against the present passage.** Can 25's no-first-pair branch, stopped at P5, deliver the
   same candidates? Say what each option adds beyond what the route keeps anyway.
6. **Pricing.** One row per box:
   - its mathematical cost (case tree, explicit calculations);
   - the M273 modules it drops, with seconds and lower bounds marked;
   - the new Lean work it needs;
   - where reality or definiteness enters: ring identity, real sign or root, interval, or Fourier estimate.

   The last column prices the certificate and is also the $\mathbb R^{2,1}$ ledger.
7. **Recommendation.** Which ending and which cubic option, the order of implementation for a formalization lane,
   and what to keep until the replacement covers every branch.

**If it works,** R25 gets a definite branch with no general level-six calculation. 23's conic tests, 25's P6
comparisons and 26's final tests are replaced by three projections, or by a pole and a return test, plus the P5
proofs. A formalization lane can start from the statements. `QS.Rigidity` reuses the same route through 30.
Nothing changes about where a counterexample to the equilibrium problem could live, because 44 is proved. The ledger
does show where in this branch an $\mathbb R^{2,1}$ field would be excluded, if the user's counterexamples reach the
definite case.

**If it fails,** say where. Possible places:
- a branch whose P5 proof needs P6 after all;
- a projection that cannot be evaluated without the full fifth shape;
- a pricing in which the new evaluation costs as much as the modules it removes.

Each of these tells R25 to keep 29's interface and aim at certificate formats instead.

## Setup

- Astra xhigh, in the repository (main checkout), cores 8-11, 2 GB, 5 h.
- The lane has the cluster (`rules/LANE.md`, Cluster). A pause for the cluster does not count toward the 5 h.
- No Lean source edits. Read Lean sources as needed to map modules.

## Reading

- [conics.md](../X312/conics.md), [scalar.md](../X312/scalar.md), [jacobi.md](../X312/jacobi.md) and the
  [map's section 6](../X312/math_cost_map.md#6-the-last-resonances-and-where-to-stop-computing).
- The statements [19](../../lean-pressure/statements/PressureRows.md)–[30](../../lean-pressure/statements/DefiniteCircle.md)
  and the [register](../../rounds/R24/formalization/companions.md#the-definite-disk).
- [X164's P5 argument](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests) and
  `swarm/sw facts show cba99382 ad58b373 3a5e47e5 121e6f10 b2332274 dca0c785`.
- [X158 L](../X158/places.md), [C](../X158/conics.md) and [T](../X158/theorem.md).
- [M273's tables](../M273/modules.tsv) and the [first test](brief/level_split.txt).
