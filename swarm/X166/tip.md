# A one-bounce response for many mirror points

**X166 CLAIM, research objective.** The fixed-disk argument in [orbit_order](orbit_order.md) suggests a way to improve on a radially local calculation at finite width. Use a full-width **projected** guiding-center bounce. Integrate a complex response along it, retaining both halves. All starting phases and many successive bounces can then be scored by a Fourier sum and a $2\times2$ matrix per mode and pitch. This estimates radial excursions of mirror points. In particular one need not infer those excursions from the magnitude of a mean radial drift or from the ratio of two drifts.

Projection onto closed particle motions, phase-space resonances and island size as design information have substantial antecedents. Compare [Paul et al., *Energetic particle loss mechanisms*, §3 and discussion around Fig. 27](https://arxiv.org/pdf/2208.02351#page=31) and [*Fast particle trajectories and integrability*, §§4–5](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/fast-particle-trajectories-and-integrability-in-quasiaxisymmetric-and-quasihelical-stellarators/15BC7EDE235629960E5BF4D64E3AB85A). Most directly, [Labbate, Paul & Chambliss, arXiv:2609.01890v1, (3)–(9), (35)–(37)](https://arxiv.org/html/2609.01890v1) already use a discrete full-bounce map and the geometric sum for resonant Fourier increments at a rational return. Their angle (2) for $M=1$ equals $P u$ up to an origin. Their optimization estimates the map by zero-width bounce averages (12)–(14) and penalizes island widths near selected resonances. See [the comparison](practice.md#more-direct-comparators-for-an-orbit-score). The proposal here is specifically a finite-horizon first variation of sampled mirror-point displacements on both sides, including radial variation within a bounce in the reference orbit. No priority claim for discrete maps or resonance optimization is intended.

## 1. Formula and proof

Use [orbit (1)–(2)](orbit.md#equations-and-internal-checks), keeping the particle parameter $\eta>0$ fixed, and the helical phase $t$. Project dimensionless strength onto $B_0(s,t)$ in a regular vacuum annulus. Hold the transform and origin convention fixed. Choose a compact interval of turning-strength labels $q$ and a launch surface $s_0$ with $w(s_0)\ne0$. Require that the projected orbit from the left mirror on that surface stays in the interior of the annulus and has a regular, periodic bounce in $(s,t,\xi)$ with two simple crossings per full bounce. Use a connected interval of fixed sign of $w$, and one left and one right root at $s_0$ for each $q$. These conditions hold at sufficiently small orbit width for the simple wells used here. They need checking at the width of interest. In the projected system $p$ is conserved, fixing $s=s_0$ at each mirror since $\xi=0$ there. The two crossings therefore return the orbit to identical $(s,t,\xi)$ data. The toroidal advance $\Delta(q)$ over the full bounce need not vanish.

Write $B=B_0+\epsilon f$ and let $f=\sum_{k\ne0}f_k(s,t)e^{ik\phi}$ in **full** toroidal indices in the helical convention, so $f_{-k}=\overline{f_k}$. Assume smooth data. Start the projected orbit at $\phi=0$, let $\Phi(\tau)$ be its toroidal angle, $\mathcal T_1$ the first time from the left to the right mirror and $\mathcal T_2$ the full period. Define
$$
 a_k=\frac{\eta\,ik}{w(s_0)}\int_0^{\mathcal T_1}
 A_0 f_k(s,t)e^{ik\Phi(\tau)}\,d\tau,\qquad
 b_k=\frac{\eta\,ik}{w(s_0)}\int_0^{\mathcal T_2}
 A_0 f_k(s,t)e^{ik\Phi(\tau)}\,d\tau,
 \quad A_0=\xi^2/B_0+1/(2y) .
 \tag{1}
$$
Use $z_k=e^{ik\Delta}$, $S_j(z)=\sum_{h=0}^{j-1}z^h$, with $S_0=0$. For a launch at toroidal angle $u$ in the unperturbed limit the displacements from launch on the right and then the left of period $j=0,\ldots,n-1$ are respectively
$$
 \begin{aligned}
 \delta s_{j,R}&=\epsilon\sum_{k\ne0} e^{iku}
       \left[S_j(z_k)b_k+z_k^j a_k\right]+O(\epsilon^2),\\
 \delta s_{j,L}&=\epsilon\sum_{k\ne0} e^{iku}S_{j+1}(z_k)b_k+O(\epsilon^2).
 \end{aligned}
 \tag{2}
$$
The angle at the projected mirror differs from the [earlier label](orbit.md#choice-before-tracking) by a pitch-dependent shift. This cancels under uniform integration over the label. It is permissible for the actual launch, turning field or mirror time to change smoothly by $O(\epsilon)$, at fixed $s_0$.

Indeed simple crossings give smooth perturbed times and paths uniformly over the compact launch set for **fixed** $n$. The derivative of the momentum integral in orbit (2) comes entirely from $B_\phi=\epsilon\partial_\phi f$ because the unperturbed derivative vanishes identically. Differentiating the flux difference gives $w(s_0)$ times the displacement derivative. Each succeeding unperturbed cycle is identical up to toroidal translation, proving (1)–(2). The signed integrals include any variation across surfaces and any drift in the helical phase. No small denominator has been used. The assertion is for the functional of $B$ and $\iota$, without assuming linear interpolation gives physical equilibria. A first-order change in a symmetric component or transform itself contributes zero to the displacement at exact symmetry.

**Mean square over all tips.** Take a probability law in $q$, uniform toroidal launch phase and equal weights on the $2n$ subsequent tips. The RMS equals $|\epsilon|D_{\rm tip}+O(\epsilon^2)$, where
$$
 D_{\rm tip}^2=\int \sum_{k>0}
  \begin{pmatrix}a_k\\ b_k\end{pmatrix}^{\!\dagger}
  \begin{pmatrix}
  1 & n^{-1}\sum_{j=0}^{n-1}\bar z_k^{\,j}S_j(z_k)\\
  n^{-1}\sum_{j=0}^{n-1} z_k^{\,j}\overline{S_j(z_k)}
  & n^{-1}\sum_{j=0}^{n-1}(|S_j(z_k)|^2+|S_{j+1}(z_k)|^2)
  \end{pmatrix}
  \begin{pmatrix}a_k\\ b_k\end{pmatrix}\,dP(q).
 \tag{3}
$$
This follows by Parseval and the reverse triangle inequality. The factor two for negative $k$ cancels the two tips per bounce. The matrix is positive definite since the very first right and left terms already give $|a_k|^2+|b_k|^2$. For maximum excursion per launch the corresponding RMS lies between the all-tip RMS and $\sqrt{2n}$ times that RMS. These loose inequalities need not preserve rankings.

**What it can see.** At a resonance $z_k=1$ the sum $S_j$ is $j$. Away from it the modulus is bounded by $\min(j,2/|1-z_k|)$. One should evaluate the polynomial directly near resonance. Even at vanishing full-bounce response the opposite tip contributes. Full-bounce responses at different radii enter **coherently**. The model keeps a precession phase and the radial sampling within a periodic orbit while avoiding derivatives of a singular drift ratio. It can be a very poor approximation for large ripple, altered well count, accumulated changes of phase or motion beyond the intended radial range. Neither the expansion nor its error constants are uniform in $n$. It cannot infer phase-space topology or a loss rate.

## 2. Protocol before the comparison

I added this test after the **starting-field** [eight-bounce pilot](orbit_pilot.txt), before tracking the proposed fields. Use the same $\eta$, $s_0=0.5$ and extended band $[.09,.91]$ as in [orbit](orbit.md). Target the all-tip RMS (3) through **32** full bounces with uniform $q$ and uniform launch phase. Evaluate also the original maximum excursion statistic, shorter windows and other widths. No physical launch weights are inferred from this choice.

Build the reference $B_0,\iota$ from the unperturbed radial fit for each of QA0 and QH0. Reuse only the original three [training](redesign.md) radii for the signed off-line perturbations and their derivatives. Interpolate their amplitudes as quadratics in $\sqrt s$ using the fixed starting $B_{00}$ on each ring. Evaluate (1) once for each of these radial basis functions and each angular harmonic, then form (3) on the same source directions. The modeled perturbation on a bounce thus comes from actual signed spectra and a specified radial interpolant. Use the same trust budget and linear equality constraints. Test minimizing (3) alone and with the two caps of [the reversal test](second.md), without retuning them. Restore the nonlinear constraints identically for comparison. Use separately fitted radial spectra for each proposed field in the full trajectory test. No intermediate or final trajectory data enter the steps. The use of $s_0=0.5$ in (3) makes this an **intended** radius for the orbit criterion. It remains a separate test for the local scores.


## 3. Training and checks

**Numerical CLAIM**, float64. [Code](tip.py) and [standalone operator](mirror.md). [Base steps](tip_steps.json), [refined steps](tip_steps_fine.json), [restored](tip_restored.json) and [audit](tip_steps_summary.txt). Use $7,9$ cosine nodes in $\sqrt s$ for the projection as in [orbit](orbit.md), 96, 192 Gauss pitches, 512, 960 Gauss nodes on each of two legs, and DOP853 relative tolerances $10^{-10},2\,10^{-12}$ on the two grids. Use the full finite signed spectra of the redesign on three radii for the nonzero $k$ blocks. Build matrices in the 32 design coordinates with the initial field as an extra column. This avoids storing the large matrices in the full space of all possible spectra. Minimize after restricting to the same tangent ball as in [second](second.md). The suboptimality estimate is the same convex multiplier test there without smoothing. For the numerical output its largest gap was $5.4\,10^{-8}$ in cost units normalized to the starting squared score.

On refinement the largest relative step change in the field norm was below $2.9\,10^{-8}$. The nonlinear restoration changed the steps by at most 0.287% in this norm. Across all four restored fields maximum constraint errors were below $10^{-11}$. These are tests of numerical solution, separately from whether the prediction model is accurate.

| Predicted training ratio to joint | $E$, unconstrained tip | $D_{\rm lin}$, unconstrained tip | $E$, capped tip | $D_{\rm lin}$, capped tip |
|---|---:|---:|---:|---:|
| QA0 | 2.171 | 1.415 | 1.100 | 1.067 |
| QH0 | 1.337 | 1.527 | 1.100 | 1.100 |

Here “unconstrained” refers only to the two caps. The step lengths and the three linear equalities apply to both. The caps concern predictions at the training radii before restoration. A score that reduces the tip objective can increase symmetry error substantially. The actual results on held radii after restoration must be checked separately.

The following commands use the regenerable cache from [redesign](redesign.md) and the restored fields from [second](second.md). Use the prefix on each line from the repository root.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/tip.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/tip.py --nq 192 --half 960 --grid fine --tol 2e-12 --out tip_steps_fine.json
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/reversal_design.py --restore tip_steps_fine --names tip tipcap --grid fine --labels 2048 --out tip_restored.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/step_audit.py tip_steps tip_steps_fine --restore tip_restored
~~~

## 4. Turning this into a selection test

A local model needs **absolute** error control to justify comparing two small scores. Suppose each feasible choice $i$ has actual RMS $L_i$ and forecast $\widehat L_i$ with $|L_i-\widehat L_i|\le e_i$. The forecast winner beats a competitor if $\widehat L_i+e_i<\widehat L_j-e_j$. With a common error $e$ an exact forecast minimizer is at worst $2e$ above the best $L$. This follows by the triangle inequality on the two scores. An additional objective optimization residual measured in RMS adds to that allowance. Bounds on *squared* costs require conversion. An optimizer gap for the frozen problem alone gives no such physical error bar.

For a compact smooth family with uniform simple crossings, bounded derivatives and fixed horizon, the proof of (2) gives an $O(\epsilon^2)$ error in RMS for a uniformly $O(\epsilon)$ perturbation with the indicated derivative bounds. Applying this to a true optimization step also requires an equally good spectrum and response approximation, and uniform control of the symmetric inputs. For longer windows a [further argument](horizon.md#4-control-of-the-actual-displacements) controls the actual orbit error through a specified growing count. The constants have not been computed for the test fields. The figures in [orbit](orbit.md#thirty-two-bounce-comparison) and [transfer](transfer.md) use **recomputation**, not a certification by any of these estimates.

## 5. Signed response, separately from design choice

**Numerical CLAIM**, [base](tip_check.txt), [fine](tip_check_fine.txt), [code](tip_check.py). On each original field at the nominal width compare (2) with the [asymmetric trajectory solver](orbit.md) for 12 lines, 13 midpoint pitches and eight full bounces. Scale all off-target strengths by $\epsilon$, including their radial variation. This is a check on the equations for interpolated strength, without asserting a physical equilibrium after that scaling. Subtract the numerical zero-ripple displacement before dividing by $\epsilon$. Use the full 7- or 9-node radial polynomials and recompute the launches at each $\epsilon$.

| Fine, relative RMS difference on signed shifts | QA0 | QH0 |
|---|---:|---:|
| $\epsilon=1$ | 0.01892 | 0.05876 |
| $\epsilon=1/512$ | 0.00003766 | 0.0001166 |
| Difference in predicted signed shifts from using three training radii instead of the full polynomial | 0.000750 | 0.0000591 |

Rounded up. At $\epsilon=1$ the ratio of actual RMS to the predicted RMS was 1.00082 and 0.99973 even though the **individual signed signals** differed more. At $1/512$ the raw discrepancies without zero-ripple subtraction were also below $0.00003766$ and $0.0001166$. For each pitch the quadratic form (3) agreed relatively within $10^{-14}$ with explicitly summing the squared first-order shifts at 384 uniform phases. The last row is a different comparison, holding $\epsilon$-linear physics fixed while varying only the representation of the off-target data.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/tip_check.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/tip_check.py --grid fine --half 960
~~~
