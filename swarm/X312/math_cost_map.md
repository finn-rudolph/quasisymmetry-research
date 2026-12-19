# Where a shorter pressure proof would come from

**X312 • R25 • 19 December 2026**  
[Target 44](../../lean-pressure/statements/PressureRigidity.md) • [dependency diagram](../../lean-pressure/DEPENDENCIES.md) • [companion register](../../rounds/R24/formalization/companions.md) • [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex) • [build measurements](../M273/cost_map.md)

**Recommendation.** Change the question at 30 first. The proof spends much of its effort showing that even a *local* disk with prescribed finite jets and no spatial closing condition must have constant axis data. On the actual closed axis, the first two transported waves can occur only in a filling of closed magnetic lines. Use the whole filling in that case. In parallel there is a lower-risk cut. Classify just through P5, project the last equations only on the surviving conics, and stop as soon as the axis is a circle. I give tests of both the opportunity and the limits below.

## Reading the ranking

This is a **heuristic ordering of mathematical difficulty**. I charge for different explanations needed on separate strata, coefficients that must be obtained or checked explicitly, exceptional tests left without an explanation, and long estimates. A single invariant that replaces a dozen tests counts as one idea even if its implementation is lengthy. I charge a shared argument once and say where the extra branches enter. A witness forces *some* additional information at a specified interface. No witness gives a lower bound on the length of every possible proof. In particular a formal disk is not an equilibrium.

The table covers **all 44**. The first six rows are where I would expect the largest costs to survive a faithful rewrite of the current route. Rows 4–8 are closer calls. Test order and size, exceptional loci and failed alternatives are in the sections below and in the linked mathematical appendices. New deductions here are **CLAIM, internally checked**, including when the accompanying computation is **exact**. “Accepted” refers to the indicated repository review, with its scope. Prospective routes beyond the stated tests are heuristic.

| Rank | Argument, current companions | What takes the work | M273 home seconds by number |
|---|---|---|---|
| 1 | [Dependent clock, 24–26](clock.md), part of 29 | At the **same pole** as a wave, modes can dominate, cancel each other, stay finite or grow with the spin. Separate local lifts, exceptional real conics and a last forced resonance. | 24 507 · 25 71,261 · 26 23 |
| 2 | Shared algebraicity of 20 and 13, first part of [27](independent.md) | Compactify a differential system, bound invariant directions, then rule out surfaces, singular normal graphs and fast points. Tiny residuals at quite high orders do the final work. | 20 73,773 · 13 136,217 · 27 2,080 |
| 3 | Particular poles and conics, 21–22, plus the distinct part of [13](transverse.md) | Repeated signed balances and resonances at several different divisors. A bounded-spin conclusion alone leaves movable branch points. | 21 15,464 · 22 40 · 13 above |
| 4 | [Independent curvature and clock, 27–28](independent.md) after dimension reduction | Two successive places, derivatives in the extra coordinate, log terms, four limiting speeds and two polarizations. | 27 above · 28 58 |
| 5 | Rank-one binormal kernel, 14–15 | Mixed case needs its own dimension and pole proof. Pure case needs periodic moments, a moving curve and an estimate on an actual smooth slice. | both unmeasured |
| 6 | [Last conic equations, 23](conics.md), also the end of 25 | Long lifts followed by exceptional quartic solvability tests. Large savings appear available here. | 23 7,964 · 25 above |
| 7 | Local rotation and joining, especially 39 and 34, within 31–40 | Flat jets need an open tube. Degenerate levels, unbounded modes and zero pairing defeat naive unique continuation. | all unmeasured |
| 8 | From geometry to rows, 19, with 12, 17–18 | A triangular recursion with a late compatibility, profile and mean terms, angular gauges and very large differentiated expressions. | all unmeasured |
| 9 | Zero Hessian, 09–11, also the moments in 15 | The periodic ending is short. Excluding a nonconstant cubic forcing is the real work. | all unmeasured |
| 10 | Extension and flatness, 05–07 | Smooth return map and divisibility at a possibly flat primitive. Two useful general arguments already do most of it. | all unmeasured |
| 11 | 01–04, 08, 16, 29–30, 41–44 beyond their inputs | Periods, action, defect, maximum, fixed Frenet vector, assembly, topology and a scalar profile. | 16 7 · 42 10 · others unmeasured |

**Build crosswalk.** I use the [home column](../M273/companions.tsv), [M273 §4](../M273/cost_map.md), for each companion in every section. These times overlap, especially 13 and 20. They must not be added. Zero means no measured cost here. In the cited snapshot just 504 of 4,311 records carry times, with 229,737 s in the top closure. The [first test](brief/first_test.txt) uses a different aggregation. An imported definition can place the same large calculation under several statements without a mathematical dependence. The striking discrepancies are 28, 14–15, 19 and 34/39. At 13, the large build also includes the price of expanding the very same rows in different coordinates.

**Use by the new theorem.** Every row through 41 is on [X186's present path](../X186/REVIEW.md) to rotation on the inner solid, including all three Hessian ranks. An everywhere varying hypothesis is available **there**. Vanishing pressure derivative, vanishing angular coefficient, and a flat transverse invariant still have to be allowed. The extra collar argument reuses regular continuation. The public clauses of 44 beyond rotation require separate treatment, discussed at the end. See also [the R25 aim](../../rounds/R25/aim.md) for what can change. Only the pressure statement and its witness are frozen.

## Where the proof asks for more than it consumes

Let $l$ be arclength, $D=d/dl$, $k>0$ curvature, $\tau$ torsion and $\sigma$ the tilt of the first disk ellipse. The pressure argument first makes a circle action by translations in joint angles and extends it over the axis. The primitive of its contraction with the magnetic flux form has transverse Hessian of rank 0, 1 or 2. Each branch has to deliver **a spatial circle**. Once it has that, the same formal, local and continuation arguments apply. No branch has to classify all possible profiles. At 30, constant $k,\tau$ suffice by 08. In particular 30 has no use for the full list of forbidden waves, or even constancy of $\sigma$, if one can get the circle directly.

Two qualifications to the starting brief matter.

* **There is analyticity in arclength for the physical consumer.** Apply [31](../../lean-pressure/statements/MagneticTimeAnalytic.md) earlier to the axis trajectory and its first spatial variation. By 04 and 05 speed is constant and $k>0$, so $k,\tau$ are analytic in $l$. The first-order Riccati equation with these coefficients makes $\sigma$ analytic too. Alternatively transport the transverse Hessian of the first integral by the first variation and read its mixed entry, as in [X162, last paragraph](../X162/disk.md). This gives ordinary analytic axis germs at 30. It gives neither transverse analyticity of the field nor algebraicity over a clock. Abstract 29 still applies on a smooth interval, where taking real formal Taylor series in 24–25 is legitimate and taking a fraction field of arbitrary smooth germs would be unsafe.
* **A nonperiodic control in 13 tests fewer equations.** It satisfies two rows and already misses $R_{30}$ by $2/K$. Periodicity makes the existing ending inexpensive. [An exact test of the remaining possibilities](transverse.md) suggests it can be removed entirely *at the full six-row interface*. By contrast the local counterexample for the two moments of 10 really does satisfy those equations.

### What changes if we keep the filling

For a definite Hessian choose a signed primitive, Morse disk and normalized area. The homogeneous part of radial transport is the symmetry defect potential times a known factor. On every small circle each Fourier component is an eigenfunction of the constant angular transport operator. A nonzero Taylor component persists on **every** sufficiently small circle, fixing a rational slope by continuity. The first two possibilities have angular indices one and two and require denominators dividing those indices. This is a whole interval of rational transform, not just a resonance of an isolated torus. It includes the case of constant pressure.

[The M189 review](../M189/REVIEW.md#open-questions-and-next-steps) gives a sharper global alternative for **analytic fields**. Rank at most one or one nonclosed field line forces $h=r_h=0$ ([a0ec4287](../../knowledge/graph/a0ec4287.md)). It explicitly leaves the all-closed definite case and the [smooth flat-primitive problem](../../knowledge/graph/d6b9fd70.md). Do not apply analytic continuation from a nonresonant annulus in the smooth theorem. Nor can one prescribe a flux-function multiplier while proving it. The force-free conclusion of 43 is downstream.

There are two smaller targets for a new argument.

1. For a closed-line definite filling, rule out the first and second transported pairs when the axis is moving. Both independent-clock and much of dependent-clock analysis disappear. Even forbidding just the first pair has value. The [one-point criterion](../../knowledge/graph/46338eb0.md) uses $\chi=B\cdot(\nabla F\times\nabla\lambda)$ and $D\chi$ on the axis. Its data are $2a,-2nb$ for the first sinusoid. A common zero is equivalent to rotation **after using the other exclusions**. This criterion does not independently remove them.
2. Prove a single high-contact point on the moving data. The [eight-state flow](../../knowledge/graph/6b5184aa.md) has determinant $-8G/3$ off $G=0$. On a real analytic particular arc with $Q=C_{32}=0$, $k',\sigma'=O(l^4)$ at one point suffice. The filling test allowing transport uses order six. A periodic extremum supplies far less than this and usually in only one coordinate. The achievement here is finite determinacy **given** contact. The missing step is to force it.

### Tests any such proposal has to pass

| Available information | Verified limit of the inference |
|---|---|
| P4 and spatial closure | [bec5ac7b](../../knowledge/graph/bec5ac7b.md) has embedded nonplanar closed P4 controls for all sufficiently large $m$, first wave with $w=m$ and nonzero slope or second with $w=m/2$ and vanishing pressure jets. A bare closed-curve inequality on these data cannot suffice. |
| Four rows of 28 at dependent clock | The witness in [28](../../lean-pressure/statements/IndependentClockExclusion.md) has first and cubic amplitudes, $A^2=5308912/2419885$, and fails the additional $C_{42},Q_4$ tests. The witness of 27 with independent $k,\sigma$ tests Riccati alone. |
| P5 and periodic functions of arclength | [X164](../X164/REVIEW.md) has two moving matched conics with $g_{\rm ax}n=1/2$, zero pressure slope and nonzero next coefficient. The intrinsic data are periodic on the whole line. A new periodic identity using only P5 would have to vanish on them. |
| P5 and actual closing at zero slope | [4211353a](../../knowledge/graph/4211353a.md), [ad58b373](../../knowledge/graph/ad58b373.md) and [3a5e47e5](../../knowledge/graph/3a5e47e5.md) separate local examples from space curves. At zero slope the four moving candidates fail closure. With both first pressure jets zero there is already local rigidity. The cubic-first exception at positive slope and the particular half-speed family also fail closure. |
| P5 at general slope | [b99627ae](../../knowledge/graph/b99627ae.md) remains open. There are genuine particular analytic P5 data at nonzero slope. Closing the full-speed particular and quadratic conics is a spatial monodromy problem. Meeting normal lines alone is insufficient without coincidence or a rational angle condition. |
| P6, or a suitable projection of P6 | The current route is local. [The conic tests below](conics.md) support using less of that level. They do not prove that the physical theorem needs it. |


