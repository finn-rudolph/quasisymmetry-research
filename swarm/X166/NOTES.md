STATUS 11:40 | now: improving the target correction | since last: CLAIM field-only screen selected four of four RMS winners on three grids, flux moment in target.md fixes helicity blindness, area.md includes order-three return resonance for volumes | next: check section formula and compare to waveform fit

# X166 · design review

Started 10:08 EST, wrap before 15:08 EST. Read [brief](BRIEF.md) and [note](BRIEF_NOTES.md). No inbox at 10:09. No cluster request or runs. Deliver a designer-facing result with precise primary citations, evidence levels, limits, and prioritized tests. X165 handles proof structure separately.

## Starting points

- [R22](../../rounds/R22/RESULTS.md), [synthesis](../X162/proof.md) and [supplement](../X162/force_free.md) concern exact angular Boozer symmetry on every regular torus of a smooth scalar-pressure MHD solid, including vacuum and general force free. Use the accepted reviews to grade them. [X161](../X161/theorem.md) closes an exceptional transported mode, with a nonzero formal obstruction coefficient. No design tolerance has yet been derived from it.
- [R21](../../rounds/R21/RESULTS.md) gives a useful test of the distinction between exact angular symmetry, two-term diagnostics, and performance. All displayed examples have closed lines and no shear. Check the resonant and transverse cases separately. Also check how much follows for an interior shell and for two targeted radii.
- First compare actual functionals and performance claims with their published equations. Then test for rigorous intermediate statements linking exact results to continuous or sampled residuals, and identify what would be needed for a usable bound.

## 10:14

Read [10:12 request](INBOX.md). Answer explicitly whether these results motivate any new optimization metrics, how to compute and test them versus existing objectives. Use three pieces, sorted by engineering value after checking.

1. The unsplit Landreman–Paul (2022) Eq. (1) is exactly minus the helical derivative of log strength before squaring. With true flux-surface weight the squared norm is the angular Parseval energy of K(1/B) divided by the energy of 1/B. This includes phase resonance. A divided coefficient test is different there. Compare Rodríguez–Paul–Bhattacharjee (2022) Eqs. (2.7–8), (3.1–2) and their empirical study. Check LP results Figs. 4/6, finite pressure, coil and transport literature.
2. Proposed finite-order CLAIM from X151, X158, X159, X162, X164. On a fixed smooth toroidal-flux Boozer disk with nonzero axial speed, symmetry of strength through degree 5 should force a circle, constant tilt, QA, and current. Degree 4 suffices in vacuum or away from low denominators. A finite jet cannot force a plateau. If a quadratic addition is active, j2 vanishes by transport but j4 might not. The P5 matched geometry makes its first metric a rotation of a constant matrix. Absorb j4 via I6 and a transported mode-2 quartic, then use X159. Check these changes and the exact scope of P5. Test radial power with three Gauss points in normalized flux and nested cores. Energy sees parity, no need to transport angle origins between tori. Determine usefulness for finding unresolved cancellation.
3. Independently, the pressure equation ties each Fourier component of inverse-squared strength to parallel current variation. Derive a conditional LP bound and a check for excessive current or missed resonant Fourier content. Compare existing Pfirsch–Schlüter theory. The design assumption of a current budget is extra. Try a genuine close-to-symmetric vacuum sequence to rule out a universal error floor.

## 10:20

Inbox unchanged. [core.md](core.md) has the finite-order deduction, including nonzero shear, a zero-speed case using X156 at physical degree three, and an explicit harmonic counterexample to a gap or a uniform onset order on the circular zero-transform QA exception. **CLAIM** pending referee. The two changes of hypothesis most worth checking are (i) X164 P5 gives the matched quadratic geometry allowing a replacement of the free j4 at P6 and (ii) the cubic of Tf suffices for both X156 moments. The conic correction, metric identities and Gauss constants pass [exact checks](check.txt) from [check.py](check.py) via the command in core.md. No unfinished run.

Found [M13](../M13/result.md) spectra and harmonic source data from the precise QA and QH neighborhood. The reported powers mix reoptimization and changing size. Plan a numerical pilot on fixed fields with an explicit distinction between a true flux radius and a geometric launch coordinate. Check radial derivative or interpolation against evaluations held out of the diagnostic and report limitations. No claim of an error threshold or of confinement control.

## 10:44

Inbox unchanged. [diagnostics.md](diagnostics.md) derives the exact interpretation of the Landreman–Paul surface RMS, a three-point disk fit and scalar Gauss or right Radau tests, and an imposed-current-budget bound near resonance. [helicity.md](helicity.md) gives a finite-radius winding lower bound and a conditional leading bound depending only on axis, elongation cap and target. CLAIM with [exact identities](check.txt). The winding and pressure tests complement R22. Neither needs its high-order argument.

[Pilot](pilot.md), completed [paired runs](pilot.txt) and [winding controls](winding.txt), float64 numerical CLAIM. Eight related vacuum fields, two resolutions, true section flux. The disk fit at three indicated Gauss nodes improves six inner profiles over a scalar quadratic. The worst sample peak estimate is low by 6.47%. Every tested peak is at an endpoint, so direct endpoint checks win on simplicity here. High modes of a tiny residual can dominate its derivative norm. Two small preliminary files retained to document this truncation issue after a routine cleanup command was denied. All jobs finished. No cluster request.

Next compare design decisions in a small fixed-flux set of exact source-field mixtures. The radial RMS, peak and integrated spectrum ask different questions. A useful conclusion may be that direct sampling suffices. Then write result.md with the designer's decision first, precise literature citations, status of R21/R22, rankings and remaining limits. Review in particular the validity of the order transfer and the zero-speed moment inputs.

## 11:22

Inbox unchanged. [Practice](practice.md) gathers published definitions and results, with primary sources. [Decision trial](decision.md) and [plot](selection.png) from two finished resolutions, float64 CLAIM. Over 68 related fixed-flux vacuum designs, minimizing a radial mean vs a peak changes the choice on all four paths. Direct edge scores recover all four sampled peak optima. A finite-jet fit recovered those choices here, with no benefit over the simpler check.

**Main new CLAIM** in [tracing](tracing.md). The vacuum potential flow and the first variations of reciprocal strength give a two-parameter least-squares residual, bounded by the unsplit two-term error on a true torus. Five observations through two turns suffice to transfer R22 P5 to a uniform fourth-order asymptotic lower bound on three distinct fixed-flux fractions. Hypotheses include a bounded field bounded away from zero on an axis tube of controlled size, axis length bounds, and a linear return trace in a compact subset of the elliptic interval excluding the third root resonance. Neither uniform disk estimates nor a foliation between the tori are needed. [Strength](strength.md) adapts the proof to strength itself and individual Fourier amplitudes with extra shape control. Limits include no evaluated constant, no claim of sharpness, and no inference of a confinement threshold. Review these arguments before relying on them.

[Trajectory controls](lsfit.md) and two finished resolutions, float64 CLAIM. Good retention on 24 tori for matched targets, severe loss for the wrong target, as expected from target blindness. Direct flow checked on four examples. Next test ranking on the design paths and a field-only surrogate with linear-axis launch points and no fit of the candidate tori. Finish result.md and recheck scope of all theoretical links. No active jobs or cluster requests.


## 11:40

Inbox unchanged. [Fitted-edge trial](lsfit.md#choosing-a-design-on-the-four-paths) and [physical section trial](prescreen.md), **numerical CLAIM**. The two-turn trajectory fit on a nominal launch ellipse from the linear axis alone picked the best flux RMS choices on all four 17-point paths. For the peak it picked three optima and one neighbor with a 0.256% penalty. Three resolutions, final shifted by half a launch step. This is a screen only. The proxy can overstate true errors by 16% or more. The direct extrapolation of the linearized tangent failed.

[Target correction](target.md), **CLAIM** by a section flux moment and pair winding or an admissible transform interval. The latter retained at least 94.7% of the deliberately wrong-target error on eight fitted cores. Tiny matched errors can be overwhelmed by pair quadrature errors. Placement on approximate ellipses can be even worse. [Area tests](area.md) extend the uniform fourth-order estimate to the order-three return resonance for filled volumes with a disk of known inclusion via ten weak flux moments. All computations finished. No cluster jobs.

Next improve the weighted transform from field data with a return-map action identity using only the section boundary. For $P$ the geometric return after $h$ turns and $\lambda$ a section area primitive, set $A(x)$ to the integral of $\lambda$ along the lifted boundary arc from $x$ to $Px$. Then $(2\pi\psi_c)^2 h\bar\iota=\oint A\lambda-\int P^*\lambda\wedge\lambda$ follows from integrating $dS=P^*\lambda-\lambda$. Check the sign, marking and numerical feasibility. Compare with fitting helical harmonics along the same short signals, related to the earlier M5/M13 optimizations. Then finish designer-facing result.md and perform technical review of the evidence, especially P5, the X156 moments and possible sampling gaps.

