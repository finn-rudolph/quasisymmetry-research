# One constrained design step from each of two starting fields

## Protocol before redesign

The aim is to ask a harder question than [choosing among 17 candidates](bounce.md). If each metric is allowed to change a vacuum field under the **same** local constraints, which one reduces the actual pitch-band drift at other radii? I draw the signs, band and candidate scores from the earlier tests. I use the two **original Neumann fits** QA0 and QH0 from [the pilot](pilot.md#inputs). They were not on the paths A–D, although they share their ancestry. These are still harmonic source fields in cores of those configurations. There is no coil construction or test of losses.

**What may vary.** Keep the positions of the external sources, period count, symmetries, circulation, target helicity and physical core toroidal flux fixed. On the original core's outer torus sample the field at 16 equally spaced starting angles and 24 midpoint longitudes per half period along the lines from them. Map changes of the independent source strengths to the Cartesian field changes there, scaled by the **original** local field magnitude and by the square root of the number of points. Keep the leading right singular directions, divided by their singular values. Thus the Euclidean trust radius in this subspace is exactly the sampled RMS vector change relative to the original field. It is neither a machine tolerance nor a norm on the moving torus.

**Comparison.** Train on the three fractions $s=.25,.60,.90$, equally weighted in squared score, for interior fractional well height $q\in[.15,.85]$. Use an origin and signed harmonics as in [the path study](bounce.md). Fit a new axis and tori for all perturbations. Compare the normalized off-line strength RMS, the reciprocal derivative residual $E$, the half-derivative score, the diagonal response, the full coherent response and a joint objective with equal weights on the **squared** response and $E$ divided by their respective starting squares. Freeze the response kernel at each unperturbed torus for the step. Use the same derivatives of the signed spectra and constraints for every score.

**Constraints.** Impose zero first-order change of the axis crossing radius at longitude zero and of the transform on the axis and at the fixed core edge. Test two field-change budgets proportional to the initial normalized off-line strength RMS. Solve each linearized least-squares problem over the intersection of that nullspace with the corresponding ball. Do not change the objective weights, take a line search or reoptimize after inspecting the check surfaces. This allows actual nonlinear constraint errors. Report them.

**Evaluation.** Solve each proposed finite perturbation. In addition to the training radii use $s=.185,.41,.74,.98$ with equal weights. Recompute the exact local nonlinear bounce integrals in the truncated angular data. On the latter four radii use the training band and a broader band $q\in[.09,.91]$, tracking the outer portions separately as a test of generalization to pitches excluded in training. Compare drift, symmetry and constraint changes. These are validation radii for the **step**, with initial field regularity checked first. None of the fields is independent of development choices. Report any loss of the simple-well guards and solver failures. Repeat with tighter numerical settings.


## Numerical choices

[Initial guard and source basis checks](design_input.txt), [code](design_input.py). The larger pitch range passed at all 14 starting surfaces using the same $\pi/8$ guards as in [bounce](bounce.md). The tightest normalized gap was about 0.00558 on QH0 at $s=.185$. If a perturbed field fails this sufficient check, also try $\pi/10,\pi/12,\pi/16$ and require at least one valid pair of inner and outer guards for that band. Otherwise declare it ineligible. The matrix of source responses agrees with the explicit evaluator to better than $3\,10^{-13}$ absolute in field components on those starting samples.

Take **32** directions per field, leaving 29 directions after the three linear constraints. Radius equals 0.5 or 2 times the unperturbed training strength RMS in the convention above. Thus these are two alternative one-step budgets, with the same source space for all six criteria. Check the field-change norm also on $31\times47$ starts and longitudes on the reference boundary. The extra mesh tests the **budget**, not a second optimization. The metric of field changes is related to the anchor in [M13](../M13/boz3.py#L22), with different points, normalization, subspace and constraint handling.

[redesign.py](redesign.py) uses centered differences with step $10^{-6}$ on the normalized direction for the initial grid and $5\,10^{-7}$ on the refined grid. Baseline response matrices use $(128,672)$ and $(256,896)$ in pitch and bounce phase. For each metric let $r+Jx$ be its stacked vector including normalization, and let $Q$ have orthonormal columns spanning the constraint nullspace. Solve
$$
 (Q^\top J^\top JQ+\nu I)y=-Q^\top J^\top r,\qquad x=Qy ,
$$
with $\nu=0$ if the step is in the ball and otherwise choose $\nu>0$ by scalar root finding on the step length. Log the Hessian condition, linear constraint changes, normal-equation residual, and signed source increments. The budget and objective are dimensionless.

[redesign_eval.py](redesign_eval.py) applies those increments to the actual fields, solves new tori at the same physical fluxes and rebuilds the response for a separate accuracy check. It also computes $D_b$ directly from the nonlinear wells independently of the training matrices. On the held radii split the extended pitch band into $[.09,.15],[.15,.85],[.85,.91]$ and integrate each with a separate Gauss rule. Contributions to the ensemble **mean square** add. The five [grid variables](bounce.md#direct-reference) take values $(384,192,2048,672,128)$ then $(768,256,4096,896,256)$, with 48 then 96 pitch nodes for each extra piece and half a label step shift on the refined grid. Use the [base and refined torus fits](pilot.md#checks-and-limits), respectively. The two repetitions vary both training and evaluation resolution. 


## Replay

Run in sequence from the repository root. Timeouts and four local threads are specified for the longer steps. The optional cache stores regenerable arrays for the separate test of drift angle. Its two hashes appear in the corresponding training log. The six primary criteria do not read those files.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3400 swarm/sw run X166 -u swarm/X166/redesign.py
SW_THREADS=4 SW_TIMEOUT=3400 swarm/sw run X166 -u swarm/X166/redesign_eval.py
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/redesign_audit.py redesign_eval
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/redesign.py --fine --cache --out redesign_steps_fine.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/redesign_eval.py redesign_steps_fine --fine --out redesign_eval_fine.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/redesign_audit.py
~~~


## Results

**Numerical CLAIM, float64.** [Initial steps](redesign_steps.json), [training log](redesign_steps.txt), [evaluations](redesign_eval.json), [log](redesign_eval.txt), [first audit](redesign_summary.txt). [Refined steps](redesign_steps_fine.json), [training log and cache hashes](redesign_steps_fine.txt), [evaluations](redesign_eval_fine.json), [log](redesign_eval_fine.txt), [combined audit](redesign_check_summary.txt). No proposal failed the original $\pi/8$ guard. The same criteria won on the two resolutions for each of the two fields, two budgets and five audited validation objectives.

All scores below are RMS over the **four reserved radii**, divided by the corresponding RMS in the original field. Use the three different pitch intervals specified above. The wings are the union of the two outer intervals. The extended score includes them and the middle. None of the pitch columns divides by the corresponding probability.

| Field | Budget | Step objective | Middle | Wings | Extended | $E$ |
|---|---:|---|---:|---:|---:|---:|
| QA0 | 0.5 | $E$ | .56948 | .48462 | .55027 | .50793 |
| | | Response | .56382 | .49273 | .54757 | .51431 |
| | | Joint | .56530 | .48712 | .54753 | .50942 |
| QA0 | 2 | $E$ | .27113 | .14851 | .24726 | .18653 |
| | | Response | .23279 | .19898 | .22513 | .23473 |
| | | Joint | .24273 | .15619 | .22498 | .19671 |
| QH0 | 0.5 | $E$ | .45594 | .50790 | .47208 | .42411 |
| | | Response | .45439 | .51328 | .47277 | .42706 |
| | | Joint | .45488 | .51028 | .47213 | .42454 |
| QH0 | 2 | $E$ | .10286 | .04714 | .08989 | .06962 |
| | | Response | .06444 | .07841 | .06892 | .09590 |
| | | Joint | .07281 | .05873 | .06890 | .07716 |

The [audit](redesign_check_summary.txt) includes the other three steps. The response had the best true **middle-band drift** in every group of six. At the smaller budget the gain over the two-term proposal was only 1.00% and 0.34% for QA0 and QH0. At the larger budget it was **14.14% and 37.35%**. In those same comparisons with the two-term proposal, $E$ was 25.84% and 37.75% higher, and drift on the wings was 33.99% and 66.34% higher. The upper wing alone on QH0 had 4.22 times the two-term proposal's drift. Both still improved substantially over the original field. On the **extended** band, the joint proposal was best on both QA0 budgets and the larger QH0 budget, while the diagonal approximation won on the smaller QH0 budget. The largest difference between joint and full response on the extended band was under 0.14% of the joint value. This is a close tradeoff even though the wing differences are large. No general advantage for a particular weighting follows.

**Resolution and constraints.** On the refined grid the maximum relative discrepancies for the two independent ways of getting the action derivative were below $6.0\,10^{-10}$, and for the integrated probabilities below $4.0\,10^{-5}$. Across both fields the refined three- or four-radius RMS of the recomputed linear response was within 0.476% of direct drift for the same band. Across grids, source increments differed by at most $1.3\,10^{-6}$ relatively in vector norm, held middle and extended drift by less than $2.0\,10^{-7}$ relatively. The largest normal-equation residual was below $1.2\,10^{-14}$, with Hessian condition up to $1.04\,10^7$. Dense resampling changed the field-change norm by less than $10^{-8}$ relatively. Refined section area defects were below $1.2\,10^{-9}$, midpoint parity below $2.6\,10^{-12}$. All figures describe these discretizations.

The three linearized constraint changes were below $10^{-16}$ in absolute value, but after actual field recomputation the maximum absolute differences in axis radius, axis transform and edge transform were about $(1.83\,10^{-8},3.66\,10^{-7},3.46\,10^{-7})$ in QA0 and $(7.82\,10^{-7},8.55\,10^{-5},8.56\,10^{-5})$ in QH0. The QH transform deviations are comparable in absolute size to the initial axis-to-edge transform difference. See the separate [restoration and precession test](second.md). This single linearized step did not enforce nonlinear equality.

