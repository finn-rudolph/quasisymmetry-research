# Stress test at a precession reversal

## Protocol

This is a follow-up chosen **after** the first [design comparison](redesign.md) but **before** evaluating drift angles in the new fields. The earlier objectives, budgets, bands and tests stand. Two problems motivate the extra test.

1. The favorable ranking for a specific radial drift did not extend to all pitches. [Precession (2)](precession.md#1-a-bounded-angle-and-its-near-symmetry-limit) gives a new leading score for a different, established objective of [Velasco et al. (2021), (14), (20)](https://arxiv.org/pdf/2106.05697#page=9). It can rank the proposals differently, especially near one pitch.
2. Three first-order constraints on an actual finite change allow second-order violations. On the base grid the largest QH transform deviation was comparable to the starting difference between axis and edge. It need not be a large change in shear, but this warrants a restoration test.

Use the same two initial vacuum fields, source subspace and normalizations. For precession use the extended band in turning strength, $[.09,.91]$ and the same core flux normalization. Require one simple reversal on each angular label for the test here. Report failure of this assumption. Verify the action derivatives by solving additional tori at neighboring physical flux and differencing the physical action at fixed lift of $\alpha$ and fixed turning field. Compare on the four held radii, with equal weights in the mean of $\mathcal G_2$ in [precession (1)](precession.md#1-a-bounded-angle-and-its-near-symmetry-limit). Evaluate the reversal estimate using the fresh signed spectra, transforms and radial derivatives. Also check the sensitivity to one more field period in the lift and to a global pitch rule that does not locate the reversal.

**Selection.** On the completed six proposals per budget and field of the primary test, compare each choice's score with direct $\mathcal G_2$. Include the actual reversal estimate as a way of selecting among these proposals. The reversal is located in a projected well to make the estimate, in the true well separately for each label to test it. Sampling the full pitch band independently of the labels need not resolve it. Keep track of the absolute-angle metric also. Neither objective measures losses.

**New optimization.** Test the **larger** budget on each field because it gave larger differences in the first redesign test. Fit the reversal score on the same three training radii. Use the fine derivatives of the original signed spectra and freeze all other inputs for this step. Try minimizing this convex score alone, then again with two constraints. Cap the predicted two-term RMS $E$ and the predicted interior-band response RMS separately at 110% of their values for the original joint proposal. These limits apply to the linearized step. This tolerance is a chosen experiment, not a consequence of any no-go result. Do not fit the caps to withheld results. Recompute all scores on new surfaces and compare to optimizing $E$, the interior response or the joint objective. A useful further term should improve the direct angle objective at a reasonable cost in the other scores. An isolated cancellation at the training pitches need not transfer.

**Restoration.** Also test the finite steps with the three equality constraints enforced in the nonlinear field. Use the linearized tangent step direction, with a correction in the original three normal directions. Keep its full length fixed by shortening the tangential part. This is a test of sensitivity to constraints. It need not solve the full nonlinear optimization. If a restoration fails, report it. The held radii and direct drift angle play no role in the correction.


## Computation

[precession.py](precession.py) and [C integrals](precession.c) use the tensor spectra of the three different drives $B$, $KB$ and $\partial_s B|_{\alpha,\phi}$ along each line. The last one uses [precession (3)](precession.md#radial-derivative-and-label-convention), the derivative of the torus fit including Boozer phase and the actual shear in [trace.py](trace.py). Divide strengths and their derivatives by the **same** central $B_{00}$. The turning fields move correspondingly for the integration. The check by differencing the action instead uses exactly the same physical turning fields at the other radii, includes $1/(B_{00}|w|)$, and changes $u$ to $uw/w_{\rm new}$ to keep $\alpha$ fixed.

For the estimate, use [precession (4)](precession.md#radial-derivative-and-label-convention) on the projected well and look for one change of sign on 40 equal subintervals. Use Brent's method there, compare two centered four-point slope estimates with pitch steps 0.0004 and 0.0002, and evaluate the response at the root. Integrate its absolute first variation over 8192 equally spaced labels per period, checking 4096 too. For the direct reference compute the true drives in the actual wells and scan for a separate sign change in each label. Use 33 bisections, then split at each line's own zero and grade each side from there to its band edge by powers of two. Use Gauss quadrature on each panel, down to the stated smallest panel. Check the same integral by a global unsplit Gauss rule with no information about the zero. A count of sign changes on a grid is not a proof that all zeros were found.

| Grid | Labels, shift in steps | Line panels | Nodes per half bounce | Pitch scan intervals | Minimum panel / side | Gauss per panel | Global rules |
|---|---|---:|---:|---:|---:|---:|---:|
| Small | 192, .27 | 2048 | 448 | 24 | $2^{-18}$ | 6 | 24, 48 |
| Base | 192, .25 | 3072 | 640 | 40 | $2^{-21}$ | 8 | 48, 96 |
| Fine | 320, .413 | 4096 | 896 | 64 | $2^{-24}$ | 12 | 96, 192 |

[reversal_design.py](reversal_design.py) uses the same 29-dimensional tangent nullspace and original trust ball as **all** six first steps. Store the absolute-response integrand at 1024 or 2048 midpoint phases in each of the three training rings. Normalize by the original mean. Smooth each absolute value as $\sqrt{x^2+\mu^2}$ and solve the convex problem by SLSQP with $\mu$ decreasing from $10^{-2}$ to $10^{-4}$. This is a numerical optimization. To estimate suboptimality, scale the ball to radius one, let $L$ be the smoothed objective plus nonnegative multipliers times the active convex constraints $g_i\le0$, and $d=\nabla L(x)$ at the proposed point. For any feasible $y$, the unsmoothed objective at $y$ is at least
$$
 L(x)-d\cdot x-\|d\|-\mu .
$$
This follows by convexity and the uniform smoothing error, independently of the solver's stopping criterion. Use nonnegative least squares for the multipliers. The test is subject to floating-point errors. The restoration uses a three-dimensional secant update with the original Jacobian as initial guess, changing the normal component and shrinking the tangent component to retain length.


## Constraint and derivative checks

**Numerical CLAIM**, float64. [Small check](precession_check_small.txt) at $s=.41$ on the two starting fields, [fine check](precession_check_fine.txt) also on the two larger response steps. In the fine comparison with direct centered action differences at flux step $10^{-4}$, the relative norm discrepancy in the radial derivative was below $4.3\,10^{-8}$, and for the label derivative at step $2\,10^{-6}$ below $6.0\,10^{-7}$.

[Base](reversal_steps.json) and [fine](reversal_steps_fine.json) proposals, [restored](restored_steps.json), [audit](reversal_steps_summary.txt). The four optimized reversal steps had final estimated objective gaps below $10^{-4}$ of their initial mean score. Their largest relative change in the field norm upon doubling the label count and changing quadrature was $0.000627$. The capped solutions reached both predicted caps. The free reversal solutions had predicted $E$ and response respectively 3.18 and 2.81 times joint in QA0, 2.01 and 2.35 in QH0. This is a warning against targeting one pitch alone. Across these four proposals and the six large-budget $E$, response and joint proposals, restoration changed the field steps by at most 0.472% relative to their lengths. The three absolute residuals were at most $(8.1\,10^{-13},3.3\,10^{-12},3.2\,10^{-12})$ in the numerical solver.

To reproduce from [the fine redesign and cache](redesign.md), run from the repository root

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/precession.py --s .41 --fd --out precession_check_small.json
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/precession.py --grid fine --fine --s .41 --fd --names response --budget 2 --out precession_check_fine.json
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/reversal_design.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/reversal_design.py --grid fine --labels 2048 --out reversal_steps_fine.json
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/reversal_design.py --restore reversal_steps_fine --grid fine --labels 2048 --out restored_steps.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/step_audit.py reversal_steps reversal_steps_fine --restore restored_steps
~~~

## Primary comparison on the four withheld radii

**Numerical CLAIM**, [base](precession_primary.json), [fine](precession_primary_fine.json), [audit](precession_primary_check.txt). This uses the two original fields and their 24 primary redesigns **before** restoration. Each of 104 ring calculations passed the one-reversal scan. In projected wells the crossings were at fractional heights $.84167$–$.86224$ in QA0 and $.82389$–$.82527$ in QH0, close to the upper end of the original drift training band. True crossings on individual lines differed from these values by as much as .00542 and .02441 respectively. The size of this displacement alone would make a single narrow quadrature panel at the projected root risky.

| Fine, 52 surfaces per family | QA0 | QH0 |
|---|---:|---:|
| Median absolute relative error in $\mathcal G_2$, global 96 pitch points | 71.3% | 20.4% |
| Same, 192 pitch points | 50.3% | 6.35% |
| Maximum, 192 points | 702% | 85.5% |
| Median absolute relative error, reversal estimate | 0.91% | 1.84% |
| Maximum, reversal estimate | 3.35% | 7.41% |

Errors above are against the resolved calculation, which changed by at most $1.03\,10^{-4}$ relatively per ring and $3.42\,10^{-5}$ in the four-ring mean upon refinement. The extra-period lift altered the squared angle by less than $4\,10^{-10}$ relatively here. Agreement of standard quadrature on *other* integrals is insufficient. Even with these large angle discrepancies the global 192-point rule agreed to $4.52\,10^{-5}$ relatively in radial drift RMS or better. The wider drift RMS from panels concentrated near the reversal was itself less accurate on the coarse grid than the dedicated [drift calculation](redesign.md#results). Use the dedicated calculation for that comparison.

Of the six primary proposals per field and budget, the reversal estimate correctly selected the lowest resolved $\mathcal G_2$ in **all four** decisions. In QA0 both were the two-term step. In QH0 the small-budget winner was the half-derivative step, the large-budget winner the diagonal response step. Choosing by middle-band drift instead cost 3.49%, 60.4%, 6.54%, 73.9% respectively above those minima. In particular the last number is against the **diagonal** winner. Against the two-term QH0 step at the larger budget the cost was 49.6%. The absolute-angle and squared-angle choices differed in one of the four trials. These observations are for a specified near-symmetry regime and the specified line and pitch measures.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3400 swarm/sw run X166 -u swarm/X166/precession.py --grid base --names E strength half diag response joint --out precession_primary.json
SW_THREADS=4 SW_TIMEOUT=3400 swarm/sw run X166 -u swarm/X166/precession.py --grid fine --fine --names E strength half diag response joint --out precession_primary_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/precession_audit.py precession_primary_fine --base precession_primary
~~~

## Further comparisons

Use the same protocol first for the two extra large-budget reversal steps, then for the nonlinear restorations of eight steps per field, including [tip](tip.md) and [range](transfer.md). To reproduce the post-restoration tests first make [the combined file](transfer.md#new-steps).

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/precession.py --grid base --steps reversal_steps_fine --skip-zero --budget 2 --names root capped --out precession_new.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/precession.py --grid fine --fine --steps reversal_steps_fine --skip-zero --budget 2 --names root capped --out precession_new_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/precession_audit.py precession_primary_fine precession_new_fine --base precession_primary precession_new
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/precession.py --grid base --steps all_restored --skip-zero --budget 2 --names E response joint root capped tip tipcap range --out precession_restore.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/precession.py --grid fine --fine --steps all_restored --skip-zero --budget 2 --names E response joint root capped tip tipcap range --out precession_restore_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/precession_audit.py precession_restore_fine --restore --origin precession_primary_fine --base precession_restore --old precession_primary_fine precession_new_fine
~~~

### What happened to the reversal-optimized steps?

**Numerical CLAIM** before nonlinear restoration. [Base](precession_new.json), [fine](precession_new_fine.json), [audit of all 30 fields](precession_total_summary.txt). The four-ring means of $\mathcal G_2$ for these steps changed by at most .064% under the same refinement. The table gives ratios to the joint step at the large budget, using the resolved test at the four withheld radii.

| Field and reversal step | $\mathcal G_2$ | $\mathcal G_1$ | $E$ | Middle radial RMS |
|---|---:|---:|---:|---:|
| QA0 alone | .1465 | 1.1518 | 3.136 | 2.812 |
| QA0 with caps | .3838 | .6716 | 1.097 | 1.094 |
| QH0 alone | .1850 | .9038 | 2.016 | 2.349 |
| QH0 with caps | .2568 | .6076 | 1.106 | 1.117 |

The estimate and direct squared-angle integral selected the same winner among the eight proposals here, reversal alone. Both fields favored capped reversal for the **absolute** angle. The distinction matters even for the angle proxy. The free QA0 step increased the absolute angle over joint. Also, the estimate itself was only .538 of the true four-surface squared angle on QA0 and .746 on QH0 for the free reversal steps, versus .983 and .929 with caps. The largest single-surface relative error in the estimate increased to 58.4% in the extended comparison. Optimizing a leading term can make previously small omissions important. The predicted caps did not strictly hold on the QH0 test radii.

### After restoring the three constraints

**Numerical CLAIM.** [Base](precession_restore.json), [fine](precession_restore_fine.json), [audit](precession_restore_summary.txt). These are the same 16 restored fields as the eight proposals per family in [the launch test](transfer.md). Use four withheld tori per field for the table, always dividing by the corresponding restored joint step. The last column is radial drift RMS in the entire 9–91% band.

| Field and proposal | $\mathcal G_2$ | $\mathcal G_1$ | $E$ | Middle radial RMS | Wider radial RMS |
|---|---:|---:|---:|---:|---:|
| QA0 reversal | .147 | 1.153 | 3.138 | 2.814 | 2.880 |
| QA0 capped reversal | .384 | .671 | 1.097 | 1.094 | 1.099 |
| QA0 tip | .774 | .878 | 2.147 | 1.409 | 1.590 |
| QA0 capped tip | .749 | .829 | 1.100 | 1.065 | 1.087 |
| QA0 capped range | .811 | .868 | 1.098 | 1.029 | 1.052 |
| QH0 reversal | .093 | .805 | 2.016 | 2.333 | 2.101 |
| QH0 capped reversal | .287 | .592 | 1.094 | 1.069 | 1.024 |
| QH0 tip | .881 | .915 | 1.360 | 1.550 | 1.613 |
| QH0 capped tip | .914 | .922 | 1.105 | 1.108 | 1.202 |
| QH0 capped range | .871 | .910 | 1.109 | .996 | 1.014 |

The two-term, response and joint steps are also in the [audit](precession_restore_summary.txt). As before, the reversal estimate and actual squared angle picked the free reversal step and the absolute angle picked the capped version in both families. The estimate ordered all 28 pairs correctly per family for $\mathcal G_2$, despite having a ratio to the true value of only .539 and .540 at the free minima. **Ordering and forecasting the actual value are different tests.** Neither winner was the choice favored by the 32-bounce measurements.

Across the ten fields matched to the uncorrected calculations, the most sensitive four-ring squared angle was free reversal in QH0. It declined from $1.3643\,10^{-5}$ to $7.4552\,10^{-6}$ on restoring the equalities, a decrease of about 45%. Equivalently the uncorrected value was 83% above the corrected one. Maximum relative differences of uncorrected over corrected four-ring $E$ and middle radial RMS were 1.70% and 7.73% respectively. The correction is small in the source-step norm and can matter greatly near a cancellation.

On all 16 corrected proposals the maximum errors in the three restored parameters from recomputing the fields were below $8.1\,10^{-13}$ in axis position and $10^{-11}$ in each transform. Four-surface aggregates on refinement changed by at most .058% for $\mathcal G_2$, .55% for $\mathcal G_1$, $5\,10^{-9}$ relatively for the middle drift and $2\,10^{-10}$ for $E$. The wider radial RMS from the graded panels was less accurate, up to .82% relative change and up to .157% relative discrepancy per surface on the fine grid against global quadrature. Give little weight to small margins in that last column.
