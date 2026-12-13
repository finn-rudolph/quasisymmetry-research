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

